
from urllib.parse import quote_plus
import aiohttp

class GoIP4Api:
    def __init__(self, host, username, password, session):
        self.base = host if host.startswith("http") else f"http://{host}"
        self.base = self.base.rstrip("/")
        self.username = username
        self.password = password
        self.session = session

    async def send_sms(self, line: int, phone: str, message: str):
        msg = quote_plus(message, encoding="utf-8")
        url = (
            f"{self.base}/default/en_US/send.html"
            f"?u={self.username}&p={self.password}"
            f"&l={line}&n={phone}&m={msg}"
        )
        async with self.session.get(
            url,
            headers={"User-Agent": "Mozilla/5.0 (HomeAssistant-GoIP4)"},
            timeout=aiohttp.ClientTimeout(total=20),
        ) as resp:
            text = await resp.text()
            ok = resp.status == 200 and ("SENDING" in text.upper() or "SEND SMS" in text.upper())
            return ok, text

    async def fetch_page(self, path: str):
        async with self.session.get(
            f"{self.base}{path}",
            headers={"User-Agent": "Mozilla/5.0 (HomeAssistant-GoIP4)"},
            timeout=15,
        ) as resp:
            if resp.status == 200:
                return await resp.text()
        return ""

    async def send_ussd(self, line: int, code: str):
        code_q = quote_plus(code)
        path = f"/default/en_US/tools.html?type=ussd&l={line}&ussd={code_q}"
        return await self.fetch_page(path)
