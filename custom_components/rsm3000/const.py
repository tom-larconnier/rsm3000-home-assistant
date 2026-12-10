"""Constants for the RSM3000 integration."""

from homeassistant.const import Platform

DOMAIN = "rsm3000"

DEFAULT_HOST = "rsm3000"
DEFAULT_SCAN_INTERVAL = 3
API_ENDPOINT = "/api/home_asistance"

MODES = ["AUTO", "MANUAL", "FORCED", "STOP"]

PLATFORMS: list[Platform] = [
    Platform.SENSOR,
    Platform.BINARY_SENSOR,
    Platform.SWITCH,
    Platform.NUMBER,
    Platform.SELECT,
    Platform.BUTTON,
]
