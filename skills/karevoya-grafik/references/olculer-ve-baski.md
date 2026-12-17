# Ölçüler ve baskı kontrol listesi

**Platform ölçüleri sık değişir. Teslimden önce platformun güncel yardım sayfasından kontrol et.**
Aşağıdakiler 17 Aralık 2026 itibarıyla yaygın kullanılan değerlerdir (kaynak: graphic-skills
make-graphic listesi ve platform alışkanlıkları); doğrulanmamış olanlar "kontrol et" diye işaretli.

## Sosyal medya ve ekran (piksel)

| İş | Ölçü | `--olcu` adı | Not |
|---|---|---|---|
| Instagram akış gönderisi (önerilen) | 1080×1350 (4:5) | instagram-dikey | Akışta en çok yer kaplayan oran |
| Instagram kare | 1080×1080 | instagram-kare | Profil ızgarası 3:4 kırpabilir, kontrol et |
| Instagram carousel | 1080×1350 her kart | instagram-dikey | Bütün kartlar aynı oranda olmalı |
| Story / Reels kapağı / TikTok / WhatsApp durum | 1080×1920 (9:16) | story | Üst ~250 px, alt ~340 px platform düğmeleri: yazı koyma |
| Reels kapağının profilde görünen kısmı | ortadaki 1080×1440 civarı | — | Kontrol et |
| YouTube küçük görsel (thumbnail) | 1280×720 (16:9) | youtube-kapak | 2 MB altı; sağ altta süre etiketi yazıyı kapatır |
| YouTube kanal kapağı | 2560×1440 | youtube-banner | Her cihazda görünen güvenli alan ortada ~1546×423 |
| YouTube profil | 800×800 | youtube-profil | Daire olarak kırpılır |
| Facebook gönderi | 1080×1350 | facebook-gonderi | |
| Facebook kapak | 1640×624 | facebook-kapak | Telefonda kenarlar kırpılır, kontrol et |
| LinkedIn gönderi | 1200×1200 | linkedin-gonderi | |
| LinkedIn kapak | 1584×396 | linkedin-kapak | |
| X (Twitter) gönderi | 1600×900 | x-gonderi | |
| Link önizleme (web, WhatsApp paylaşımı) | 1200×630 | link-onizleme | |

Kurallar:
- PNG teslim et (yazılı grafikte JPG harfleri bozar). Fotoğraf ağırlıklı ve çok büyükse JPG %90+.
- Tam ölçüde üret (`--olcek 1`). Ölçü dışı yükleme platformda kırpılır ya da sıkıştırılır.
- Önemli yazı ve logo kenardan en az %5–7 içeride.
- Carousel'de her kartın kendi başına da anlaşılır olması gerekir (paylaşımda tek kart görünebilir).

## Baskı ölçüleri (mm, kesim ölçüsü)

