"""Config flow: choose a name, then copy the secret address into the app."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.components import webhook
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_NAME, CONF_WEBHOOK_ID
from homeassistant.helpers.network import NoURLAvailableError, get_url
from homeassistant.util import slugify

from .const import CONF_PREFIX, DEFAULT_NAME, DOMAIN


class OmodaConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle the set up of a vehicle."""

    VERSION = 1

    def __init__(self) -> None:
        """Start with no data."""
        self._data: dict[str, Any] = {}

    def _address(self, webhook_id: str) -> str:
        path = webhook.async_generate_path(webhook_id)
        try:
            base = get_url(self.hass, allow_internal=False, prefer_cloud=True)
        except NoURLAvailableError:
            base = "https://<your-home-assistant-address>"
        return f"{base}{path}"

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Ask the vehicle name and the prefix of the entity IDs."""
        errors: dict[str, str] = {}
        if user_input is not None:
            name = user_input[CONF_NAME].strip()
            prefix = slugify(user_input.get(CONF_PREFIX) or name)
            if not name:
                errors[CONF_NAME] = "empty_name"
            else:
                await self.async_set_unique_id(prefix)
                self._abort_if_unique_id_configured()
                self._data = {
                    CONF_NAME: name,
                    CONF_PREFIX: prefix,
                    CONF_WEBHOOK_ID: webhook.async_generate_id(),
                }
                return await self.async_step_address()
        schema = vol.Schema(
            {
                vol.Required(CONF_NAME, default=DEFAULT_NAME): str,
                vol.Optional(CONF_PREFIX): str,
            }
        )
        return self.async_show_form(step_id="user", data_schema=schema, errors=errors)

    async def async_step_address(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Show the address to copy into the app."""
        if user_input is not None:
            return self.async_create_entry(title=self._data[CONF_NAME], data=self._data)
        return self.async_show_form(
            step_id="address",
            data_schema=vol.Schema({}),
            description_placeholders={
                "address": self._address(self._data[CONF_WEBHOOK_ID])
            },
        )

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Show the address again."""
        entry = self._get_reconfigure_entry()
        if user_input is not None:
            return self.async_abort(reason="reconfigure_successful")
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=vol.Schema({}),
            description_placeholders={
                "address": self._address(entry.data[CONF_WEBHOOK_ID])
            },
        )
