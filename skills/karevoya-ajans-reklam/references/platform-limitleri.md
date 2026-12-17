# Platform karakter sınırları ve ölçüler

**Son kontrol: Kasım 2026.** Platformlar bu değerleri sık değiştirir. Yayından önce reklam arayüzündeki önizlemeyle kontrol et; arayüz bu tablodan farklı bir şey söylüyorsa arayüz doğrudur.

İki tür sınır var:

- **Kesin sınır:** Aşarsan reklam kaydedilmez (Google RSA başlığı 30 gibi).
- **Önerilen/görünen uzunluk:** Daha uzun yazılabilir ama "Devamını gör" ile kesilir (Meta birincil metni gibi). Ana mesaj bu uzunluğun içinde bitmeli.

Türkçe karakterler (ı, ş, ğ, ç, ö, ü, İ) **tek karakter** sayılır. Boşluk ve noktalama da sayılır. Google yalnızca Çince/Japonca/Korece gibi çift genişlikli karakterleri 2 sayar. Emojiler platforma göre farklı sayılabilir; başlıklarda emoji kullanma.

## Google Ads

| Alan | Sınır | Adet | Tür | Kaynak |
|---|---|---|---|---|
| RSA başlık | 30 | en az 3, en fazla 15 | Kesin | Google Ads Yardım (answer/7684791) |
| RSA açıklama | 90 | en az 2, en fazla 4 | Kesin | aynı |
| Görünen URL yolu (path) | 15 (her biri) | 2 | Kesin | aynı |
| PMax başlık | 30 (en az biri 15 veya altı) | en az 3, en fazla 15 (önerilen 11+) | Kesin | Google Ads Yardım (answer/17091269) |
| PMax uzun başlık | 90 | en az 1, en fazla 5 | Kesin | aynı |
| PMax açıklama | 90 | en az 2, en fazla 5 | Kesin | aynı |
| PMax işletme adı | 25 | 1 (alan adı veya doğrulanmış işletme adıyla aynı) | Kesin | aynı |
| PMax video | 10 sn ve üzeri; yatay, kare, dikey | en fazla 15 | — | aynı. Video yüklenmezse Google otomatik video üretebilir. |
| Site bağlantısı (sitelink) metni | 25 | — | Kesin | Google Ads Yardım (answer/2375416) |
| Site bağlantısı açıklama satırı | 35 (yaygın bilinen değer) | 2 | Kesin | Bu oturumda resmi sayfadan doğrulanmadı; arayüzde kontrol et |
| Ek bilgi (callout) | 25 (yaygın bilinen değer) | — | Kesin | Bu oturumda doğrulanmadı; arayüzde kontrol et |
| YouTube / Demand Gen metin alanları | — | — | — | Bu oturumda doğrulanmadı. Kampanya türüne göre değişiyor; Google Ads arayüzündeki sayaçlara bak. |

**RSA kuralları:** Google başlıkları ve açıklamaları karıştırarak gösterir. Her başlık tek başına ve herhangi bir başka başlıkla yan yana anlamlı olmalı. Sabitleme (pin) Google'ın en iyi kombinasyonu bulmasını kısıtlar; sadece marka/yasal zorunluluk varsa kullan. Google bir reklam grubunda en fazla 3 etkin RSA'ya izin verir (kaynak repodaki bilgi; arayüzde kontrol et), genelde 2-3 RSA yeterlidir.

## Meta (Facebook / Instagram)

| Alan | Önerilen uzunluk | Tür | Kaynak |
|---|---|---|---|
| Birincil metin (Feed, görsel) | 50-150 karakter | Önerilen | Meta Reklam Rehberi, Facebook Feed görsel |
| Başlık (Feed, görsel) | 27 karakter | Önerilen | aynı |
| Açıklama | Rehber sayfasında belirtilmiyor; birçok yerleşimde görünmez | — | — |
| Birincil metin (Instagram Reels) | ~44 karakter görünür | Önerilen | Meta Reklam Rehberi, Instagram Reels video |

Not: Pek çok eski kaynak "birincil metin 125, başlık 40, açıklama 30" der. Meta'nın Kasım 2026'daki rehberi Feed başlığı için 27 öneriyor. Güvenli yaklaşım: **ana mesajı ilk 125 karakterde bitir, başlığı 27-40 arasında tut**; uzun metin yazılacaksa ilk cümle tek başına satmalı.

Ölçüler (Meta rehberi):

| Yerleşim | Oran | Önerilen çözünürlük | Not |
|---|---|---|---|
| Facebook Feed görsel | 4:5 | 1440 × 1800 | |
| Instagram Reels / Hikâye | 9:16 | 1440 × 2560 | Güvenli alan: üstten %14, alttan %35, yanlardan %6 boş bırak (profil, metin, düğme bu alanlara biner) |

## TikTok

| Alan | Değer | Tür | Kaynak |
|---|---|---|---|
| Reklam metni (caption) | ~100 karakter (Latin), "Devamını gör" ile kesilmemesi için | Önerilen | TikTok Ads yardım sayfası (rezervasyon akış içi reklam özellikleri) |
| Görünen ad (marka adı) | Kaynaklar çelişkili (2-20 veya 4-40 karakter) | — | Doğrulanmadı; Ads Manager'da kontrol et |
| Video | 9:16 dikey | — | |
| Spark Ads | Metin ve ad orijinal paylaşımdan gelir, değiştirilemez | — | Üçüncü taraf kaynaklar; doğrulanmadı |

## Karakter sayma

**Claude Code / dosya erişimi varsa:** Metinleri bir dosyaya satır satır yaz ve şu komutla say (Türkçe karakterleri doğru sayması için dosyayı UTF-8 okur):

```bash
python -c "import sys; [print(len(l.rstrip('\n')), '|', l.rstrip('\n')) for l in open(sys.argv[1], encoding='utf-8')]" metinler.txt
```

**Sohbet ortamında:** Elle say; sınıra 2 karakterden yakın olan her metne bir kısa alternatif ekle. Karakter sayısını her metnin yanına parantez içinde yaz: `Ücretsiz Kargo, 2 Gün Teslim (28)`.

**Sınırı aşan metin:** İşaretle ve kısaltılmış hâlini hemen altına yaz:

```
3. Yılbaşına Özel Pamuk Nevresim Takımları (39) ← SINIRI AŞIYOR
   → Yılbaşına Özel Nevresimler (26)
```

## Çok platformlu uyarlama sırası

En dar alandan başla, genişlet:

1. Google RSA başlığı (30): mesajın çekirdeği
2. Meta başlığı (27-40): bir iki kelime ekle
3. TikTok metni (~100): bağlam ve teklif
4. Meta birincil metin (125 görünür, devamı uzun olabilir): kanca + fayda + kanıt + çağrı
