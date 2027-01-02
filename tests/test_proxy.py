# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

from gzip         import compress
from asyncio      import StreamReader, StreamWriter, create_task, open_connection, sleep, start_server, timeout
from unittest     import IsolatedAsyncioTestCase, main
from urllib.parse import quote
import FastAPI, uvicorn

MB   = 1 << 20
BODY = bytes(range(256)) * 4096
PART = 128 * 1024


class Source:
    """Videonun yerel kaynağı: yola göre yanıt verir, aldığı isteği ve kopan bağlantıyı sayar."""

    def __init__(self):
        self.requests : list[bytes] = []
        self.sent                   = 0
        self.closed                 = 0

    async def answer(self, reader: StreamReader, writer: StreamWriter):
        try:
            while head := await reader.readuntil(b"\r\n\r\n"):
                self.requests.append(head)
                await self.reply(head.split()[1].decode(), head, writer)
        except OSError, EOFError:
            self.closed += 1
        finally:
            writer.close()

    async def reply(self, path: str, head: bytes, writer: StreamWriter):
        def start(status: str, *headers: str):
            writer.write("\r\n".join((f"HTTP/1.1 {status}", *headers, "", "")).encode())

        video = "Content-Type: video/mp4"
        match path:
            case "/moved.mp4":
                start("302 Found", "Location: /whole.mp4", "ETag: old", "Content-Length: 0")
            case "/missing.mp4":
                start("404 Not Found", "Content-Length: 4")
                writer.write(b"yok!")
            case "/whole.mp4" if b"range: bytes=100-199" in head.lower():
                start("206 Partial Content", video, f"Content-Range: bytes 100-199/{len(BODY)}", "Content-Length: 100", 'ETag: "a1"')
                writer.write(BODY[100:200])
            case "/whole.mp4":
                start("200 OK", video, f"Content-Length: {len(BODY)}", 'ETag: "a1"')
                writer.write(BODY)
            case "/packed.mp4" | "/packed.ts":
                packed = compress(BODY)
                start("200 OK", video, "Content-Encoding: gzip", f"Content-Length: {len(packed)}")
                writer.write(packed)
            case "/list.m3u8":
                text = b"#EXTM3U\n#EXTINF:4,\npart-1.ts\nalt/low.m3u8\n"
                start("200 OK", "Content-Type: application/vnd.apple.mpegurl", f"Content-Length: {len(text)}")
                writer.write(text)
            case "/part-1.ts":
                start("200 OK", "Content-Type: video/mp2t", "Content-Length: 1000")
                writer.write(BODY[:1000])
            case "/text.srt":
                text = b"1\r\n00:00:01,500 --> 00:00:02,000\r\nMerhaba\r\n"
                start("200 OK", "Content-Type: application/x-subrip", f"Content-Length: {len(text)}")
                writer.write(text)
            case "/slow.mp4":
                start("200 OK", video, "Transfer-Encoding: chunked")
                for part in (b"1" * PART, b"2" * PART):
                    writer.write(b"%x\r\n" % PART + part + b"\r\n")
                    await writer.drain()
                    await sleep(0.5)

                writer.write(b"0\r\n\r\n")
            case "/broken.mp4":
                start("200 OK", video, "Content-Length: 5000")
                writer.write(BODY[:1000])
                await writer.drain()

                raise EOFError
            case "/silent.mp4":
                start("200 OK", video, f"Content-Length: {2 * MB}")
                writer.write(BODY)
            case "/film.mp4":
                start("200 OK", video, f"Content-Length: {200 * MB}")
                for _ in range(200):
                    writer.write(BODY)
                    await writer.drain()
                    self.sent += 1

        await writer.drain()


