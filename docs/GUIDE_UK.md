# 🛠️ Посібник розробника

[English](./GUIDE.md) • [Türkçe](./GUIDE_TR.md) • [Français](./GUIDE_FR.md) • [Русский](./GUIDE_RU.md) • [हिन्दी](./GUIDE_HI.md)

## 1. Як створити плагін
Новий плагін створюється просто: додайте Python-файл у `Stream/Plugins/`. Мінімальний приклад:

```python
from KekikStream.Core import HTMLHelper, PluginBase, MainPageResult, SearchResult, MovieInfo, Episode, SeriesInfo, Subtitle, ExtractResult

class MyPlugin(PluginBase):
    name        = "MyPlugin"
    language    = "uk"
    main_url    = "https://example.com"
    favicon     = f"https://www.google.com/s2/favicons?domain={main_url}&sz=64"
    description = "Опис MyPlugin"

    # Список категорій на головній
    main_page   = {
      f"{main_url}/category/" : "Назва категорії"
    }

    async def get_main_page(self, page: int, url: str, category: str) -> list[MainPageResult]:
        # Зберіть дані та поверніть список MainPageResult
        return results

    async def search(self, query: str) -> list[SearchResult]:
        # Поверніть список SearchResult
        return results

    async def load_item(self, url: str) -> MovieInfo | SeriesInfo:
        # Поверніть MovieInfo або SeriesInfo
        return details

    async def load_links(self, url: str) -> list[ExtractResult]:
        # self.collect_results(results, data)  — збір результатів (list/single/None)
        # self.deduplicate(results)             — дедуплікація за URL
        # await self.http.get(url)              — запит через браузерну сесію (async)
        # Двигун автоматично викликає sync_subtitles(results) після load_links
        return links
```

## 2. Тестування плагінів
Використовуйте вбудований валідатор, щоб перевірити сумісність із моделями WatchBuddy.

```bash
# Перевірити всі локальні плагіни
make check

# Перевірити конкретні плагіни
make check p=RareFilmm
```

## 3. Пріоритет Local-First
Цей SDK використовує завантажувач **Local-First**:
- **локальні плагіни** (`Stream/Plugins/`) завантажуються пріоритетно;
- **локальні екстрактори** (`Stream/Extractors/`) можуть перевизначати або розширювати core extractors;
- середовище розробки залишається повністю відтворюваним та ізольованим.

## 📚 Референсні реалізації
- 🔌 [Core Plugins](https://github.com/keyiflerolsun/KekikStream/tree/master/KekikStream/Plugins)
- 🔗 [Core Extractors](https://github.com/keyiflerolsun/KekikStream/tree/master/KekikStream/Extractors)

## 📋 Стандартні моделі
Для сумісності з WatchBuddy плагіни МАЮТЬ повертати:
- `MainPageResult`: для галерей на головній.
- `SearchResult`: для результатів пошуку.
- `MovieInfo` / `SeriesInfo`: для метаданих і епізодів.
- `ExtractResult`: для відтворюваних посилань (включно з referer і user-agent).

## ✅ Як додати провайдер у WatchBuddy
1. Відкрийте WatchBuddy.
2. Перейдіть у розділ **Providers**.
3. Вставте базовий URL (наприклад, `http://127.0.0.1:3310`).
4. Збережіть і активуйте провайдер.

Вимоги:
- Провайдер має віддавати `GET /api/v1/schema`.
- Відповідь має містити `provider_name` і `description` (а також опційні proxy URL).

## 🔌 Компонентна система
| Компонент | Відповідальність | Папка |
|-----------|------------------|------|
| **Plugin** | Обхід сайту, отримання метаданих і embed URL. | `Stream/Plugins/` |
| **Extractor** | Отримання фінальних відтворюваних посилань від хостинг-провайдерів. | `Stream/Extractors/` |

## ✨ Архітектура системи

```mermaid
graph TB
    subgraph WatchBuddyApp[📱 Клієнт WatchBuddy]
        UI[Користувацький інтерфейс]
        Player[Відеоплеєр]
    end

    subgraph Provider[🎬 Ваш провайдер]
        FastAPI[⚡ Точка входу FastAPI]
        Loader[🔌 Ядро завантажувача]

        subgraph LocalCode[Локальна розробка]
            P1[📺 Плагін RareFilmm]
            E1[🔗 Кастомний екстрактор]
        end
    end

    subgraph External[🌍 Веб]
        Target[Медіасайт]
        CDN[CDN із потоками]
    end

    UI -->|Пошук/Завантаження| FastAPI
    FastAPI --> Loader
    Loader --> P1
    P1 -->|Скрапінг| Target
    P1 -->|Запит посилання| E1
    E1 -->|Розв'язання| CDN
    CDN -->|Потік| Player

    style Provider fill:#2b2a29,stroke:#ef7f1a,stroke-width:2px
    style WatchBuddyApp fill:#242322,stroke:#0087a3,stroke-width:2px
```

## 📱 Ознайомтеся з екосистемою

WatchBuddy доступний на **Android** та **iOS**.

Щоб відкривати більше тайтлів і швидко додавати фільм чи серіал у room, ви також можете скористатися одним із сервісів:
- 🌐 **Stream Web:** https://stream.watchbuddy.tv
- 🤖 **Telegram-бот:** https://t.me/WatchBuddyRobot
