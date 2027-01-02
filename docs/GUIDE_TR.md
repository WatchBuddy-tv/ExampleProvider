# 🛠️ Geliştirici Kılavuzu

[English](./GUIDE.md) • [Français](./GUIDE_FR.md) • [Русский](./GUIDE_RU.md) • [Українська](./GUIDE_UK.md) • [हिन्दी](./GUIDE_HI.md)

## 1. Yeni Bir Eklenti (Plugin) Oluşturma
Yeni bir eklenti oluşturmak, `Stream/Plugins/` dizinine bir Python dosyası eklemek kadar basittir. İşte temel bir taslak:

```python
from KekikStream.Core import HTMLHelper, PluginBase, MainPageResult, SearchResult, MovieInfo, Episode, SeriesInfo, Subtitle, ExtractResult

class MyPlugin(PluginBase):
    name        = "MyPlugin"
    language    = "tr"
    main_url    = "https://example.com"
    favicon     = f"https://www.google.com/s2/favicons?domain={main_url}&sz=64"
    description = "MyPlugin description"

    # Ana Sayfadaki Kategorilerin Listesi
    main_page   = {
      f"{main_url}/category/" : "Category Name"
    }

    async def get_main_page(self, page: int, url: str, category: str) -> list[MainPageResult]:
        # Web sitesini tara ve MainPageResult listesi dön
        return results

    async def search(self, query: str) -> list[SearchResult]:
        # Arama yap ve SearchResult listesi dön
        return results

    async def load_item(self, url: str) -> MovieInfo | SeriesInfo:
        # Film veya Dizi bilgisini (MovieInfo/SeriesInfo) dön
        return details

    async def load_links(self, url: str) -> list[ExtractResult]:
        # self.collect_results(results, data)  — extract sonuçlarını topla (list/tekil/None)
        # self.deduplicate(results)             — URL bazlı tekrar kaldırma
        # await self.http.get(url)              — tarayıcı oturumuyla istek (async)
        # Engine load_links sonrası otomatik sync_subtitles çalıştırır
        return links
```

## 2. Eklentilerinizi Test Etme
Eklentilerinizin WatchBuddy modelleriyle uyumlu olduğunu doğrulamak için yerleşik doğrulayıcıyı kullanın. Bu araç Keşif, Arama, Meta Veri ve Yayın çıkarma işlemlerini otomatik olarak test eder.
```bash
# Tüm yerel eklentileri test et
make check

# Belirli eklentileri test et
make check p=RareFilmm
```

## 3. Yerel Öncelikli Çalışma
Bu SDK **Yerel Öncelikli** bir yükleyici kullanır. Bu dizinden çalıştırıldığında:
- **Yerel Pluginler** (`Stream/Plugins/`) sadece bu dizinden yüklenir.
- **Yerel Extractorlar** (`Stream/Extractors/`) sistemdekileri ezmek veya yeni özellik eklemek için kullanılabilir.
- Bu sayede geliştirme ortamınız tamamen izole ve güvenli kalır.

## 📚 Referans Uygulamalar
İlham mı arıyorsunuz? Profesyonel örnekler için ana KekikStream kütüphanesini inceleyebilirsiniz:
- 🔌 [Çekirdek Pluginler](https://github.com/keyiflerolsun/KekikStream/tree/master/KekikStream/Plugins)
- 🔗 [Çekirdek Extractorlar](https://github.com/keyiflerolsun/KekikStream/tree/master/KekikStream/Extractors)

## 📋 Standart Modeller
Eklentileriniz, WatchBuddy ile uyumlu olması için şu standart modelleri dönmelidir:
- `MainPageResult`: Ana sayfa galerileri için.
- `SearchResult`: Arama sonuçları için.
- `MovieInfo` / `SeriesInfo`: Meta veriler ve bölümler için.
- `ExtractResult`: Oynatılabilir linkler (referer ve user-agent dahil) için.

## ✅ Sağlayıcıyı WatchBuddy’ye Ekleme
1. WatchBuddy’i açın.
2. **Providerlar** bölümüne gidin.
3. Base URL’i yapıştırın (örn. `http://127.0.0.1:3310`).
4. Kaydedip sağlayıcıyı etkinleştirin.

Gereksinimler:
- Sağlayıcı `GET /api/v1/schema` endpoint’ini sunmalıdır.
- Cevapta `provider_name` ve `description` alanları bulunmalıdır (opsiyonel proxy URL’leri dahil edilebilir).

## 🔌 Bileşen Sistemi
| Bileşen | Sorumluluk | Klasör |
|-----------|----------------|--------|
| **Plugin** | Siteyi tarama, meta verileri ve embed linklerini getirme. | `Stream/Plugins/` |
| **Extractor** | Hosting servislerinden oynatılabilir final linklerini çözme. | `Stream/Extractors/` |

## ✨ Sistem Mimarisi

```mermaid
graph TB
    subgraph WatchBuddyApp[📱 WatchBuddy İstemcisi]
        UI[Kullanıcı Arayüzü]
        Player[Video Oynatıcı]
    end

    subgraph Provider[🎬 Sağlayıcınız]
        FastAPI[⚡ FastAPI Girişi]
        Loader[🔌 Yükleyici Çekirdeği]

        subgraph LocalCode[Yerel Kodlar]
            P1[📺 RareFilmm Plugin]
            E1[🔗 Özel Extractor]
        end
    end

    subgraph External[🌍 Web]
        Target[Medya Web Sitesi]
        CDN[Ham Yayın CDN]
    end

    UI -->|Arama/Yükleme| FastAPI
    FastAPI --> Loader
    Loader --> P1
    P1 -->|Tarama| Target
    P1 -->|Link İsteği| E1
    E1 -->|Çözümleme| CDN
    CDN -->|Yayın| Player

    style Provider fill:#2b2a29,stroke:#ef7f1a,stroke-width:2px
    style WatchBuddyApp fill:#242322,stroke:#0087a3,stroke-width:2px
```

## 📱 Ekosisteme Göz Atın

WatchBuddy **Android** ve **iOS**'ta kullanılabilir.

Daha fazla içerik keşfetmek ve bir film ya da diziyi odaya aktarmak için şu servisleri de kullanabilirsiniz:
- 🌐 **Stream Web:** stream.watchbuddy.tv
- 🤖 **Telegram Bot:** t.me/WatchBuddyRobot
