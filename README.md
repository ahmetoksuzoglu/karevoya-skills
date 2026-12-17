# Karevoya Skills

Türkçe çalışan, yapay zekâ ile video, reklam ve tasarım üretimi için **Claude becerileri** (Agent Skills).
Karevoya Stüdyo'nun kendi yapımlarında kullandığı iş akışlarından derlendi.

*Claude Agent Skills for Turkish-language AI video production, advertising and design. Skill texts are in Turkish.*

## Beceriler

| Beceri | Ne yapar |
|---|---|
| **karevoya-yapim** | Video yapım yöneticisi: senaryo kilidi → plan listesi → **animatik onay kapısı** → bütçe → üretim → kurgu. Kredi harcamadan önce sahneyi kareler ve seslerle izletir (ffmpeg), her harcamayı ve tekrar nedenini yapım defterine yazar. Yapay zekâ, canlı çekim ve karma yapımlar için. |
| **karevoya-higgsfield** | Higgsfield'de her işi doğru modelle, en ucuza ve tek seferde tutturmak için: fiyatlı seçenekler, üç turlu istem kontrolü, 84 maddelik hata kataloğu. |
| **karevoya-seedance-tr** | Seedance 2.5 ile Türkçe konuşan yapay zekâ videosu: istem kalıbı, dudak uyumu, ön kontrol listesi. |
| **karevoya-ajans-video** | Müşteri video işi: brif, konsept, senaryo, storyboard, üretim yolu ve maliyet, teslim ölçüleri. |
| **karevoya-ajans-reklam** | Ücretli reklam: kampanya planı, Google/Meta/TikTok metinleri, hedefleme, bütçe, raporlama, yasal kontrol. |
| **karevoya-sosyal-medya** | Organik sosyal medya: içerik takvimi, gönderi metni, Reels fikri, hashtag, yorum/DM yanıtı. |
| **karevoya-grafik** | Grafik tasarım: marka dosyası, HTML/SVG şablonla tasarım, kontrast ve Türkçe harf kontrolü, baskı ve dijital teslim. |
| **karevoya-web-tasarim** | Web sitesi görsel tasarımı ve teslim öncesi denetim (erişilebilirlik, 375/1440 px, Lighthouse). |
| **karevoya-web-seo** | Site metni, Türkçe SEO, yerel SEO, schema, KVKK/çerez/ETBİS kontrol listesi. |

Beceriler birbirine devreder: örneğin karevoya-ajans-video brifi yazar, üretimi karevoya-seedance-tr ya da karevoya-higgsfield'e bırakır; karevoya-yapim sırayı ve bütçeyi tutar.

## Kurulum

**claude.ai (web, masaüstü, mobil):** [Releases](../../releases/latest) sayfasından istediğin `.skill` dosyasını indir → claude.ai → Ayarlar → Yetenekler (Capabilities) → Beceriler → *Beceri yükle*.

**Claude Code:** depoyu indir, istediğin beceri klasörünü `~/.claude/skills/` altına kopyala:

```bash
git clone https://github.com/ahmetoksuzoglu/karevoya-skills.git
cp -r karevoya-skills/skills/karevoya-yapim ~/.claude/skills/
```

Beceriler ilgili iş konuşulduğunda kendiliğinden açılır; adını anmak gerekmez.

## Gereksinimler

- Betikli beceriler için Python 3.10+ ve **ffmpeg** (karevoya-yapim, karevoya-ajans-video).
- karevoya-grafik ve karevoya-web-tasarim betikleri için Playwright + Chromium (her becerinin SKILL.md'sinde kurulum notu var).
- Higgsfield ve Seedance becerileri ilgili hesabı ve Claude bağlantısını (connector) gerektirir. Beceriler kredi harcamadan önce her zaman fiyatı söyler ve onay ister.

## Lisans

[Apache License 2.0](LICENSE) © 2026 Karevoya Stüdyo.
Bazı beceriler açık kaynak çalışmalardan uyarlanmıştır; özgün lisanslar ve kaynaklar her becerinin `references/` klasöründe ve [THIRD_PARTY.md](THIRD_PARTY.md) dosyasında yer alır.

Higgsfield, Seedance, Claude ve diğer ürün adları sahiplerinin markalarıdır; bu depo onlarla bağlantılı değildir.
