"""Base entity."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_NAME
from homeassistant.core import callback
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity import Entity

from . import signal
from .const import DOMAIN


class OmodaEntity(Entity):
    """Entity belonging to a vehicle, updated by the webhook."""

    _attr_has_entity_name = True
    _attr_should_poll = False

    def __init__(self, entry: ConfigEntry, key: str) -> None:
        """Set identifiers and device."""
        self._entry = entry
        self._attr_unique_id = f"{entry.entry_id}_{key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=entry.data[CONF_NAME],
            manufacturer="Omoda",
            model="OBD2",
        )

    async def async_added_to_hass(self) -> None:
        """Listen for new data."""
        await super().async_added_to_hass()
        self.async_on_remove(
            async_dispatcher_connect(self.hass, signal(self._entry), self._receive)
        )

    @callback
    def _receive(self, values: dict[str, float]) -> None:
        raise NotImplementedError
