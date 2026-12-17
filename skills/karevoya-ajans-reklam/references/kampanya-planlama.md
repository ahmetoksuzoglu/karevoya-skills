# Kampanya planlama

Bu dosya platform seçimi, hesap yapısı, platform bazında çalışma kuralları, bütçe dağılımı ve tahmin içindir. Çıktı şablonu: [sablonlar.md](sablonlar.md) → "Kampanya planı".

## Önce sorulacaklar (tek mesajda)

1. **Hedef:** satış mı, form/teklif talebi mi, WhatsApp/DM mesajı mı, mağaza ziyareti mi, uygulama indirme mi, bilinirlik mi?
2. **Ürün/teklif:** ne satılıyor, fiyat aralığı, kâr marjı (biliniyorsa), kampanya/indirim var mı?
3. **Bütçe:** aylık TL, KDV dahil mi hariç mi, kaç hafta?
4. **Başarı ölçüsü:** satış başı en fazla kaç TL harcanabilir (hedef CPA) ya da 1 TL reklamdan kaç TL ciro bekleniyor (hedef ROAS)?
5. **Açılış sayfası:** link, mobilde hızlı mı, ödeme/form çalışıyor mu?
6. **Takip:** Meta pikseli / Conversions API, Google Ads dönüşüm etiketi, GA4 kurulu mu? Son bir haftada dönüşüm kaydı görünüyor mu?
7. **Geçmiş:** daha önce reklam verildi mi, ne işe yaradı, ne yaramadı?
8. **Elde ne var:** ürün fotoğrafı, video, müşteri yorumu, ürün kataloğu/feed?

Cevabı olmayanı `[EKSİK: ...]` diye plana yaz ve devam et; her şey tamamlanmadan plan bekletilmez.

## Hedef → metrik eşlemesi

| Hedef | Ana metrik | Yardımcı metrikler |
|---|---|---|
| Bilinirlik | Erişim, CPM (1.000 gösterim maliyeti), video izlenme oranı | Sıklık, hatırlanma anketi |
| Trafik / ilgi | Tıklama oranı (CTR), tıklama maliyeti (CPC) | Sayfada kalma, hemen çıkma |
| Satış (e-ticaret) | Satış başı maliyet (CPA), ROAS (reklam harcamasının getirisi) | Sepete ekleme, ödeme başlatma, ortalama sepet |
| Form / teklif | Form başı maliyet (CPL), **nitelikli** form oranı | Satışa dönen form oranı (müşteriden alınır) |
| Mesaj (WhatsApp/DM) | Mesaj başı maliyet | Mesajdan satışa dönüş (manuel takip) |

**Neden önemli:** Platform neyi hedefleyeceğini söylediğin şeyi bulur. "Trafik" hedefiyle satış beklemek, ucuz ama satın almayan tıklamalar getirir.

## Platform seçimi (Türkiye pratiği)

| Platform | En iyi olduğu iş | Ne zaman seç |
|---|---|---|
| **Google Arama** | Hazır talebi yakalamak | İnsanlar ürünü/hizmeti zaten arıyorsa ("kadıköy diş kliniği", "pamuk nevresim takımı") |
| **Google Performance Max (PMax)** | E-ticaret ürün kataloğu, tüm Google ağlarında otomatik dağıtım | Merchant Center ürün feed'i hazır, takip sağlam, Arama'daki ucuz kazançlar alınmış |
| **YouTube** | Bilinirlik, ürünü göstermek, yeniden pazarlama | Video var; hedef anlatmak veya hatırlatmak |
| **Meta (Instagram/Facebook)** | Talep yaratmak, görsel ürün, yerel işletme, mesaj kampanyası | Ürün görsel olarak çekici; kitle Instagram'da; DM/WhatsApp ile satış yapılıyor |
| **TikTok** | Genç kitle, doğal görünen video, hızlı deneme | Kitle ağırlıkla 18-34; düzenli dikey video üretilebiliyor |

Küçük bütçede (ör. aylık birkaç bin TL) **tek platformla başla**; bütçeyi dörde bölmek her platformu öğrenme verisinden mahrum bırakır.

## Hesap yapısı ve adlandırma

```
Hesap
└── Kampanya: [Amaç] - [Kitle/Ürün]
    └── Reklam seti / Reklam grubu: [Hedefleme farkı]
        ├── Reklam A: [Kreatif açısı 1]
        ├── Reklam B: [Kreatif açısı 2]
        └── Reklam C: [Kreatif açısı 3]
```

Adlandırma: `[PLATFORM]_[AMAÇ]_[KİTLE]_[TEKLİF]_[TARİH]`
Örnek: `META_Satis_Genis-TR_Yilbasi-Taksit_2026-12`, `GOOG_Arama_Marka_Surekli`, `TT_Satis_18-34_Okula-Donus_2027-08`

