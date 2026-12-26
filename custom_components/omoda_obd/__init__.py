"""Omoda OBD: receives the data of the Omoda OBD Android app through a webhook."""

from __future__ import annotations

import json
import logging
import math

from aiohttp import web

from homeassistant.components import webhook
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_NAME, CONF_WEBHOOK_ID, Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers.dispatcher import async_dispatcher_send

from .const import DOMAIN, MAX_BODY

_LOGGER = logging.getLogger(__name__)
PLATFORMS = [Platform.DEVICE_TRACKER, Platform.SENSOR]


def signal(entry: ConfigEntry) -> str:
    """Dispatcher signal carrying the new values of one vehicle."""
    return f"{DOMAIN}_{entry.entry_id}"


def parse_values(payload: object) -> dict[str, float]:
    """Return the finite numeric values of a payload, raising ValueError if malformed."""
    if not isinstance(payload, dict) or not isinstance(payload.get("values"), dict):
        raise ValueError("missing 'values' object")
    values: dict[str, float] = {}
    for key, value in payload["values"].items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            continue
        if math.isfinite(value):
            values[key] = float(value)
    return values


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Register the webhook and create the entities."""

    async def handle(
        hass: HomeAssistant, webhook_id: str, request: web.Request
    ) -> web.Response:
        if (request.content_length or 0) > MAX_BODY:
            return web.Response(status=413)
        try:
            body = await request.text()
            if len(body) > MAX_BODY:
                return web.Response(status=413)
            values = parse_values(json.loads(body))
        except (ValueError, UnicodeDecodeError) as err:
            _LOGGER.debug("Invalid payload: %s", err)
            return web.Response(status=400)
        async_dispatcher_send(hass, signal(entry), values)
        return web.Response(text="OK")

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    webhook.async_register(
        hass,
        DOMAIN,
        entry.data[CONF_NAME],
        entry.data[CONF_WEBHOOK_ID],
        handle,
        allowed_methods=["POST"],
    )
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unregister the webhook and remove the entities."""
    webhook.async_unregister(hass, entry.data[CONF_WEBHOOK_ID])
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