| İş | Ölçü | `--sayfa` |
|---|---|---|
| A3 afiş | 297×420 | A3 |
| A4 menü / el ilanı | 210×297 | A4 |
| A5 el ilanı / masa menüsü | 148×210 | A5 |
| A6 kart | 105×148 | A6 |
| DL broşür / uzun menü | 99×210 | DL |
| Kartvizit (Türkiye'de yaygın) | 85×55 | kartvizit (matbaaya sor: 90×50 de yaygın) |
| Kare menü | 210×210 | kare-menu |
| Afiş | 500×700, 700×1000 | 50x70, 70x100 |
| Etiket / ambalaj | matbaanın verdiği **kesim şablonu (bıçak izi)** ölçüsü | 60x40 gibi mm yaz |

## Baskı kontrol listesi (her baskı işinde, matbaaya göndermeden önce)

1. **Matbaanın şartını önce iste:** dosya biçimi (PDF/X-1a, PDF/X-4, yüksek çözünürlüklü PDF),
   renk profili (ör. ISO Coated v2 / FOGRA39, FOGRA51), taşma payı, kesim işareti isteyip istemediği,
   kâğıt (kuşe/mat/kraft), etiket ve ambalajda bıçak izi dosyası.
2. **Taşma payı (bleed):** her kenarda 3 mm (matbaa başka diyorsa o). Zemin rengi ve fotoğraf
   kesim çizgisini 3 mm aşar. `pdf_olustur.py --baski --tasma 3`.
3. **Güvenli alan:** yazı, logo, QR kod kesim çizgisinden en az 3–5 mm içeride (`var(--guvenli)`).
   Betik 3 mm'den yakın yazıyı SORUN diye bildirir.
4. **Çözünürlük:** fotoğraflar son baskı boyutunda en az 300 dpi. Betik düşük olanı bildirir.
   Büyük afişte (70×100) 150 dpi çoğu zaman yeter, matbaaya sor.
5. **Renk:** ekran RGB, baskı CMYK. Parlak mor, neon yeşil, canlı turuncu CMYK'da donuklaşır;
   müşteriyi önceden uyar. Marka rengi kritikse Pantone/CMYK değerini müşteriden iste
   ve `tokens.json` → `renk_cmyk`'a yaz. Islak prova iste.
6. **Siyah:** küçük yazı tek siyah (0/0/0/100). Büyük siyah zeminler matbaanın önerdiği
   zengin siyah (ör. 40/30/30/100); bunu ancak gerçek CMYK dosyada ayarlayabilirsin (bkz. sınır).
7. **Fontlar:** dijital PDF'de gömülü gelir (Chromium gömer). Baskı provasında yazı resim
   olarak gömülür, font sorunu olmaz ama küçük yazı 300 dpi'da biraz yumuşar; 6 pt altı yazı kullanma.
8. **Türkçe:** ç ğ ı İ ö ş ü doğru mu, büyük harfte "İ" noktalı mı, tire ve tırnaklar doğru mu.
9. **Zorunlu bilgiler (gıda etiketi/ambalaj):** ürün adı, içindekiler, alerjenler, net miktar,
   son tüketim tarihi alanı, üretici adı-adresi, işletme kayıt numarası, saklama koşulları,
   menşe, beslenme bildirimi gibi alanlar Türk Gıda Kodeksi Etiketleme Yönetmeliği'ne
   tabidir. **Bu beceri mevzuatı doğrulamadı**: alan listesini ve metni müşteriden (gıda
   mühendisi/danışmanı) al, eksikse `[GEREKLİ: ...]` bırak. Barkodu müşteri verir (GS1 Türkiye).
10. **Son kontrol:** PDF'i %100 büyütmede baştan sona incele; bir de A4'e evde çıktı alıp
    gerçek boyutta oku.

## Bu bilgisayarda baskı dosyası: ne yapılabilir, ne yapılamaz

| İhtiyaç | Durum |
|---|---|
| Dijital PDF (e-posta, WhatsApp, ekran menüsü), vektör yazı | **Var:** `pdf_olustur.py --sayfa A5` (Playwright) |
| 300 dpi baskı provası, 3 mm taşma, kesim işareti, CMYK | **Var:** `pdf_olustur.py --baski --kesim-isareti` (Pillow; matbaanın ICC profili `--icc` ile) |
| Gerçek PDF/X-1a / PDF/X-4, vektör yazı + CMYK, TrimBox/BleedBox | **Yok.** WeasyPrint Windows'ta GTK/Pango ister; pip ile tek başına çalışmadı (17 Ara 2026 denendi). Seçenekler: (a) matbaaya RGB yüksek çözünürlüklü PDF gönder, dönüşümü matbaa yapsın (çoğu dijital baskı merkezi kabul eder); (b) kullanıcı onayıyla WeasyPrint'in resmî Windows paketi ya da MSYS2 kurulumu; (c) Adobe bağlantısıyla (Acrobat/Express) dönüşüm, yalnız kullanıcı onayıyla. |
| Spot renk (Pantone), yaldız, lak, gofre katmanı | **Yok.** Matbaanın grafikerine ya da Illustrator'a bırak. |
| Kutu/etiket bıçak izi çizimi | **Yok.** Matbaadan bıçak izi dosyasını iste; tasarımı onun ölçüsüne kur. |
