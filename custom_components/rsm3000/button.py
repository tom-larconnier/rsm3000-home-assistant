"""Button platform for quick RSM3000 mode actions."""

from __future__ import annotations

from dataclasses import dataclass

from homeassistant.components.button import ButtonEntity, ButtonEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import RSM3000DataUpdateCoordinator


@dataclass(frozen=True, kw_only=True)
class RSM3000ButtonDescription(ButtonEntityDescription):
    """Describe an RSM3000 mode quick-action button."""

    mode: str


BUTTON_DESCRIPTIONS: tuple[RSM3000ButtonDescription, ...] = (
    RSM3000ButtonDescription(
        key="btn_mode_auto",
        name="Mode Auto",
        icon="mdi:autorenew",
        mode="AUTO",
    ),
    RSM3000ButtonDescription(
        key="btn_mode_manual",
        name="Mode Manuel",
        icon="mdi:hand-back-right",
        mode="MANUAL",
    ),
    RSM3000ButtonDescription(
        key="btn_mode_forced",
        name="Mode Forcé",
        icon="mdi:flash-alert",
        mode="FORCED",
    ),
    RSM3000ButtonDescription(
        key="btn_mode_stop",
        name="Mode Arrêt (STOP)",
        icon="mdi:stop-circle",
        mode="STOP",
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up RSM3000 buttons from a config entry."""
    coordinator: RSM3000DataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        RSM3000ModeButton(coordinator, description)
        for description in BUTTON_DESCRIPTIONS
    )


class RSM3000ModeButton(
    CoordinatorEntity[RSM3000DataUpdateCoordinator], ButtonEntity
):
    """Button to quickly switch the RSM3000 operating mode."""

    _attr_has_entity_name = True
    entity_description: RSM3000ButtonDescription

    def __init__(
        self,
        coordinator: RSM3000DataUpdateCoordinator,
        description: RSM3000ButtonDescription,
    ) -> None:
        """Initialize the button."""
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_unique_id = f"{coordinator.entry.entry_id}_{description.key}"
        self._attr_device_info = coordinator.device_info

    async def async_press(self) -> None:
        """Send the mode command when pressed."""
        await self.coordinator.async_send_command({"mode": self.entity_description.mode})
