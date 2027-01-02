# 🛠️ Developer Guide

[Türkçe](./GUIDE_TR.md) • [Français](./GUIDE_FR.md) • [Русский](./GUIDE_RU.md) • [Українська](./GUIDE_UK.md) • [हिन्दी](./GUIDE_HI.md)

## 1. How to Create a Plugin
Creating a new plugin is as simple as adding a Python file to `Stream/Plugins/`. Here is a minimal boilerplate:

```python
from KekikStream.Core import HTMLHelper, PluginBase, MainPageResult, SearchResult, MovieInfo, Episode, SeriesInfo, Subtitle, ExtractResult

class MyPlugin(PluginBase):
    name        = "MyPlugin"
    language    = "en"
    main_url    = "https://example.com"
    favicon     = f"https://www.google.com/s2/favicons?domain={main_url}&sz=64"
    description = "MyPlugin description"

    # Categories List on Main Page
    main_page   = {
      f"{main_url}/category/" : "Category Name"
    }

    async def get_main_page(self, page: int, url: str, category: str) -> list[MainPageResult]:
        # Scrape and return list of MainPageResult
        return results

    async def search(self, query: str) -> list[SearchResult]:
        # Return list of SearchResult
        return results

    async def load_item(self, url: str) -> MovieInfo | SeriesInfo:
        # Return MovieInfo or SeriesInfo
        return details

    async def load_links(self, url: str) -> list[ExtractResult]:
        # self.collect_results(results, data)  — collect extract results (handles list/single/None)
        # self.deduplicate(results)             — URL-based deduplication
        # await self.http.get(url)              — request with a browser session (async)
        # Engine auto-calls sync_subtitles(results) after load_links
        return links
```

## 2. Testing your Plugins
Use the built-in validator to ensure your plugins are compliant with the WatchBuddy models. It tests Discovery, Search, Metadata, and Stream extraction automatically.
```bash
# Test all local plugins
make check

# Test specific plugins
make check p=RareFilmm
```

## 3. Local-First Priority
This SDK uses a **Local-First** loader. When running from this directory:
- **Local Plugins** (`Stream/Plugins/`) are loaded exclusively.
- **Local Extractors** (`Stream/Extractors/`) can be used to override or extend core extractors.
- This ensures your development environment is 100% reproducible and isolated.

## 📚 Reference Implementations
Looking for inspiration? Explore the core KekikStream library for professional examples:
- 🔌 [Core Plugins](https://github.com/keyiflerolsun/KekikStream/tree/master/KekikStream/Plugins)
- 🔗 [Core Extractors](https://github.com/keyiflerolsun/KekikStream/tree/master/KekikStream/Extractors)

## 📋 Standard Models
Your plugins MUST return these standard models to be compatible with WatchBuddy:
- `MainPageResult`: For home screen galleries.
- `SearchResult`: For search results.
- `MovieInfo` / `SeriesInfo`: For metadata and episodes.
- `ExtractResult`: For playable links (includes referer and user-agent).

## ✅ Add Your Provider to WatchBuddy
1. Open WatchBuddy.
2. Go to **Providers**.
3. Paste your base URL (e.g. `http://127.0.0.1:3310`).
4. Save and enable the provider.

Requirements:
- Your provider must expose `GET /api/v1/schema`.
- The response must include `provider_name` and `description` (plus optional proxy URLs).

## 🔌 Component System
| Component | Responsibility | Folder |
|-----------|----------------|--------|
| **Plugin** | Browsing the site, fetching metadata and embed URLs. | `Stream/Plugins/` |
| **Extractor** | Resolving final playable links from hosting providers. | `Stream/Extractors/` |

## ✨ System Architecture

```mermaid
graph TB
    subgraph WatchBuddyApp[📱 WatchBuddy Client]
        UI[User Interface]
        Player[Video Player]
    end

    subgraph Provider[🎬 Your Provider]
        FastAPI[⚡ FastAPI Entry]
        Loader[🔌 Loader Core]

        subgraph LocalCode[Local Development]
            P1[📺 RareFilmm Plugin]
            E1[🔗 Custom Extractor]
        end
    end

    subgraph External[🌍 Web]
        Target[Media Website]
        CDN[Raw Stream CDN]
    end

    UI -->|Search/Load| FastAPI
    FastAPI --> Loader
    Loader --> P1
    P1 -->|Scrape| Target
    P1 -->|Request Link| E1
    E1 -->|Resolve| CDN
    CDN -->|Stream| Player

    style Provider fill:#2b2a29,stroke:#ef7f1a,stroke-width:2px
    style WatchBuddyApp fill:#242322,stroke:#0087a3,stroke-width:2px
```

## 📱 Explore the Ecosystem

WatchBuddy is available on **Android** and **iOS**.

For more ways to discover titles and quickly send them into a room, you can also use one of these services:
- 🌐 **Stream Web:** https://stream.watchbuddy.tv
- 🤖 **Telegram Bot:** https://t.me/WatchBuddyRobot
