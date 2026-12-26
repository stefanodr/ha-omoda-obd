"""Position of the vehicle."""

from __future__ import annotations

from homeassistant.components.device_tracker import SourceType
from homeassistant.components.device_tracker.config_entry import TrackerEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.restore_state import RestoreEntity

from .const import ACCURACY, CONF_PREFIX, LATITUDE, LONGITUDE
from .entity import OmodaEntity


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Add the tracker."""
    async_add_entities([OmodaTracker(entry)])


class OmodaTracker(OmodaEntity, TrackerEntity, RestoreEntity):
    """GPS position sent by the phone while driving."""

    _attr_name = None
    _attr_icon = "mdi:car"

    def __init__(self, entry: ConfigEntry) -> None:
        """Initialise without a position."""
        super().__init__(entry, "location")
        self.entity_id = f"device_tracker.{entry.data[CONF_PREFIX]}"

    async def async_added_to_hass(self) -> None:
        """Restore the last position."""
        await super().async_added_to_hass()
        if last := await self.async_get_last_state():
            self._attr_latitude = last.attributes.get("latitude")
            self._attr_longitude = last.attributes.get("longitude")
            self._attr_location_accuracy = last.attributes.get("gps_accuracy", 0)

    @property
    def source_type(self) -> SourceType:
        """The position comes from GPS."""
        return SourceType.GPS

    @callback
    def _receive(self, values: dict[str, float]) -> None:
        latitude, longitude = values.get(LATITUDE), values.get(LONGITUDE)
        if latitude is None or longitude is None:
            return
        if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
            return
        self._attr_latitude = latitude
        self._attr_longitude = longitude
        self._attr_location_accuracy = round(values.get(ACCURACY, 0))
        self.async_write_ha_state()
