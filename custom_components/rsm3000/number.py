"""Number platform for controlling RSM3000 triac ratios."""

from __future__ import annotations

from dataclasses import dataclass

from homeassistant.components.number import (
    NumberEntity,
    NumberEntityDescription,
    NumberMode,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import PERCENTAGE
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import RSM3000DataUpdateCoordinator


@dataclass(frozen=True, kw_only=True)
class RSM3000NumberDescription(NumberEntityDescription):
    """Describe an RSM3000 triac number entity."""

    triac_id: int


NUMBER_DESCRIPTIONS: tuple[RSM3000NumberDescription, ...] = (
    RSM3000NumberDescription(
        key="triac1_ratio",
        name="Triac 1 Pourcentage",
        icon="mdi:percent",
        native_min_value=0,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement=PERCENTAGE,
        mode=NumberMode.SLIDER,
        triac_id=1,
    ),
    RSM3000NumberDescription(
        key="triac2_ratio",
        name="Triac 2 Pourcentage",
        icon="mdi:percent",
        native_min_value=0,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement=PERCENTAGE,
        mode=NumberMode.SLIDER,
        triac_id=2,
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up RSM3000 number entities from a config entry."""
    coordinator: RSM3000DataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        RSM3000TriacNumber(coordinator, description)
        for description in NUMBER_DESCRIPTIONS
    )


class RSM3000TriacNumber(
    CoordinatorEntity[RSM3000DataUpdateCoordinator], NumberEntity
):
    """Representation of an RSM3000 triac percentage control."""

    _attr_has_entity_name = True
    entity_description: RSM3000NumberDescription

    def __init__(
        self,
        coordinator: RSM3000DataUpdateCoordinator,
        description: RSM3000NumberDescription,
    ) -> None:
        """Initialize the number entity."""
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_unique_id = f"{coordinator.entry.entry_id}_{description.key}_number"
        self._attr_device_info = coordinator.device_info

    @property
    def native_value(self) -> float | None:
        """Return the current triac percentage."""
        value = self.coordinator.data.get(self.entity_description.key)
        return None if value is None else float(value)

    async def async_set_native_value(self, value: float) -> None:
        """Set the triac percentage."""
        await self.coordinator.async_send_command(
            {"triac": self.entity_description.triac_id, "ratio": int(value)}
        )
