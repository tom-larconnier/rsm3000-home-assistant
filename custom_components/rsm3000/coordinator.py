"""DataUpdateCoordinator for the RSM3000 solar router."""

from __future__ import annotations

from datetime import timedelta
import logging
from typing import Any

import aiohttp

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_HOST, CONF_SCAN_INTERVAL
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import API_ENDPOINT, DEFAULT_SCAN_INTERVAL, DOMAIN

_LOGGER = logging.getLogger(__name__)
REQUEST_TIMEOUT = aiohttp.ClientTimeout(total=5)


class RSM3000DataUpdateCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Coordinator to poll and control the RSM3000 API."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize the coordinator."""
        self.entry = entry
        self.host: str = entry.data[CONF_HOST]
        self.url: str = f"http://{self.host}{API_ENDPOINT}"
        self._session = async_get_clientsession(hass)

        scan_interval = entry.data.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL)
        super().__init__(
            hass,
            _LOGGER,
            name=f"{DOMAIN}_{self.host}",
            update_interval=timedelta(seconds=scan_interval),
        )

    @property
    def device_info(self) -> DeviceInfo:
        """Return device metadata so all entities group under one device."""
        return DeviceInfo(
            identifiers={(DOMAIN, self.entry.entry_id)},
            name=f"RSM3000 ({self.host})",
            manufacturer="RSM3000",
            model="Routeur Solaire",
            configuration_url=f"http://{self.host}",
        )

    async def _async_update_data(self) -> dict[str, Any]:
        """Fetch latest state from the RSM3000 HTTP API."""
        try:
            async with self._session.get(self.url, timeout=REQUEST_TIMEOUT) as resp:
                resp.raise_for_status()
                data = await resp.json(content_type=None)
        except (aiohttp.ClientError, TimeoutError) as err:
            raise UpdateFailed(f"Error communicating with RSM3000 ({self.url}): {err}") from err
        except ValueError as err:
            raise UpdateFailed(f"Invalid JSON from RSM3000 ({self.url}): {err}") from err

        if not isinstance(data, dict):
            raise UpdateFailed(f"Unexpected payload type from RSM3000: {type(data).__name__}")

        return data

    async def async_send_command(self, payload: dict[str, Any]) -> None:
        """Send a POST command to the RSM3000 API and refresh state."""
        try:
            async with self._session.post(
                self.url, json=payload, timeout=REQUEST_TIMEOUT
            ) as resp:
                resp.raise_for_status()
        except (aiohttp.ClientError, TimeoutError) as err:
            raise UpdateFailed(f"Failed to send command to RSM3000: {err}") from err

        await self.async_request_refresh()
