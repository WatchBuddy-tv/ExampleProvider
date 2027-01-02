# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

from FastAPI                    import app
from Stream                     import extractor_manager, plugin_manager
from FastAPI.Routers.Proxy.Libs import shared_client
from Kekik.asgi                 import app_client
from unittest                   import IsolatedAsyncioTestCase, main
from unittest.mock              import AsyncMock, Mock, patch

SECRET = "http://kullanici:parola@ic-vekil:3128"


class ErrorTextTests(IsolatedAsyncioTestCase):
    """Yanıt, kütüphanenin hata metnini (adres, vekil) taşımaz; ikinci istek saklanan hatayı döndürür."""

    async def ask(self, path: str, **params):
        async with shared_client, app_client(app) as client:
            return await client.get(path, params=params)

    async def test_extract(self):
        broken = Mock(extract=AsyncMock(side_effect=RuntimeError(SECRET)))
        with patch.object(extractor_manager, "find_extractor", return_value=broken):
            answers = [await self.ask("/api/v1/extract", encoded_url="https://ornek.test/v") for _ in range(2)]

        self.assertEqual([answer.status_code for answer in answers], [500, 503])
        self.assertEqual(answers[0].json(), {"error" : "Extraction failed."})
        self.assertNotIn("parola", answers[1].text)

    async def test_load_item(self):
        name   = plugin_manager.get_plugin_names()[0]
        broken = Mock(load_item=AsyncMock(side_effect=RuntimeError(SECRET)))
        with patch.object(plugin_manager, "select_plugin", return_value=broken):
            answers = [await self.ask("/api/v1/load_item", plugin=name, encoded_url="https://ornek.test/v") for _ in range(2)]

        self.assertEqual([answer.status_code for answer in answers], [500, 503])
        self.assertEqual(answers[0].json(), {"error" : "Item load failed."})
        self.assertNotIn("parola", answers[1].text)

    async def test_proxy(self):
        for route, status in (("video", 502), ("subtitle", 500)):
            with self.subTest(route):
                answer = await self.ask(f"/proxy/{route}", url="http://127.0.0.1:1/v.mp4")
                self.assertEqual(answer.status_code, status)
                self.assertNotIn("127.0.0.1", answer.text)


if __name__ == "__main__":
    main()
