"""Tests of the config flow and of the webhook."""

from homeassistant.config_entries import SOURCE_USER
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.setup import async_setup_component

DOMAIN = "omoda_obd"


async def _setup(hass: HomeAssistant, prefix: str | None = None):
    await async_setup_component(hass, "http", {})
    await async_setup_component(hass, "webhook", {})
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    data = {"name": "Omoda 5"}
    if prefix:
        data["prefix"] = prefix
    result = await hass.config_entries.flow.async_configure(result["flow_id"], data)
    assert result["step_id"] == "address"
    assert "/api/webhook/" in result["description_placeholders"]["address"]
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    return result["result"]


async def test_values_create_entities(hass: HomeAssistant, hass_client_no_auth) -> None:
    """A payload creates sensors and moves the tracker; a reload restores them."""
    entry = await _setup(hass, "torque_vehicle")
    client = await hass_client_no_auth()
    url = f"/api/webhook/{entry.data['webhook_id']}"
    values = {"d": 50, "1a6": 12142.3, "33": 101, "ff1006": 43.8812345, "ff1005": 10.3, "zz": 1}
    response = await client.post(url, json={"version": 1, "values": values})
    assert response.status == 200
    await hass.async_block_till_done()

    assert hass.states.get("sensor.torque_vehicle_speed_obd").state == "50.0"
    assert hass.states.get("sensor.torque_vehicle_odo_meter_omoda").state == "12142.3"
    pressure = hass.states.get("sensor.torque_vehicle_barometric_pressure_from_vehicle")
    assert pressure.attributes["unit_of_measurement"] == "kPa"
    tracker = hass.states.get("device_tracker.torque_vehicle")
    assert tracker.attributes["latitude"] == 43.8812345
    assert hass.states.get("sensor.torque_vehicle_gps_latitude").state == "43.8812345"
    assert hass.states.get("sensor.torque_vehicle_gps_longitude").state == "10.3"

    assert await hass.config_entries.async_reload(entry.entry_id)
    await hass.async_block_till_done()
    assert hass.states.get("sensor.torque_vehicle_speed_obd") is not None


async def test_bad_payload(hass: HomeAssistant, hass_client_no_auth) -> None:
    """Malformed bodies are refused and create nothing."""
    entry = await _setup(hass)
    client = await hass_client_no_auth()
    url = f"/api/webhook/{entry.data['webhook_id']}"
    for body in ("nope", "[]", '{"values": 1}'):
        assert (await client.post(url, data=body)).status == 400
    assert (await client.post(url, data="x" * 40000)).status == 413
    response = await client.post(url, json={"values": {"d": "fast", "c": True}})
    assert response.status == 200
    await hass.async_block_till_done()
    assert hass.states.get("sensor.omoda_5_speed_obd") is None
