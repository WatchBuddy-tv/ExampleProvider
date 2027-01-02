# 🛠️ डेवलपर गाइड

[English](./GUIDE.md) • [Türkçe](./GUIDE_TR.md) • [Français](./GUIDE_FR.md) • [Русский](./GUIDE_RU.md) • [Українська](./GUIDE_UK.md)

## 1. नया प्लगइन कैसे बनाएँ
नया प्लगइन बनाना उतना ही सरल है जितना Stream/Plugins/ में एक Python फ़ाइल जोड़ना। न्यूनतम उदाहरण:

```python
from KekikStream.Core import HTMLHelper, PluginBase, MainPageResult, SearchResult, MovieInfo, Episode, SeriesInfo, Subtitle, ExtractResult

class MyPlugin(PluginBase):
    name        = "MyPlugin"
    language    = "hi"
    main_url    = "https://example.com"
    favicon     = f"https://www.google.com/s2/favicons?domain={main_url}&sz=64"
    description = "MyPlugin विवरण"

    main_page   = {
      f"{main_url}/category/" : "श्रेणी नाम"
    }

    async def get_main_page(self, page: int, url: str, category: str) -> list[MainPageResult]:
        return results

    async def search(self, query: str) -> list[SearchResult]:
        return results

    async def load_item(self, url: str) -> MovieInfo | SeriesInfo:
        return details

    async def load_links(self, url: str) -> list[ExtractResult]:
        return links
```

## 2. प्लगइनों का परीक्षण
बिल्ट-इन validator का उपयोग करें, ताकि यह सुनिश्चित हो सके कि आपका प्लगइन WatchBuddy मॉडलों के साथ संगत है।

```bash
make check
make check p=RareFilmm
```

## 3. लोकल-फर्स्ट प्राथमिकता
यह SDK लोकल-फर्स्ट लोडर का उपयोग करता है:
- स्थानीय Plugins को प्राथमिकता से लोड किया जाता है।
- स्थानीय Extractors, core extractors को बढ़ा या ओवरराइड कर सकते हैं।
- इससे आपका विकास वातावरण पुनरुत्पाद्य और अलग बना रहता है।

## 📚 संदर्भ कार्यान्वयन
- 🔌 https://github.com/keyiflerolsun/KekikStream/tree/master/KekikStream/Plugins
- 🔗 https://github.com/keyiflerolsun/KekikStream/tree/master/KekikStream/Extractors

## 📋 मानक मॉडल
WatchBuddy संगतता के लिए प्लगइनों को ये मॉडल लौटाने चाहिए:
- MainPageResult
- SearchResult
- MovieInfo / SeriesInfo
- ExtractResult

## ✅ अपना प्रदाता WatchBuddy में जोड़ें
1. WatchBuddy खोलें।
2. प्रदाता अनुभाग में जाएँ।
3. अपना बेस URL चिपकाएँ, जैसे http://127.0.0.1:3310।
4. सहेजें और प्रदाता सक्रिय करें।

आवश्यकताएँ:
- प्रदाता को GET /api/v1/schema उपलब्ध कराना होगा।
- प्रतिक्रिया में provider_name और description फ़ील्ड होने चाहिए। प्रॉक्सी URL वैकल्पिक हैं।

## 🔌 घटक प्रणाली
| घटक | ज़िम्मेदारी | फ़ोल्डर |
|------|-------------|---------|
| Plugin | साइट ब्राउज़ करना, मेटाडेटा और एम्बेड URL लाना | Stream/Plugins/ |
| Extractor | होस्टिंग सेवाओं से अंतिम चलने योग्य लिंक निकालना | Stream/Extractors/ |

## ✨ सिस्टम संरचना

```mermaid
graph TB
    subgraph WatchBuddyApp[📱 WatchBuddy क्लाइंट]
        UI[उपयोगकर्ता इंटरफ़ेस]
        Player[वीडियो प्लेयर]
    end

    subgraph Provider[🎬 आपका स्रोत-प्रदाता]
        FastAPI[⚡ FastAPI प्रवेश]
        Loader[🔌 लोडर कोर]

        subgraph LocalCode[स्थानीय विकास]
            P1[📺 RareFilmm प्लगइन]
            E1[🔗 अनुकूलित एक्सट्रैक्टर]
        end
    end

    subgraph External[🌍 वेब]
        Target[मीडिया वेबसाइट]
        CDN[रॉ स्ट्रीम CDN]
    end

    UI -->|खोजें/लोड करें| FastAPI
    FastAPI --> Loader
    Loader --> P1
    P1 -->|स्क्रैप| Target
    P1 -->|लिंक अनुरोध| E1
    E1 -->|समाधान| CDN
    CDN -->|स्ट्रीम| Player
```

## 📱 इकोसिस्टम देखें

WatchBuddy Android और iOS पर उपलब्ध है।

ज़्यादा शीर्षक खोजने और उन्हें जल्दी से कमरे में भेजने के लिए आप इन सेवाओं का भी उपयोग कर सकते हैं:
- 🌐 Stream वेब: https://stream.watchbuddy.tv
- 🤖 Telegram बॉट: https://t.me/WatchBuddyRobot
