
import datetime as dt
import logging

from homeassistant.helpers.update_coordinator import DataUpdateCoordinator
from .parser import parse_table
from .const import EVENT_SMS_RECEIVED

_LOGGER = logging.getLogger(__name__)

class GoIP4Coordinator(DataUpdateCoordinator):
    def __init__(self, hass, api, scan_interval):
        super().__init__(
            hass,
            _LOGGER,
            name="goip4",
            update_interval=dt.timedelta(seconds=scan_interval),
        )
        self.api = api
        self.seen = set()

    async def _async_update_data(self):
        html = await self.api.fetch_page("/default/en_US/tools.html?type=sms_inbox")
        rows = parse_table(html)
        for r in rows:
            sender = r[1] if len(r) > 1 else ""
            text = r[-1] if r else ""
            if not sender or not text:
                continue
            key = f"{sender}:{text}"
            if key in self.seen:
                continue
            self.seen.add(key)
            self.hass.bus.async_fire(EVENT_SMS_RECEIVED, {"from": sender, "text": text})
        return {"inbox_rows": len(rows)}
