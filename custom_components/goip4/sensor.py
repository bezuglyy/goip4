
from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]["coordinator"]
    async_add_entities([GoIP4InboxRowsSensor(coordinator)], True)

class GoIP4InboxRowsSensor(CoordinatorEntity, SensorEntity):
    _attr_name = "GoIP4 Inbox Rows"
    _attr_unique_id = "goip4_inbox_rows"

    @property
    def native_value(self):
        return self.coordinator.data.get("inbox_rows")
