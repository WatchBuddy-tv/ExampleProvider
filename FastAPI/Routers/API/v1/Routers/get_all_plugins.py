# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

from FastAPI import Request
from .       import api_v1_router, api_v1_global_message
from ..Libs  import plugin_manager

from urllib.parse import quote_plus

# Plugin seti sadece deploy'da değişir (PluginManager tek seferlik load_all()) - süreç ömrü boyunca cache'le
_all_plugins_cache: list[dict] | None = None

@api_v1_router.get("/get_all_plugins")
async def get_all_plugins(request: Request):
    """Returns all plugin details - Optimized endpoint for the main page"""
    global _all_plugins_cache
    if _all_plugins_cache is not None:
        return {**api_v1_global_message, "result" : _all_plugins_cache}

    plugin_names = plugin_manager.get_plugin_names()

    all_plugins = []
    for plugin_name in plugin_names:
        try:
            plugin = plugin_manager.select_plugin(plugin_name)

            main_page = {}
            for url, category in plugin.main_page.items():
                main_page[quote_plus(url)] = quote_plus(category)

            all_plugins.append({
                "name"        : plugin.name,
                "language"    : plugin.language,
                "main_url"    : plugin.main_url,
                "favicon"     : plugin.favicon,
                "description" : plugin.description,
                "main_page"   : main_page
            })
        except Exception:
            # Skip faulty plugin
            continue

    _all_plugins_cache = all_plugins

    return {**api_v1_global_message, "result" : all_plugins}
