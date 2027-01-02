# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

from FastAPI      import Request, Response
from .            import proxy_router
from ..Libs       import prepare_request_headers, process_subtitle_content, CORS_HEADERS, shared_client, SOURCE_OPTIONS
from urllib.parse import unquote

@proxy_router.get("/subtitle")
async def subtitle_proxy(request: Request, url: str, referer: str = None, user_agent: str = None):
    """Subtitle proxy endpoint"""
    try:
        decoded_url     = unquote(url)
        request_headers = prepare_request_headers(request, decoded_url, referer, user_agent)

        response = await shared_client.get(decoded_url, headers=request_headers, **SOURCE_OPTIONS)

        if response.status_code >= 400:
            return Response(
                content     = f"Subtitle error: {response.status_code}",
                status_code = response.status_code
            )

        processed_content = process_subtitle_content(
            response.content,
            response.headers.get("content-type", ""),
            decoded_url
        )

        return Response(
            content     = processed_content,
            status_code = 200,
            headers     = {"Content-Type" : "text/vtt; charset=utf-8", **CORS_HEADERS},
            media_type  = "text/vtt"
        )

    except Exception as e:
        print(f"Subtitle proxy error: {str(e)}")
        return Response(
            content     = "Proxy error: subtitle could not be read",
            status_code = 500
        )