Neden: Üç ay sonra rapora bakan herkes hangi kampanyanın ne olduğunu adından anlar.

## Meta (Instagram/Facebook) çalışma kuralları

- **Kreatif artık hedeflemenin kendisi.** Meta'nın 2025 sonrası dağıtım sistemi geniş kitlede iyi çalışıyor. İlgi alanlarını üst üste yığıp kitleyi daraltmak yerine kitleyi geniş tut (ülke/şehir + yaş) ve kimin için olduğunu reklamın kendisinde söyle ("Yeni anne olanlar için...", "Kadıköy'de oturuyorsan..."). Bunu hesabında test et: aynı reklamı dar ve geniş kitleyle 7 gün yan yana çalıştırıp maliyetleri karşılaştır.
- **Hacim ve çeşitlilik.** Meta birbirine çok benzeyen reklamları tek reklam gibi değerlendirip dağıtımını sınırlayabiliyor. Aynı fotoğrafın beş renk varyasyonu yerine farklı **fikirler** (fayda, sosyal kanıt, karşılaştırma, kullanım anı, itiraz giderme) üret.
- **Reklam gibi görünmeyen reklam.** Kitlenin doğal olarak izlediği içeriğe benzeyen, telefonla çekilmiş, samimi görseller çoğu zaman cilalı reklam filminden iyi çalışır. Organikte iyi tutmuş bir paylaşım varsa reklamda denemek akıllıcadır.
- **Statik görseller ucuz test aracıdır.** Bir fikri önce statik görselle dene; tutarsa videoya yatırım yap.
- **Kampanya başına reklam sayısı:** Bir reklam setinde 3-6 farklı fikir makul başlangıçtır; çok fazlası bütçeyi dağıtır.
- **Karar vermeden önce bekle:** Bir reklamı yaklaşık 5 gün ve anlamlı bir harcama görmeden "tutmadı" diye kapatma. Cuma başlayan reklam, pazartesi başlayandan farklı bir kitleyle karşılaşır.
- **Ölçekleme:** Bütçeyi bir seferde büyük oranda artırmak öğrenmeyi bozabilir; uygulayıcıların yaygın önerisi adım adım (ör. %20 civarı) artırıp birkaç gün beklemektir. Bu bir uygulayıcı önerisidir, Meta'nın resmi kuralı değil.
- **Yeniden pazarlama:** Sepeti terk edenlere aynı reklamı tekrar göstermek yerine **itirazı gideren** (kargo, iade, taksit, beden) ya da **farklı bir ürün/teklif** gösteren reklam hazırla. Ayrıntı [hedef-kitle.md](hedef-kitle.md).
- **Mesaj kampanyaları:** Türkiye'de pek çok küçük işletme WhatsApp/DM'den satar. Mesaj hedefli kampanyada mesajdan satışa dönüşü manuel takip et (basit bir tablo), yoksa sadece "mesaj sayısı" optimize edilir.

## Google Ads çalışma kuralları

### Arama (Search)

**Niyet merdiveni:** Bütçe alttan yukarı açılır; her basamak bir öncekinin işe yaradığını kanıtlayınca.

1. **Marka** ("lavanta ev tekstili"): En ucuz tıklama, en yüksek dönüşüm. Rakip markanızı alır, o yüzden genelde açık tutulur. Ama marka araması zaten var olan talebi toplar; düşük maliyeti "reklam çok başarılı" diye sunma.
2. **Yüksek niyetli genel aramalar** ("pamuk saten nevresim takımı fiyat"): Bütçenin büyük kısmı burada.
3. **Rakip aramaları:** Daha pahalı, daha düşük dönüşüm; seçerek ve marka hukukuna dikkat ederek (rakip markayı reklam metninde kullanma; bkz. yasal liste).
4. **Sorun farkındalığı** ("uykuda terleme neden olur"): Daha uzun yol; ilk iki basamak çalıştıktan sonra.
5. **Görüntülü reklam/YouTube/geniş kitle:** En son, artan bütçeyle.

**Yapı:** Marka, genel ve rakip kampanyaları **ayrı bütçeli** olsun. Ortak bütçede ucuz marka kampanyası bütçeyi yer, öğrenmek istediğin kampanyalar aç kalır. Reklam grubu başına 5-15 aynı niyetli anahtar kelime ve 2-3 duyarlı arama reklamı (RSA).

**Yeni Arama kampanyasında kontrol:** Arama Ağı İş Ortakları ve Görüntülü Reklam Ağı başlangıçta kapalı; konum hedeflemesi "bu konumda bulunan kişiler" (varsayılan "ilgilenen kişiler" seçeneği yurt dışındaki kişilere de gösterebilir); dil Türkçe.

