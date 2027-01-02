# 🛠️ Руководство разработчика

[English](./GUIDE.md) • [Türkçe](./GUIDE_TR.md) • [Français](./GUIDE_FR.md) • [Українська](./GUIDE_UK.md) • [हिन्दी](./GUIDE_HI.md)

## 1. Как создать плагин
Создать новый плагин просто: добавьте Python-файл в `Stream/Plugins/`. Минимальный пример:

```python
from KekikStream.Core import HTMLHelper, PluginBase, MainPageResult, SearchResult, MovieInfo, Episode, SeriesInfo, Subtitle, ExtractResult

class MyPlugin(PluginBase):
    name        = "MyPlugin"
    language    = "ru"
    main_url    = "https://example.com"
    favicon     = f"https://www.google.com/s2/favicons?domain={main_url}&sz=64"
    description = "Описание MyPlugin"

    # Список категорий на главной
    main_page   = {
      f"{main_url}/category/" : "Название категории"
    }

    async def get_main_page(self, page: int, url: str, category: str) -> list[MainPageResult]:
        # Соберите данные и верните список MainPageResult
        return results

    async def search(self, query: str) -> list[SearchResult]:
        # Верните список SearchResult
        return results

    async def load_item(self, url: str) -> MovieInfo | SeriesInfo:
        # Верните MovieInfo или SeriesInfo
        return details

    async def load_links(self, url: str) -> list[ExtractResult]:
        # self.collect_results(results, data)  — сбор результатов (list/single/None)
        # self.deduplicate(results)             — дедупликация по URL
        # await self.http.get(url)              — запрос через браузерную сессию (async)
        # Движок автоматически вызывает sync_subtitles(results) после load_links
        return links
```

## 2. Тестирование плагинов
Используйте встроенный валидатор, чтобы проверить совместимость с моделями WatchBuddy.

```bash
# Проверить все локальные плагины
make check

# Проверить конкретные плагины
make check p=RareFilmm
```

## 3. Приоритет Local-First
Этот SDK использует загрузчик **Local-First**:
- **локальные плагины** (`Stream/Plugins/`) загружаются приоритетно;
- **локальные экстракторы** (`Stream/Extractors/`) могут переопределять или расширять core extractors;
- среда разработки остается полностью воспроизводимой и изолированной.

## 📚 Референсные реализации
- 🔌 [Core Plugins](https://github.com/keyiflerolsun/KekikStream/tree/master/KekikStream/Plugins)
- 🔗 [Core Extractors](https://github.com/keyiflerolsun/KekikStream/tree/master/KekikStream/Extractors)

## 📋 Стандартные модели
Для совместимости с WatchBuddy плагины ДОЛЖНЫ возвращать:
- `MainPageResult`: для галерей на главной.
- `SearchResult`: для результатов поиска.
- `MovieInfo` / `SeriesInfo`: для метаданных и эпизодов.
- `ExtractResult`: для воспроизводимых ссылок (включая referer и user-agent).

## ✅ Как добавить провайдера в WatchBuddy
1. Откройте WatchBuddy.
2. Перейдите в раздел **Providers**.
3. Вставьте базовый URL (например, `http://127.0.0.1:3310`).
4. Сохраните и активируйте провайдер.

Требования:
- Провайдер должен отдавать `GET /api/v1/schema`.
- В ответе должны быть `provider_name` и `description` (плюс опциональные proxy URL).

## 🔌 Компонентная система
| Компонент | Ответственность | Папка |
|-----------|-----------------|------|
| **Plugin** | Обход сайта, получение метаданных и embed URL. | `Stream/Plugins/` |
| **Extractor** | Получение финальных воспроизводимых ссылок у хостинг-провайдеров. | `Stream/Extractors/` |

## ✨ Архитектура системы

```mermaid
graph TB
    subgraph WatchBuddyApp[📱 Клиент WatchBuddy]
        UI[Пользовательский интерфейс]
        Player[Видеоплеер]
    end

    subgraph Provider[🎬 Ваш провайдер]
        FastAPI[⚡ Точка входа FastAPI]
        Loader[🔌 Ядро загрузчика]

        subgraph LocalCode[Локальная разработка]
            P1[📺 Плагин RareFilmm]
            E1[🔗 Пользовательский экстрактор]
        end
    end

    subgraph External[🌍 Веб]
        Target[Медиа-сайт]
        CDN[CDN с потоками]
    end

    UI -->|Поиск/Загрузка| FastAPI
    FastAPI --> Loader
    Loader --> P1
    P1 -->|Скрапинг| Target
    P1 -->|Запрос ссылки| E1
    E1 -->|Разрешение| CDN
    CDN -->|Поток| Player

    style Provider fill:#2b2a29,stroke:#ef7f1a,stroke-width:2px
    style WatchBuddyApp fill:#242322,stroke:#0087a3,stroke-width:2px
```

## 📱 Откройте экосистему

WatchBuddy доступен на **Android** и **iOS**.

Чтобы находить больше тайтлов и быстро отправлять фильм или сериал в room, вы также можете использовать один из сервисов:
- 🌐 **Stream Web:** https://stream.watchbuddy.tv
- 🤖 **Telegram-бот:** https://t.me/WatchBuddyRobot
