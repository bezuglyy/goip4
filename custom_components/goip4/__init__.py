
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.config_entries import ConfigEntry

from .api import GoIP4Api
from .coordinator import GoIP4Coordinator
from .const import (
    DOMAIN,
    CONF_HOST,
    CONF_USERNAME,
    CONF_PASSWORD,
    CONF_SCAN_INTERVAL,
    DEFAULT_SCAN_INTERVAL,
    SERVICE_SEND_SMS,
    SERVICE_SEND_USSD,
    EVENT_USSD_RESPONSE,
)

PLATFORMS = ["sensor"]

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry):
    session = async_get_clientsession(hass)
    api = GoIP4Api(
        entry.data[CONF_HOST],
        entry.data[CONF_USERNAME],
        entry.data[CONF_PASSWORD],
        session,
    )

    scan = entry.options.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL)
    coordinator = GoIP4Coordinator(hass, api, scan)
    await coordinator.async_config_entry_first_refresh()

    async def handle_send_sms(call: ServiceCall):
        await api.send_sms(call.data["line"], call.data["phone"], call.data["message"])

    async def handle_send_ussd(call: ServiceCall):
        html = await api.send_ussd(call.data["line"], call.data["code"])
        hass.bus.async_fire(EVENT_USSD_RESPONSE, {"raw": html})

    hass.services.async_register(DOMAIN, SERVICE_SEND_SMS, handle_send_sms)
    hass.services.async_register(DOMAIN, SERVICE_SEND_USSD, handle_send_ussd)

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = {"api": api, "coordinator": coordinator}
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True

async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry):
    await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    hass.data[DOMAIN].pop(entry.entry_id, None)
    return True
