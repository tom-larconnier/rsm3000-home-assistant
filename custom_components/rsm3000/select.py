"""Select platform for the RSM3000 operating mode."""

from __future__ import annotations

from homeassistant.components.select import SelectEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, MODES
from .coordinator import RSM3000DataUpdateCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up RSM3000 select entity from a config entry."""
    coordinator: RSM3000DataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([RSM3000ModeSelect(coordinator)])


class RSM3000ModeSelect(
    CoordinatorEntity[RSM3000DataUpdateCoordinator], SelectEntity
):
    """Select entity for the RSM3000 operating mode."""

    _attr_has_entity_name = True
    _attr_name = "Mode"
    _attr_icon = "mdi:tune"
    _attr_options = MODES

    def __init__(self, coordinator: RSM3000DataUpdateCoordinator) -> None:
        """Initialize the select entity."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.entry.entry_id}_mode_select"
        self._attr_device_info = coordinator.device_info

    @property
    def current_option(self) -> str | None:
        """Return the currently selected mode."""
        mode = self.coordinator.data.get("mode")
        return mode if mode in MODES else None

    async def async_select_option(self, option: str) -> None:
        """Change the operating mode."""
        await self.coordinator.async_send_command({"mode": option})
