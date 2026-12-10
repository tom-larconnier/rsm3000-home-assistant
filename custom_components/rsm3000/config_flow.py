"""Config flow for the RSM3000 integration."""

from __future__ import annotations

import logging
from typing import Any

import aiohttp
import voluptuous as vol

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_HOST, CONF_SCAN_INTERVAL
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import API_ENDPOINT, DEFAULT_HOST, DEFAULT_SCAN_INTERVAL, DOMAIN

_LOGGER = logging.getLogger(__name__)
REQUEST_TIMEOUT = aiohttp.ClientTimeout(total=5)


class RSM3000ConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for RSM3000."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Handle the initial step."""
        errors: dict[str, str] = {}

        if user_input is not None:
            host = user_input[CONF_HOST].strip()
            scan_interval = user_input[CONF_SCAN_INTERVAL]

            await self.async_set_unique_id(host.lower())
            self._abort_if_unique_id_configured()

            url = f"http://{host}{API_ENDPOINT}"
            session = async_get_clientsession(self.hass)

            try:
                async with session.get(url, timeout=REQUEST_TIMEOUT) as resp:
                    resp.raise_for_status()
                    data = await resp.json(content_type=None)
                if not isinstance(data, dict):
                    errors["base"] = "invalid_response"
            except (aiohttp.ClientError, TimeoutError):
                errors["base"] = "cannot_connect"
            except ValueError:
                errors["base"] = "invalid_response"
            except Exception:
                _LOGGER.exception("Unexpected exception while connecting to RSM3000")
                errors["base"] = "unknown"

            if not errors:
                return self.async_create_entry(
                    title=f"RSM3000 ({host})",
                    data={
                        CONF_HOST: host,
                        CONF_SCAN_INTERVAL: scan_interval,
                    },
                )

        data_schema = vol.Schema(
            {
                vol.Required(CONF_HOST, default=DEFAULT_HOST): str,
                vol.Required(CONF_SCAN_INTERVAL, default=DEFAULT_SCAN_INTERVAL): vol.All(
                    int, vol.Range(min=1, max=3600)
                ),
            }
        )

        return self.async_show_form(
            step_id="user",
            data_schema=data_schema,
            errors=errors,
        )
