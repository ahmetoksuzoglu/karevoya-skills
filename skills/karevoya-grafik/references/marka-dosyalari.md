# Marka hafızası: klasör düzeni ve şablonlar

Her müşterinin markası bir kez kurulur, sonra her grafik oradan okunur. Böylece aynı soruları
tekrar sormazsın ve renk, font, ses her işte aynı kalır.

## Klasör düzeni (müşteri başına)

```
musteriler/<marka>/
  marka-profili.md          (bütün ajans-* becerilerinin ortak dosyası: ses, kitle, kısıtlar)
  brand/
    BRAND.md                (görsel kurallar, kaçınılacaklar, logo kuralları, karar günlüğü)
    tokens.json             (renk hex + CMYK, font, kalınlık, boşluk, kontrast çiftleri)
    theme.css               (tokens.json'dan ÜRETİLİR: html_gorsel.py --tokens ... --tema-yaz ...)
    fonts/                  (OFL/serbest lisanslı font dosyaları + LISANS.txt)
    assets/logo/            (logo-renkli.svg, logo-siyah.svg, logo-beyaz.svg, ikon.svg, + PNG/PDF)
    assets/foto/            (müşterinin verdiği gerçek ürün fotoğrafları, asıl boyutta)
  grafik/<YYYY-AA-is-adi>/
    brif.md
    yonler.md               (3 yön ve seçilen)
    sablon.html  veri.json  (tek fikirli tasarım)
    teslim/                 (yalnız son dosyalar)
    teslim/_kontrol/        (betiklerin kontrol görselleri; müşteriye gitmez)
```

Kullanıcı başka bir yol verdiyse o geçerli. Karevoya'nın kendisi için: `Desktop/Karevoya/marka/`
(hazır dosyalar; **yeni logo üretilmez**, bkz. SKILL.md "Karevoya'nın kendi markası").

## Okuma sırası (her grafikten önce)
1. `marka-profili.md` (kim, kime, ne söylenmez)
2. `brand/BRAND.md` (görsel kurallar ve karar günlüğü: reddedilenleri tekrar önerme)
3. `brand/tokens.json` (değerler)
4. Varsa son iki işin `teslim/` görselleri (tutarlılık)

## BRAND.md şablonu

```markdown
# <Marka> — marka hafızası

## Özet
- **Ne:** (tek cümle, ne satıyor)
- **Kime:** (kitle, yaş, durum)
- **Tek cümle his:** (ör. "sıcak, ev yapımı, telaşsız")

## Ses
- Hitap: (sen / siz / tarafsız)
- Kullanılır: (kelimeler)
- Kullanılmaz: (kanıtsız iddialar, rakip adı, argo ...)

## Görsel kurallar
- Renk rolleri: zemin / yazı / ana / vurgu (hangisi yazıda kullanılmaz)
- Fontlar: başlık / metin (en fazla 2 aile), Türkçe harf kontrolü yapıldı mı
- Fotoğraf dili: (gerçek ürün, doğal ışık, yukarıdan ...)
- Kaçın: (sektör klişeleri, istenmeyen stiller)

## Logo
- Dosyalar: assets/logo/...
- En az boşluk: (ör. logo yüksekliğinin %25'i)
- En küçük boyut: (ör. 24 px / 12 mm)
- Yasak: döndürme, gölge, renk değiştirme, fotoğraf üstünde zemin olmadan

## Karar günlüğü
| Tarih | Karar | Neden | Reddedilen ve nedeni |
|---|---|---|---|
```

## tokens.json şablonu

```json
{
  "marka": "<Marka>",
  "surum": "YYYY-AA-GG",
  "renk": {
    "zemin": "#FFFFFF",
    "yazi": "#1A1A1A",
    "ana": "#000000",
    "vurgu": "#000000",
    "acik": "#FFFFFF"
  },
  "renk_cmyk": {
    "_not": "Yaklaşık; matbaanın profiliyle prova al. Müşterinin Pantone/CMYK değeri varsa onu yaz.",
    "ana": [0, 0, 0, 100]
  },
  "font": {
    "baslik": "'Fontun Adı', Georgia, serif",
    "govde": "'Fontun Adı', 'Segoe UI', Arial, sans-serif"
  },
  "kalinlik": { "baslik": "700", "govde": "400" },
  "bosluk": { "kenar": "6vmin", "aralik": "2vmin" },
  "kose": { "yuvarlak": "999px", "kart": "3vmin" },
  "kontrast_ciftleri": [
    {"yazi": "renk.yazi", "zemin": "renk.zemin", "tur": "normal"},
    {"yazi": "renk.acik", "zemin": "renk.ana", "tur": "normal"}
  ]
}
```

Kurallar:
- Şablonda sabit renk/font yazılmaz; her şey `var(--renk-ana)`, `var(--font-baslik)` gibi gelir.
  Adlandırma: `renk.ana` → `--renk-ana`, `bosluk.kenar` → `--bosluk-kenar`.
- `_` ile başlayan alanlar ve `*_cmyk`, `kontrast_ciftleri` CSS'e yazılmaz.
- Her yeni renk eklendiğinde `kontrast_kontrol.py --tokens tokens.json` çalıştır; kalan çifti
  BRAND.md'ye "yazıda kullanılmaz" diye yaz.

## Font kuralları
- Müşteri işinde **serbest lisanslı** font (Google Fonts'taki SIL OFL fontlar gibi) kullan,
  dosyasını `brand/fonts/` içine koy ve şablonda bağla:
  ```css
  @font-face { font-family: 'Marka Baslik'; src: url('../brand/fonts/MarkaBaslik-Bold.woff2') format('woff2'); font-weight: 700; }
  ```
  (yol şablonun klasörüne göre). Windows fontları (Segoe UI, Georgia, Arial) bu bilgisayarda
  görsel üretmek için kullanılabilir ama dosyaları müşteriye verilmez; müşteri kendi tarafında
  düzenleyecekse serbest font seç.
- Türkçe harf kontrolü: `html_gorsel.py --kontrol` her yazıda gerçekten kullanılan fontu bulur;
  "yedek fontla çizildi" diyorsa fontta ç ğ ı İ ö ş ü eksiktir, o fontu bırak.
- `<html lang="tr">` zorunlu: büyük harfe çevirmede "i" → "İ", "ı" → "I" doğru olur.

## theme.css
Elle yazılmaz; tokens.json değişince yeniden üret:
```
python <beceri>/scripts/html_gorsel.py --tokens brand/tokens.json --tema-yaz brand/theme.css
```
Canva ya da Adobe Express'e elle aktarılacak işlerde renk kodlarını buradan kopyala.
