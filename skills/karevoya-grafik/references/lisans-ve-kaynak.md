# Lisanslar: müşteri işinde neyi kullanabiliriz

Kural: **para kazanılan her iş müşteri işidir** (Karevoya'nın kendi tanıtımı da). "Ticari olmayan"
(NC) lisanslı model ve araçlar bu işlerde kullanılmaz. Şüphedeysen kullanma, kullanıcıya sor.

## Bu becerinin yerel araçları (hepsi serbest, ücretsiz, bu bilgisayarda kurulu)

| Araç | Ne için | Lisans | Durum |
|---|---|---|---|
| Playwright + Chromium | HTML → PNG/PDF | Apache-2.0 | Kurulu (venv) |
| Pillow, numpy | görsel işleme, kontrast ölçümü, CMYK | MIT-CMU / BSD | Kurulu |
| vtracer | PNG → SVG | MIT | Kurulu |
| rembg | arka plan silme altyapısı | MIT | Kurulu |
| BiRefNet (birefnet-general, birefnet-general-lite) | arka plan modeli | MIT | lite indirildi (~224 MB, `~/.rembg/models/`) |
| U²-Net (u2net), IS-Net (isnet-general-use) | arka plan modeli | Apache-2.0 | İlk kullanımda iner |
| WeasyPrint | gerçek PDF/X + CMYK | BSD-3 | **Kurulu değil** (Windows'ta GTK/Pango ister) |

## Kullanma (ticari işte yasak ya da riskli)

| Model / araç | Neden |
|---|---|
| BRIA RMBG-2.0 (rembg'de `bria-rmbg`) | CC BY-NC 4.0, ticari olmayan. Betik reddeder |
| FLUX.1 [dev], FLUX.2 [dev], FLUX.2 [klein] 9B | FLUX Non-Commercial License |
| imgly background-removal-js | AGPL (araç olarak içeride kullanılabilir, müşteriye verilen koda gömülmez) |
| Lisansı belirsiz modeller (GFPGAN/CodeFormer ağırlıkları vb.) | LICENSE okunmadan kullanılmaz |

Güvenli açık görsel modeller (ileride ekran kartı olursa): FLUX.2 [klein] 4B ve Qwen-Image
(Apache-2.0). Şu an bilgisayarda GPU ile yerel üretim yok; görsel üretim yalnız
`karevoya-higgsfield` üzerinden, fiyat ve onayla.

## Ücretli bağlantılar (yalnız kullanıcının açık onayıyla)
- **Higgsfield:** her görsel üretiminden önce `karevoya-higgsfield` becerisi yüklenir; en ucuz /
  önerilen / en kaliteli seçenek fiyatıyla sunulur, istem üç tur kontrol edilir, açık "evet"
  olmadan üretilmez. Üretilen görsele yazı ve logo yazdırılmaz; sonradan HTML'de eklenir.
- **Canva / Adobe Express:** kullanıcının hesabında tasarım oluşturur, dosya yükler ya da kredi
  harcar. Her oluşturma/yükleme/dışa aktarma için önce sor. Elle düzenlenebilir dosya isteyen
  müşteriler için uygundur.
- Stok fotoğraf (Adobe Stock vb.): lisans ücretlidir; yalnız onayla.

## Fontlar ve görseller
- Font: SIL OFL (Google Fonts) ya da müşterinin lisansını aldığı font. Ticari font dosyası
  internetten "bulunup" kullanılmaz.
- Fotoğraf: müşterinin kendi çekimi ya da lisansı belli kaynak. İnternetten bulunan görsel,
  başka markanın logosu, ünlü yüzü kullanılmaz.
- Gerçek kişi fotoğrafı (çalışan, müşteri): yazılı izin; çocuk varsa veli izni (KVKK).

## Kaynaklar (17 Aralık 2026'da okundu; metin kopyalanmadı, yöntem kendi sözümüzle yazıldı)
- whanoftheworld/graphic-skills (MIT): marka hafızası, ≤5 soru + önerilen cevap, 3 yön,
  okuma sırası, tek fikir, yer tutucu kuralı, eleştiri testleri (3 saniye, göz kısma, 200 px),
  logo 7 testi, kontrast betiği fikri.
- Loann110/blum_studio (AGPL-3.0, yalnız fikir): pikselde kontrast, taşma ve font sayısı kontrolü.
- designrique/ai-graphic-design-skill (MIT): teslim biçimleri.
- WCAG 2.2 kontrast formülü (W3C).
- Karevoya rapor: `Desktop/Karevoya/reports/GitHub video üretim araçları.md` bölüm 8 ve
  "Lisans riskleri"; notlar: `research_notes/GitHub video üretim araçları/graphic_design.md`.
