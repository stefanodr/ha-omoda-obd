"""Sensors, created the first time a value arrives."""

from __future__ import annotations

from homeassistant.components.sensor import RestoreSensor, SensorStateClass
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.util import slugify

from . import signal
from .const import CONF_PREFIX
from .definitions import CURRENCY, SENSORS
from .entity import OmodaEntity


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Restore known sensors and add the others as data arrives."""
    added: set[str] = set()

    @callback
    def add(keys: list[str], values: dict[str, float]) -> None:
        new = [key for key in keys if key in SENSORS and key not in added]
        if not new:
            return
        added.update(new)
        async_add_entities(OmodaSensor(entry, key, values.get(key)) for key in new)

    registry = er.async_get(hass)
    start = f"{entry.entry_id}_"
    add(
        [
            item.unique_id.removeprefix(start)
            for item in er.async_entries_for_config_entry(registry, entry.entry_id)
            if item.domain == "sensor"
        ],
        {},
    )

    @callback
    def receive(values: dict[str, float]) -> None:
        add(list(values), values)

    entry.async_on_unload(async_dispatcher_connect(hass, signal(entry), receive))


class OmodaSensor(OmodaEntity, RestoreSensor):
    """One OBD or computed value."""

    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(self, entry: ConfigEntry, key: str, value: float | None) -> None:
        """Initialise from the definition of the key."""
        super().__init__(entry, key)
        definition = SENSORS[key]
        self._key = key
        self._attr_name = definition.name
        self._definition = definition
        self._attr_device_class = definition.device_class
        self._attr_suggested_display_precision = definition.precision
        self._attr_native_value = value
        # Only used the first time: later renames by the user are kept.
        self.entity_id = f"sensor.{entry.data[CONF_PREFIX]}_{slugify(definition.name)}"

    async def async_added_to_hass(self) -> None:
        """Restore the last value after a restart."""
        await super().async_added_to_hass()
        if self._attr_native_value is None:
            if last := await self.async_get_last_sensor_data():
                self._attr_native_value = last.native_value

    @property
    def native_unit_of_measurement(self) -> str | None:
        """Return the unit, using the configured currency for costs."""
        if self._definition.unit == CURRENCY:
            return self.hass.config.currency
        return self._definition.unit

    @callback
    def _receive(self, values: dict[str, float]) -> None:
        value = values.get(self._key)
        if value is None or value == self._attr_native_value:
            return
        self._attr_native_value = value
        self.async_write_ha_state()
