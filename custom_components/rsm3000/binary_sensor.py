"""Binary sensor platform for the RSM3000 integration."""

from __future__ import annotations

from homeassistant.components.binary_sensor import (
    BinarySensorEntity,
    BinarySensorEntityDescription,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import RSM3000DataUpdateCoordinator

BINARY_SENSOR_DESCRIPTIONS: tuple[BinarySensorEntityDescription, ...] = (
    BinarySensorEntityDescription(
        key="relay1",
        name="Relais 1",
        icon="mdi:electric-switch",
    ),
    BinarySensorEntityDescription(
        key="relay2",
        name="Relais 2",
        icon="mdi:electric-switch",
    ),
    BinarySensorEntityDescription(
        key="fan",
        name="Ventilateur",
        icon="mdi:fan",
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up RSM3000 binary sensors from a config entry."""
    coordinator: RSM3000DataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        RSM3000BinarySensor(coordinator, description)
        for description in BINARY_SENSOR_DESCRIPTIONS
    )


class RSM3000BinarySensor(
    CoordinatorEntity[RSM3000DataUpdateCoordinator], BinarySensorEntity
):
    """Representation of an RSM3000 binary sensor."""

    _attr_has_entity_name = True

    def __init__(
        self,
        coordinator: RSM3000DataUpdateCoordinator,
        description: BinarySensorEntityDescription,
    ) -> None:
        """Initialize the binary sensor."""
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_unique_id = f"{coordinator.entry.entry_id}_{description.key}"
        self._attr_device_info = coordinator.device_info

    @property
    def is_on(self) -> bool | None:
        """Return true if the binary sensor is on."""
        value = self.coordinator.data.get(self.entity_description.key)
        return None if value is None else bool(value)