class ProxyTests(IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.source = Source()
        server      = await start_server(self.source.answer, "127.0.0.1", 0)
        self.origin = f"http://127.0.0.1:{server.sockets[0].getsockname()[1]}"

        # Eklenti sitelerine çıkılmaz
        FastAPI._availability_checked = True
        app                           = uvicorn.Server(uvicorn.Config(FastAPI.app, port=0, log_level="error"))
        running                       = create_task(app.serve())
        while not app.started:
            await sleep(0.01)

        self.port = app.servers[0].sockets[0].getsockname()[1]

        async def stop():
            app.should_exit = True
            await running
            server.close()

        self.addAsyncCleanup(stop)

    async def open(
        self,
        path: str,
        *headers: str,
        method: str = "GET",
        route: str = "video"
    ) -> tuple[int, dict[str, str], StreamReader, StreamWriter]:
        reader, writer = await open_connection("127.0.0.1", self.port)
        self.addCleanup(writer.close)
        target = f"/proxy/{route}?url={quote(self.origin + path, safe='')}"
        writer.write("\r\n".join((f"{method} {target} HTTP/1.1", "Host: provider", "Connection: close", *headers, "", "")).encode())
        first, *lines = (await reader.readuntil(b"\r\n\r\n")).decode().strip().split("\r\n")

        return int(first.split()[1]), {name.lower() : value for name, value in (line.split(": ", 1) for line in lines)}, reader, writer

    async def get(self, path: str, *headers: str, **options) -> tuple[int, dict[str, str], bytes]:
        status, answer, reader, _ = await self.open(path, *headers, **options)
        async with timeout(10):
            body = await reader.read()

        if answer.get("transfer-encoding") == "chunked":
            framed, body = body, b""
            while framed:
                size, framed = framed.split(b"\r\n", 1)
                body        += framed[:int(size, 16)]
                framed       = framed[int(size, 16) + 2:]

        return status, answer, body

    async def source_closes(self):
        async with timeout(3):
            while not self.source.closed:
                await sleep(0.01)

    async def test_whole_file_passes_unchanged(self):
        status, headers, body = await self.get("/whole.mp4")
        self.assertEqual((status, headers["content-length"], headers["etag"]), (200, str(len(BODY)), '"a1"'))
        self.assertEqual(body, BODY)
        self.assertIn(b"accept-encoding: identity\r\n", self.source.requests[0].lower())

    async def test_range_keeps_status_and_bounds(self):
        status, headers, body = await self.get("/whole.mp4", "Range: bytes=100-199")
        self.assertEqual((status, headers["content-range"], headers["content-length"]), (206, f"bytes 100-199/{len(BODY)}", "100"))
        self.assertEqual(body, BODY[100:200])

    async def test_compressed_source_gives_the_whole_file(self):
        for path in ("/packed.mp4", "/packed.ts"):
            with self.subTest(path):
                status, _, body = await self.get(path)
                self.assertEqual((status, body == BODY), (200, True))

    async def test_redirect_gives_the_final_headers(self):
        status, headers, body = await self.get("/moved.mp4")
        self.assertEqual((status, headers["etag"], body == BODY), (200, '"a1"', True))

    async def test_head_has_headers_and_no_body(self):
        status, headers, body = await self.get("/whole.mp4", method="HEAD")
        self.assertEqual((status, headers["content-length"], body), (200, str(len(BODY)), b""))
        await self.source_closes()

    async def test_source_error_keeps_its_status(self):
        self.assertEqual((await self.get("/missing.mp4"))[::2], (404, b"Upstream Error: 404"))

    async def test_manifest_is_rewritten(self):
        status, _, body = await self.get("/list.m3u8")
        self.assertEqual(status, 200)
        self.assertIn(f"\n{self.origin}/part-1.ts\n/proxy/video?url=".encode(), body)

    async def test_segment_is_cached(self):
        for _ in range(2):
            self.assertEqual((await self.get("/part-1.ts"))[::2], (200, BODY[:1000]))

        self.assertEqual(len(self.source.requests), 1)

    async def test_subtitle_becomes_vtt(self):
        status, _, body = await self.get("/text.srt", route="subtitle")
        self.assertEqual((status, body), (200, b"WEBVTT\n\n1\n00:00:01.500 --> 00:00:02.000\nMerhaba\n"))

    async def test_parts_arrive_before_the_source_finishes(self):
        _, _, reader, _ = await self.open("/slow.mp4")
        async with timeout(0.4):
            await reader.readuntil(b"1" * 1000)

        self.assertEqual((await reader.read()).count(b"2" * 1000), PART // 1000)

    async def test_broken_source_is_not_a_complete_file(self):
        _, headers, body = await self.get("/broken.mp4")
        self.assertEqual((headers["content-length"], body), ("5000", BODY[:1000]))

    async def test_slow_viewer_does_not_fill_memory(self):
        _, _, reader, writer = await self.open("/film.mp4")
        await reader.readexactly(1000)
        await sleep(1)
        # Aradaki soketlerin tamponu birkaç MB'dır; film belleğe inseydi 200 olurdu
        self.assertLess(self.source.sent, 40)

        writer.close()
        await self.source_closes()

    async def test_leaving_viewer_closes_a_silent_source(self):
        _, _, reader, writer = await self.open("/silent.mp4")
        await reader.readexactly(1000)
        writer.close()
        await self.source_closes()


if __name__ == "__main__":
    main()
