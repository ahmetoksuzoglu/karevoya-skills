# Reklam metni yazımı

Çıktı şablonu: [sablonlar.md](sablonlar.md) → "Reklam metni paketi". Karakter sınırları: [platform-limitleri.md](platform-limitleri.md).

## Önce topla

- Platform ve format (Google Arama RSA, PMax, Meta Feed/Reels/Hikâye, TikTok)
- Ürün/teklif, fiyat, kampanya şartları ve tarihleri
- Kime, hangi farkındalık seviyesinde (sorunun farkında değil / sorunun farkında / çözümleri araştırıyor / markayı tanıyor)
- Marka profili: ton, sen/siz, kullanılan/kaçınılan kelimeler, yasal kısıtlar
- **Gerçek malzeme:** müşteri yorumları, sık sorulan sorular, reklam yorumlarındaki itirazlar, en iyi performans göstermiş eski reklamlar. Bunlar varsa metni bunlardan kur; müşterinin kendi kelimeleri, ajansın uydurduğu sloganlardan iyi çalışır.
- Önceki performans verisi (varsa): hangi başlık/açı kazandı, hangisi kaybetti

Malzeme yoksa yine yaz, ama yorum veya istatistik **uydurma**: `[GEREKLİ: gerçek müşteri yorumu]` koy.

## 1. Açıları belirle (3-5 tane)

Açı, birinin tıklaması için farklı bir **neden**dir. Bir pakette aynı cümlenin eş anlamlılarını değil, farklı açıları dene.

| Açı | Türkçe örnek |
|---|---|
| Sorun / dert | "Sabah kalktığınızda nevresim buruşuk mu?" |
| Sonuç / kazanç | "Yaz gecelerinde serin uyku" |
| Sosyal kanıt | "[GEREKLİ: gerçek yorum sayısı] yorumda 4,8 puan" |
| Teklif | "Peşin fiyatına 6 taksit, ücretsiz kargo" |
| Kimlik / kime | "Yeni ev kuranlar için başlangıç seti" |
| Karşılaştırma (dikkatli) | "Tek renk yerine çift taraflı: iki görünüm tek takımda" (rakip adı yok) |
| Kullanım anı | "Misafir odası 10 dakikada hazır" |
| İtiraz giderme | "Beden/ölçü tutmazsa iade kargosu bizden" |
| Aciliyet (gerçekse) | "İndirim 31 Aralık'ta bitiyor" |

## 2. Her açı için varyasyon üret

Kelime seçimi, somutluk (rakam vs. genel), ton (soru / emir / düz cümle) ve yapıyı (kısa vurgu / tam fayda cümlesi) değiştir.

## 3. Sınırı ve yasayı kontrol et

Karakter sayısını yaz, aşanı kısalt. İddiaları [yasal-kontrol-listesi.md](yasal-kontrol-listesi.md) ile karşılaştır.

## 4. Yüklemeye hazır düzenle

Platformun alan adlarıyla (Başlık 1-15, Açıklama 1-4, Birincil metin, Başlık, CTA düğmesi) sırala; 10'dan fazla varyasyon varsa tablo/CSV olarak da ver.

## Türkçe yazım kuralları

**Güçlü başlık:**
- Somut ("2 iş gününde kargoda") > belirsiz ("Hızlı teslimat")
- Fayda ("Serin uyuyun") > özellik ("Bambu lifi")
- Etken çatı ("Siparişinizi bugün verin") > edilgen ("Sipariş verilebilir")
- Rakam varsa kullan (ama kanıtlanabilir olsun)

**Kaçın:**
- Belgesiz üstünlük: "En iyi", "Türkiye'nin 1 numarası", "Tek", "Lider", "%100", "Garantili" (belge varsa kaynağıyla birlikte kullanılabilir; bkz. yasal liste)
- TAMAMI BÜYÜK HARF, çoklu ünlem (!!!), tıklama tuzağı
- Açılış sayfasının karşılamadığı vaat
- Ürün adını kısaltmak veya takma adla yazmak (müşteri onaylamadıysa tam adı kullan)
- Sen/siz karışımı
- Yabancı kelime yığını ("Exclusive deal'ı kaçırma") marka bu dili konuşmuyorsa