**Eşleme türleri:** Başlangıçta yüksek niyetli kelimeler için **sıralı (phrase)** ve **tam (exact)** eşleme. **Geniş eşleme**, kampanya ayda istikrarlı dönüşüm alıyorsa, akıllı teklif açıksa ve negatif kelime listesi sağlamsa denenir.

**Negatif kelimeler (Türkçe başlangıç listesi, sektöre göre uyarla):** bedava, ücretsiz (ücretsiz deneme satılmıyorsa), ikinci el, sahibinden, iş ilanı, eleman, maaş, staj, nasıl yapılır, kendin yap, pdf, indir, şikayet, ekşi, wiki, nedir, anlamı. Marka kampanyasındaki marka adını genel kampanyada negatif yap.

**Haftalık arama terimleri rutini:** (1) Harcama yapıp dönüşüm getirmeyen alakasız terimleri negatif yap; (2) dönüşüm getiren ama anahtar kelime olmayan terimleri ekle; (3) anlam kayması varsa eşlemeyi daralt. Arama terimi raporu bir örneklemdir; az tıklamayla "boşa harcama" hükmü verme. Rapor yoksa negatif kelime **uydurma**, raporu iste.

**Teklif stratejisi (kaba yol haritası):** Az dönüşümde "Dönüşümleri en üst düzeye çıkar" (hedefsiz); istikrarlı dönüşüm biriktikçe hedef CPA, gerçek ciro değerleri akıyorsa hedef ROAS. Hedefleri küçük adımlarla değiştir ve her değişiklikten sonra 1-2 hafta bekle; her değişiklik öğrenmeyi yeniden başlatır.

**Kalite Puanı:** Beklenen tıklama oranı + reklam alaka düzeyi + açılış sayfası deneyimi. Düşükse teklifi artırmadan önce zayıf bileşeni düzelt (reklamdaki söz sayfada da olmalı; sayfa hızlı ve mobil uyumlu olmalı; sayfa işi → `karevoya-web-seo`).

### Performance Max (PMax)

- İlk kampanya olarak açma; takip zayıfsa veya bütçe çok küçükse açma. Önce Arama'daki net kazanımlar alınsın.
- E-ticarette Merchant Center ürün feed'inin kalitesi (başlık, fotoğraf, fiyat, stok) sonucu en çok belirleyen şeydir.
- Marka aramalarını PMax'tan **hariç tut** (marka hariç tutma ayarı); yoksa marka trafiğini kendine yazar ve başarılı görünür.
- Kitle sinyali (müşteri listesi, site ziyaretçileri) ver; ama bunlar yön gösterir, kesin hedefleme değildir.
- Kendi videonu yükle; yüklemezsen Google varlıklarından otomatik video üretebilir. Metin varlık sınırları: [platform-limitleri.md](platform-limitleri.md).

### YouTube

- Video kampanyalarında ilk 5 saniye her şeydir; atlanabilir reklamda marka ve ana fayda bu sürede görünmeli.
- Kısa dikey videolar (Shorts) ve yatay videolar için ayrı kurgu iste (`karevoya-ajans-video`).
- YouTube'u genelde bilinirlik ve yeniden pazarlama için kullan; doğrudan satış beklentisini müşteriyle baştan konuş.

## TikTok çalışma kuralları

- Meta'ya benzer şekilde geniş hedefleme + doğal görünen kreatif.
- İlk 1-2 saniye izleyiciyi tutmalı; altyazı şart (çoğu kişi sessiz izler).
- Yalnızca dikey 9:16 video.
- **Spark Ads:** Markanın veya bir içerik üreticisinin organik paylaşımını reklam olarak yayınlamak. İçerik üreticisiyle çalışılıyorsa reklam/işbirliği etiketi zorunludur (ayrıntı `karevoya-sosyal-medya`).
- Trend sesleri kullanmadan önce ticari kullanım iznini kontrol et; TikTok'un ticari ses kütüphanesi dışındaki müzikler reklamda sorun çıkarabilir.

## Bütçe dağılımı

**Test dönemi (ilk 2-4 hafta) için başlangıç önerisi:** bütçenin çoğu (ör. %70) en olası kanala/kampanyaya, kalanı (ör. %30) yeni kitle/kreatif denemesine. Bu bir başlangıç noktasıdır, kural değil.

**Örnek dağılım şablonu (rakamlar örnek; müşteri bütçesiyle değiştir):**

