"""Switch platform for controlling RSM3000 relays."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from homeassistant.components.switch import SwitchEntity, SwitchEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import RSM3000DataUpdateCoordinator


@dataclass(frozen=True, kw_only=True)
class RSM3000SwitchDescription(SwitchEntityDescription):
    """Describe an RSM3000 relay switch."""

    relay_id: int


SWITCH_DESCRIPTIONS: tuple[RSM3000SwitchDescription, ...] = (
    RSM3000SwitchDescription(
        key="relay1",
        name="Relais 1 Commande",
        icon="mdi:electric-switch",
        relay_id=1,
    ),
    RSM3000SwitchDescription(
        key="relay2",
        name="Relais 2 Commande",
        icon="mdi:electric-switch",
        relay_id=2,
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up RSM3000 switches from a config entry."""
    coordinator: RSM3000DataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        RSM3000RelaySwitch(coordinator, description)
        for description in SWITCH_DESCRIPTIONS
    )


class RSM3000RelaySwitch(
    CoordinatorEntity[RSM3000DataUpdateCoordinator], SwitchEntity
):
    """Representation of an RSM3000 relay switch."""

    _attr_has_entity_name = True
    entity_description: RSM3000SwitchDescription

    def __init__(
        self,
        coordinator: RSM3000DataUpdateCoordinator,
        description: RSM3000SwitchDescription,
    ) -> None:
        """Initialize the switch."""
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_unique_id = f"{coordinator.entry.entry_id}_{description.key}_switch"
        self._attr_device_info = coordinator.device_info

    @property
    def is_on(self) -> bool | None:
        """Return true if the relay is on."""
        value = self.coordinator.data.get(self.entity_description.key)
        return None if value is None else bool(value)

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Turn the relay on."""
        await self.coordinator.async_send_command(
            {"relay": self.entity_description.relay_id, "state": True}
        )

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Turn the relay off."""
        await self.coordinator.async_send_command(
            {"relay": self.entity_description.relay_id, "state": False}
        )