**Yapay zekâ kokan kalıplar (bir pakette hiçbiri olmasın):**
- "Sadece bir X değil, bir Y" / "X değil, Y" ile kurulan ters çevirme cümleleri. Y'yi doğrudan söyle.
- Art arda olumsuzlar: "Kurulum yok. Ücret yok. Dert yok." En önemlisini bırak, kalan yere bir bilgi koy.
- Kendi sorusunu cevaplayan kalıp: "Sonuç mu? 3 kat hız." / "En güzel yanı: ..."
- Hazır klişeler: "Hayalinizdeki ... sizi bekliyor", "... ile tanışın", "Fark yaratan ...", "Bir üst seviyeye taşıyın", "Kaçırılmayacak fırsat", "Şimdi tam zamanı"
- Boş kanca: genel "Kaydırmayı bırak!", "Kimsenin söylemediği gerçek". Kanca izleyiciye özgü bir şey söylemeli.
- Boş çağrı: "Hemen keşfedin", "Binlerce mutlu müşteriye katılın". Ne olacağını söyle: "Ölçü tablosuna bakın", "Sepete ekleyin, yarın kargoda".
- Reklam metninde uzun tire (—). Virgül veya nokta kullan.

**Paket içinde çeşitlilik:** On başlığın onu da aynı yapıyla başlıyorsa yeniden yaz.

## Google RSA çıktı biçimi

Kullanıcı Google Arama reklamı istediğinde şu sırayla ver (uzun çıktıda kesilirse en önemli yan bilgiler kaybolmasın diye RSA en sonda):

1. **Reklam grubu yapısı:** Her grup, teması, anahtar kelimeleri (eşleme türüyle) ve hangi RSA'nın gruba ait olduğu.
2. **Negatif kelimeler:** En az 8; kampanya düzeyi ve grup düzeyi ayrı. Arama terimi raporu yoksa bunlar "başlangıç listesi"dir, rapor gelince güncellenir.
3. **Site bağlantıları:** En az 4 (metin ≤25, açıklama satırları ≤35).
4. **Ek bilgiler (callout):** En az 4, her biri ≤25.
5. **RSA'lar:** Her biri için Son URL, Yol 1/Yol 2 (≤15), **15 başlık (≤30)**, **4 açıklama (≤90)**, sabitleme bilgisi (varsayılan: sabitleme yok).

15 başlığın önerilen karışımı:
- 3-4 anahtar kelime odaklı (aramayla eşleşen)
- 3-4 fayda odaklı
- 2-3 kanıt (yorum puanı, yıl, müşteri sayısı: **sadece gerçekse**)
- 2-3 harekete çağrı
- 1-2 farklılaştırıcı
- 1 marka adı

4 açıklamanın karışımı: fayda + kanıt / özellik + sonuç / teklif + çağrı / itiraz giderme + çağrı.

Göndermeden önce kontrol: her RSA'da tam 15 başlık ve 4 açıklama var mı, hepsi sınırın altında mı, sayılar yazılı mı, negatif liste ve grup yapısı var mı?

## Meta metin yapısı

- **Birincil metin:** İlk cümle kanca (görünen kısımda bitmeli). Sonra fayda, kanıt, teklif, çağrı. Uzun metin denenecekse satır araları kullan; Meta'nın uzun metinden kime göstereceğini daha iyi anladığını söyleyen uygulayıcılar var, kendi hesabında test et.
- **Başlık:** Teklif veya net fayda (27-40 karakter).
- **CTA düğmesi:** Meta'nın listesinden: "Alışveriş Yap", "Daha Fazla Bilgi Al", "Mesaj Gönder", "Kaydol", "Teklif Al" vb. Hedefe uygun olanı seç.
- **Emoji:** Marka tonuna uyuyorsa 1-2 tane; her satıra emoji koyma.
- **Kimlik kelimesi tekniği:** Kazanan bir reklamın kopyasını hedef kitleyi tanımlayan bir kelimeyle çoğalt: "Ev tekstilinde yılbaşı indirimi" → "**Yeni evliler** için yılbaşı nevresim seti" / "**Öğrenci evi** için uygun fiyatlı set". Kelime hem izleyiciye "bu benim için" dedirtir hem platforma kime göstereceğini anlatır. Not: Bu kadar yakın varyasyonlar Meta'da tek fikir gibi değerlendirilebilir; yeni kitleye ulaşmak için yeni fikir de gerekir.