| Kalem | Pay | Aylık TL (örnek 40.000 TL, KDV hariç) |
|---|---|---|
| Google Arama – marka | %10 | 4.000 |
| Google Arama – genel | %40 | 16.000 |
| Meta – satış (geniş kitle) | %35 | 14.000 |
| Meta – yeniden pazarlama | %15 | 6.000 |

Kampanya başına günlük bütçe, platformun öğrenebileceği kadar dönüşüm toplamaya yetmeli. Bütçe buna yetmiyorsa kampanya sayısını azalt.

**Ölçekleme mantığı:** ROAS düşüyor diye büyümekten korkma; asıl soru toplam kârın artıp artmadığıdır. Başabaş noktasını hesapla:

- **Başabaş CPA** = ürün başına brüt kâr (satış fiyatı − ürün maliyeti − kargo − ödeme komisyonu − iade payı).
- **Başabaş ROAS** = 1 ÷ brüt kâr marjı. (Marj %40 ise başabaş ROAS 2,5.)
- Hedef CPA'yı başabaşın altında belirle; ölçeklerken bu sınıra yaklaşana kadar büyümek mantıklıdır.

## Tahmin (forecast): nasıl yapılır

Tahmin bir söz değil, varsayımların sonucudur. Her tahmin şu üç parçayla yazılır:

1. **Formül:**
   - Tıklama = Bütçe ÷ CPC
   - Dönüşüm = Tıklama × Dönüşüm oranı
   - CPA = Bütçe ÷ Dönüşüm
   - Ciro = Dönüşüm × Ortalama sepet; ROAS = Ciro ÷ Bütçe
2. **Varsayımlar ve kaynağı:** "CPC 8 TL – müşterinin geçen yılki Google Ads hesabından" ya da "CPC 8 TL – **kaynaksız kaba varsayım**".
3. **Üç senaryo:** temkinli / orta / iyimser. Aralığı geniş tut.

Örnek tablo (varsayımlar örnektir, gerçek veri değildir):

| | Temkinli | Orta | İyimser |
|---|---|---|---|
| Bütçe (TL) | 20.000 | 20.000 | 20.000 |
| CPC varsayımı (TL) | 12 | 8 | 5 |
| Tıklama | 1.667 | 2.500 | 4.000 |
| Dönüşüm oranı varsayımı | %0,8 | %1,5 | %2,5 |
| Satış | 13 | 38 | 100 |
| CPA (TL) | 1.538 | 526 | 200 |

Altına mutlaka yaz: *"Bu tablo kaynaksız varsayımlarla yapılmış kaba bir tahmindir. İlk 2-4 haftanın gerçek verisiyle güncellenecektir. Sonuç garantisi değildir."*

Varsa ücretsiz platform araçlarını öner: Google Ads Anahtar Kelime Planlayıcı (tahmini CPC ve hacim), Meta Reklam Yöneticisi'ndeki tahmini kitle ve sonuç göstergesi. Bunlar da tahmindir.

## Takvim

Kampanya takvimi şunları içerir: hazırlık (kreatif, takip kontrolü, onay), yayın tarihi, öğrenme dönemi, ara değerlendirme, kreatif yenileme tarihleri, sezon zirveleri. Türkiye sezonları: [turkiye-takvimi-ve-teklifler.md](turkiye-takvimi-ve-teklifler.md).

Yoğun sezonlarda (Kasım indirimleri, yılbaşı, bayram öncesi) açık artırma pahalanır; kampanyayı zirveden 1-2 hafta önce başlatıp öğrenme dönemini zirveye taşımamak iyi bir alışkanlıktır.

## Yayın öncesi kontrol listesi

- [ ] Dönüşüm takibi gerçek bir test dönüşümüyle doğrulandı (bkz. [donusum-takibi.md](donusum-takibi.md))
- [ ] Açılış sayfası mobilde hızlı açılıyor, ödeme/form çalışıyor
- [ ] UTM parametreleri tüm linklerde
- [ ] Bütçe ve tarih doğru (günlük mü toplam mı, KDV durumu)
- [ ] Kitle ve konum doğru; mevcut müşteriler gerekiyorsa hariç
- [ ] Metinler karakter sınırında, yasal kontrol yapıldı
- [ ] Müşterinin onay veren kişisi onay verdi (yazılı)

## Sık hatalar

- Takip kurulmadan yayına çıkmak
- Bütçeyi çok kampanyaya bölmek
- Öğrenme dönemindeyken sık değişiklik yapmak, kampanyayı erken kapatmak
- Yanlış hedefi optimize etmek (satış isterken trafik hedefi)
- Mevcut müşterileri hariç tutmamak
- Reklam ile açılış sayfasının farklı şey söylemesi
- Kreatifi yenilememek (aynı reklam haftalarca dönünce sıklık artar, tıklama düşer)
