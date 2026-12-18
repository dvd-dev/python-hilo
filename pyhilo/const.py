import logging
import platform
from typing import Final
import uuid

import aiohttp

# The instance ID is random and unique to a specific instance/run.
# Helps identifying multiple instances behind the same public IP, can be useful to the Hilo/HQ devs for debugging purposes
INSTANCE_ID: Final = str(uuid.uuid4())[24:]
LOG: Final = logging.getLogger(__package__)
REQUEST_RETRY: Final = 9
PYHILO_VERSION: Final = "2026.12.01"
# TODO: Find a way to keep previous line in sync with pyproject.toml automatically

DOMAIN: Final = "hilo"
# Auth constants
AUTH_HOSTNAME: Final = "connexion.hiloenergie.com"
AUTH_ENDPOINT: Final = "/HiloDirectoryB2C.onmicrosoft.com/B2C_1A_SIGN_IN/oauth2/v2.0/"
AUTH_AUTHORIZE: Final = f"https://{AUTH_HOSTNAME}{AUTH_ENDPOINT}authorize"
AUTH_TOKEN: Final = f"https://{AUTH_HOSTNAME}{AUTH_ENDPOINT}token"
AUTH_CHALLENGE_METHOD: Final = "S256"
AUTH_CLIENT_ID: Final = "1ca9f585-4a55-4085-8e30-9746a65fa561"
AUTH_SCOPE: Final = "openid https://HiloDirectoryB2C.onmicrosoft.com/hiloapis/user_impersonation offline_access"
SUBSCRIPTION_KEY: Final = "20eeaedcb86945afa3fe792cea89b8bf"

# API constants
API_HOSTNAME: Final = "api.hiloenergie.com"
API_END: Final = "v1/api"
API_AUTOMATION_ENDPOINT: Final = f"/Automation/{API_END}"
API_CHALLENGE_ENDPOINT: Final = f"/challenge/{API_END}"
API_GD_SERVICE_ENDPOINT: Final = f"/GDService/{API_END}"
API_NOTIFICATIONS_ENDPOINT: Final = "/Notifications"
API_EVENTS_ENDPOINT: Final = "/Notifications"
PLATFORM_HOST: Final = "platform.hiloenergie.com"

# Automation server constant
AUTOMATION_DEVICEHUB_ENDPOINT: Final = "/DeviceHub"
AUTOMATION_CHALLENGE_ENDPOINT: Final = "/ChallengeHub"


# Request constants
DEFAULT_USER_AGENT: Final = f"PyHilo/{PYHILO_VERSION}-{INSTANCE_ID} aiohttp/{aiohttp.__version__} Python/{platform.python_version()}"


HILO_DEVICE_ATTRIBUTES: Final = [
    "asset_id",
    "category",
    "disconnected",
    "external_group",
    "firmware_version",
    "gateway_external_id",
    "gateway_id",
    "group_id",
    "heating",
    "hilo_id",
    "humidity",
    "icon",
    "id",
    "identifier",
    "is_favorite",
    "last_status_time",
    "last_update",
    "load_connected",
    "location_id",
    "model_number",
    "name",
    "online_status",
    "parameters",
    "power",
    "provider",
    "provider_data",
    "sdi",
    "settable_attributes",
    "settable_attributes_list",
    "supported_attributes",
    "supported_attributes_list",
    "supported_parameters",
    "supported_parameters_list",
    "sw_version",
    "type",
    "unpaired",
    "zig_bee_channel",
    "zigbee_channel",
    "zig_bee_pairing_activated",
    "gateway_asset_id",
    "e_tag",
]

HILO_LIST_ATTRIBUTES: Final = [
    "settable_attributes",
    "supported_attributes",
    "supported_parameters",
]

HILO_DEVICE_TYPES: Final = {
    "ChargingPoint": "Sensor",
    "ColorBulb": "Light",
    "WhiteBulb": "Light",
    "Gateway": "Sensor",
    "IndoorWeatherStation": "Sensor",
    "LightDimmer": "Light",
    "LightSwitch": "Light",
    "Meter": "Sensor",
    "OutdoorWeatherStation": "Sensor",
    "Outlet": "Switch",
    "SmokeDetector": "Sensor",
    "Thermostat": "Climate",
    "FloorThermostat": "Climate",
    "Ccr": "Switch",
    "Cee": "Switch",
    "Thermostat24V": "Climate",
    "Tracker": "Sensor",
    "SinopeWaterHeater": "Switch",
    "MysaThermostat": "Climate",
    "TCC24V": "Climate",
    "SinopeThermostat": "Climate",
    "SinopeFloorThermostat": "Climate",
    "Sinope24V": "Climate",
}

HILO_UNIT_CONVERSION: Final = {
    "Celsius": "°C",
    "DB": "dB",
    "Integer": "dB",
    "Mbar": "mbar",
    "Percentage": "%",
    "PPM": "ppm",
    "Watt": "W",
}

HILO_READING_TYPES: Final = {
    "BatteryPercent": "Percentage",
    "Co2": "PPM",
    "ColorTemperature": "Integer",
    "CoolTemperatureSet": "Celsius",
    "CurrentState": "null",
    "CurrentTemperature": "Celsius",
    "Disconnected": "null",
    "DrmsState": "OnOff",
    "FanMode": "null",
    "FanSpeed": "null",
    "firmwareVersion": "null",
    "Heating": "Percentage",
    "Hue": "Integer",
    "Humidity": "Percentage",
    "Intensity": "Percentage",
    "MaxCoolSetpoint": "Celsius",
    "MaxTempSetpoint": "Celsius",
    "MinCoolSetpoint": "Celsius",
    "MinTempSetpoint": "Celsius",
    "Noise": "DB",
    "onlineStatus": "null",
    "OnOff": "OnOff",
    "Power": "Watt",
    "Pressure": "Mbar",
    "Saturation": "Integer",
    "Status": "OnOff",
    "TargetTemperature": "Celsius",
    "Thermostat24VAllowedFanMode": "null",
    "Thermostat24VAllowedMode": "null",
    "Thermostat24VMode": "null",
    "Unpaired": "null",
    "WifiStatus": "Integer",
    "zigBeePairingActivated": "OnOff",
    "zigBeeChannel": "Integer",
}

HILO_PROVIDERS: Final = {
    0: "Hass-Hilo",
    1: "Hilo",
    2: "Netatmo",
    3: "OneLink",
    5: "Elmec",
    6: "Resideo",
    7: "Resideo TCC",
    8: "Mysa",
    9: "Sinope",
}

JASCO_MODELS: Final = [
    "43080",
    "43082",
    "43076",
    "43078",
    "43100",
    "46199",
    "9063",
    "45678",
    "42405",
    "43094",
    "43095",
    "45853",
]

JASCO_OUTLETS: Final = [
    "42405",
    "43094",
    "43095",
    "43100",
    "45853",
]

UNMONITORED_DEVICES: Final = [
    "43076",
    "43080",
    "43094",
    "43100",
    "TH6250WF",
]

STATE_UNKNOWN: Final = "unknown"