## TikTok metin yapısı

- ~100 karakter: kanca + teklif. Asıl iş videoda; metin destekler.
- Videodaki konuşma ve ekran yazısı doğal, günlük Türkçe olsun; reklam filmi dili TikTok'ta sırıtır.
- Hashtag yığını yapma; 1-3 alakalı etiket yeter.

## Örnek paket (kurgusal marka, gösterim amaçlı)

*Marka: "Lavanta Ev Tekstili" (kurgusal). Ürün: pamuk saten nevresim takımı. Teklif: ücretsiz kargo, 6 taksit. Hitap: "siz".*

**Google RSA başlıkları (≤30):**
1. Pamuk Saten Nevresim Takımı (27)
2. Ücretsiz Kargo, 2 Gün Teslim (28)
3. 6 Taksit Seçeneğiyle Alın (25)
4. Çift Kişilik Takımlar Sitede (28)
5. Yumuşacık Pamuk Saten Seri (26)
6. Kolay İade, İade Kargosu Bizden (31) ← SINIRI AŞIYOR
   → İade Kargosu Bizden (19)
7. Yeni Sezon Renkleri Geldi (25)
8. Nevresiminizi Şimdi Seçin (25)

**Google RSA açıklamaları (≤90):**
1. Pamuk saten nevresim takımlarında 6 taksit ve ücretsiz kargo. Renkleri inceleyin. (81)
2. Çift kişilik takımlar 1.299 TL'den başlıyor. Siparişiniz 2 iş gününde kargoda. (78)

**Meta (Feed):**
- Birincil metin: "Sabah kalktığınızda yatağınız hâlâ düzgün görünsün. Pamuk saten nevresim takımlarında ücretsiz kargo ve 6 taksit." (113)
- Başlık: "6 Taksit, Ücretsiz Kargo" (24)
- CTA: Alışveriş Yap

Notlar: "1.299 TL'den başlıyor" ancak sitede bu fiyatta ürün varsa; "2 iş günü" ancak müşteri taahhüt ediyorsa; taksitli fiyat verilirse toplam fiyat + taksit sayısı + taksit tutarı birlikte (yasal liste).

## Performans verisiyle yineleme

Veri geldiyse (CSV, ekran görüntüsü, bağlı araç):

1. **Kazananları incele:** Hangi tema, yapı (soru/düz/rakamlı), kelime, uzunluk? Hangi metriğe göre kazandı (tıklama oranı mı, satış mı)? Kullanıcıya hangi metriğin önemli olduğunu sor.
2. **Kaybedenleri incele:** Çok genel mi, çok uzun mu, yanlış ton mu?
3. **Yeni varyasyonlar:** Kazanan temayı yeni ifadelerle sürdür, kazanan açıyı genişlet, 1-2 yeni açı dene, kaybeden kalıplardan kaçın.
4. **Yineleme kaydı tut:**

```
## Yineleme kaydı
- Tur / tarih:
- En iyi performans: [metin] — [metrik: değer]
- Kazanan kalıp:
- Yeni varyasyon sayısı:
- Denenen yeni açılar:
- Emekliye ayrılan açılar:
```

Bir reklamı çok erken öldürme: anlamlı gösterim ve harcama birikmeden (kaba bir kural olarak en az birkaç bin gösterim ve birkaç gün) hüküm verme. Bu eşik kaba bir uygulayıcı kuralıdır.

## Test hipotezi yazımı

Reklamla birlikte bir hipotez veriyorsan kaybedebilecek şekilde yaz:
- Zayıf: "Bu reklam gençlerde iyi tutar."
- Güçlü: "Taksit açılı başlık, ücretsiz kargo açılı kontrol reklamına göre 18-34 yaş grubunda daha yüksek tıklama oranı alır."

Metriği, kıyaslanan kontrolü, kitleyi ve beklenen yönü söyle. Ayrıntı [ab-test.md](ab-test.md).
