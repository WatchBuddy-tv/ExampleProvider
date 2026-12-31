# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

from FastAPI         import app
from FastAPI.Modules import _guard
from httpx           import ASGITransport, AsyncClient
from ipaddress       import ip_address
from unittest        import IsolatedAsyncioTestCase, main
from unittest.mock   import AsyncMock, patch

# Belge adresleri (203.0.113.0/24 gibi) Python'da özel ağ sayılır; dış istemciyi herkese açık adres temsil eder.
ALLOWED = "8.8.8.8"
OTHER   = "9.9.9.9"
PROXY   = "172.20.5.1"


class GuardTests(IsolatedAsyncioTestCase):
    async def ask(self, peer: str, headers: dict | None = None):
        _guard._ISP_CACHE.clear()
        with (
            patch.object(_guard, "_ALLOWED_IPS", {ip_address(ALLOWED)}),
            patch.object(_guard, "ip_log", AsyncMock(return_value={"isp" : "Example Hosting"})),
        ):
            async with AsyncClient(transport=ASGITransport(app=app, client=(peer, 1234)), base_url="http://provider") as client:
                return await client.get("/api/v1/schema", headers=headers)

    async def status(self, *args) -> int:
        return (await self.ask(*args)).status_code

    async def test_listed_address_passes(self):
        self.assertEqual(await self.status(ALLOWED), 200)
        self.assertEqual(await self.status(PROXY, {"Cf-Connecting-Ip" : ALLOWED}), 200)
        self.assertEqual(await self.status(PROXY, {"X-Forwarded-For" : f"{OTHER}, {ALLOWED}"}), 200)

    async def test_proxy_on_any_private_network_passes_the_visitor_address(self):
        for proxy in ("192.168.1.10", "172.17.0.1", PROXY, "10.0.0.5"):
            for header in ("Cf-Connecting-Ip", "X-Forwarded-For"):
                with self.subTest(proxy=proxy, header=header), patch.object(_guard, "_rate_limit_hits", {}):
                    self.assertEqual(await self.status(proxy, {header : ALLOWED}), 200)
                    self.assertEqual([client for client, _ in _guard._rate_limit_hits], [ALLOWED])

    async def test_unlisted_hosting_is_blocked(self):
        self.assertEqual(await self.status(OTHER), 403)
        self.assertEqual(await self.status(PROXY, {"Cf-Connecting-Ip" : OTHER}), 403)

    async def test_forged_header_gives_no_exemption(self):
        self.assertEqual(await self.status(OTHER, {"Cf-Connecting-Ip" : ALLOWED}), 403)
        self.assertEqual(await self.status(OTHER, {"X-Forwarded-For" : ALLOWED}), 403)
        self.assertEqual(await self.status(PROXY, {"X-Forwarded-For" : f"{ALLOWED}, {OTHER}"}), 403)
        self.assertEqual(await self.status(PROXY, {"X-Forwarded-For" : ALLOWED, "Cf-Connecting-Ip" : OTHER}), 403)

    async def test_schema_keeps_the_proxy_scheme(self):
        with patch("FastAPI.Routers.API.v1.Routers.schema.PROXY_URL", ""):
            answer = await self.ask(ALLOWED, {"X-Forwarded-Proto" : "https"})

        self.assertIn("https://provider", answer.text)


if __name__ == "__main__":
    main()
