# Anahtar Kelime Fikirleri ve İçerik Planı

Amaç: Müşterinin potansiyel müşterilerinin Google'da (ve yapay zekâ asistanlarında) gerçekten sorduğu sorulara cevap veren, satışa bağlanan bir içerik planı.

## İçindekiler
- Önce şu kural
- Fikir üretme kaynakları
- Türkçe varyantlar ve ekler
- Arama niyeti
- Konu kümeleri (topic cluster)
- Sayfa-kelime eşlemesi
- Blog içerik planı
- Yazım kuralları (blog)
- Çıktı

## Önce şu kural

**Arama hacmi, zorluk, tıklama başı maliyet uydurulmaz.** Bir anahtar kelime aracı (Search Console, Google Keyword Planner, ücretli bir SEO aracı) bağlı değilse veya kullanıcı veri vermediyse:
- Kelime *fikirleri* ver,
- hacim sütununu "Keyword Planner'da kontrol edin" diye boş bırak,
- önceliklendirmeyi niyete ve iş değerine göre yap ("satışa yakın", "bilgi arayan") ve bunun bir tahmin olduğunu söyle.

Neden: Ajans bu tabloyu müşteriye sunar. Uydurma bir "aylık 12.000 arama" rakamı ortaya çıktığında güven kaybolur.

Google Keyword Planner, Google Ads hesabıyla ücretsiz kullanılabilir; reklam harcaması olmayan hesaplarda hacimleri geniş aralıklarla gösterebilir. Search Console'daki gerçek sorgular, var olan bir site için en değerli kaynaktır.

## Fikir üretme kaynakları

1. **Search Console sorguları** (site varsa): Zaten gösterim alınan ama tıklama gelmeyen sorgular.
2. **Müşterinin müşterisinin dili:** Google yorumları, Instagram yorumları/DM'ler, WhatsApp'ta en sık sorulan sorular, satış ekibinin duyduğu itirazlar.
3. **Google'ın kendisi:** Otomatik tamamlama, "Diğer kullanıcılar şunları da sordu", sayfa altındaki ilgili aramalar (Google.com.tr'de, gizli pencerede).
4. **Rakipler:** Rakip sitelerin menüsü, kategori adları, blog başlıkları. (Kopyalamak için değil, boşluğu görmek için.)
5. **Sezonluk takvim:** Bayramlar, Anneler/Babalar Günü, okula dönüş, Efsane Cuma/Kasım indirimleri, yaz sezonu, sektöre özel dönemler. Google Trends (ücretsiz) ile mevsimselliği gör.
6. **Yapay zekâ sohbetleri:** İnsanların ChatGPT gibi araçlara uzun, konuşma diliyle sorduğu sorular ("Kadıköy'de çocuklar için iyi bir diş hekimi önerir misin?"). Bkz. yapay-zeka-aramasi.md.

## Türkçe varyantlar ve ekler

Türkçe eklemeli bir dil olduğu için aynı niyet çok farklı yazımlarla aranır. Fikir listesine bu varyantları ekle, ama her varyant için ayrı sayfa açma; bir sayfa bir niyeti karşılar.

| Varyant türü | Örnek |
|---|---|
| Hâl ekleri | "İstanbul diş kliniği", "İstanbul'da diş kliniği", "İstanbul'daki diş klinikleri" |
| Çoğul / tekil | "kadın bot", "kadın botları", "kadın bot modelleri" |
| Karaktersiz yazım | "kadin bot", "dis klinigi" (metne yazılmaz, sadece kontrol edilir) |
| Soru biçimi | "implant ne kadar sürer", "implant acıtır mı", "implant fiyatları neden farklı" |
| Ticari niyet | "fiyat", "fiyatları", "ücreti", "en uygun", "kampanya", "taksit", "yakınımda" |
| Bölge | il, ilçe, semt: "Ankara Çankaya", "Kadıköy Moda" |
| Eş anlamlı / halk dili | "diş hekimi" / "dişçi", "tesisatçı" / "su tesisatı ustası" |

Not: "yakınımda" aramalarında sonuç büyük ölçüde konuma ve Google İşletme Profili'ne bağlıdır (yerel-seo.md); bu kelimeyi sayfa metnine doldurmak işe yaramaz.

## Arama niyeti

Her kelime fikrine niyet etiketi koy; sayfa türünü niyet belirler.

| Niyet | Kullanıcı ne istiyor | Uygun sayfa |
|---|---|---|
| Bilgi | Öğrenmek ("parke nasıl cilalanır") | Blog / rehber |
| Karşılaştırma | Seçenekleri tartmak ("laminat mı parke mi") | Karşılaştırma yazısı, rehber |
| Ticari | Satıcı seçmek ("parke ustası Ankara", "parke fiyatları") | Hizmet / kategori / fiyat sayfası |
| İşlem | Hemen almak/aramak ("parke siparişi", marka adı) | Ürün sayfası, iletişim, açılış sayfası |
| Marka | Markayı arıyor | Ana sayfa, marka adı + "yorum", "iletişim" |

Kontrol: Kelimeyi Google.com.tr'de ara. İlk sonuçlar ürün sayfasıysa blog yazısıyla sıralanmak zordur, tersi de geçerli. Sonuç sayfası hangi biçimi ödüllendiriyorsa onu hedefle.

## Konu kümeleri (topic cluster)

Yapı: Bir **ana sayfa** (geniş konu, genelde ticari: hizmet/kategori) + onu destekleyen **küme yazıları** (alt sorular, bilgi niyeti). Küme yazıları ana sayfaya, ana sayfa küme yazılarına bağlantı verir.

Neden: Google ve yapay zekâ aramaları bir soruyu cevaplarken arka planda ilgili alt soruları da arar. Konuyu bütün olarak kapsayan site, tek tek kelime avlayan siteden daha çok bulunur.

Örnek (diş kliniği, Kadıköy):
- **Ana sayfa:** Diş İmplantı (hizmet sayfası) — `/dis-implanti`
  - İmplant ne kadar sürer? Aşama aşama tedavi süreci
  - İmplant fiyatlarını neler belirler?
  - İmplant sonrası beslenme: ilk 7 gün
  - İmplant mı köprü mü? Karar rehberi
  - İmplant acıtır mı? Hastaların en sık sorduğu 10 soru

Her kümede satış sayfasına giden net bir yol (iç bağlantı + CTA) olsun; trafik getirip satışa bağlanmayan içerik planı ajansı müşteri gözünde zayıflatır.

## Sayfa-kelime eşlemesi

- Her sayfanın bir ana konusu ve birkaç yakın varyantı olur.
- İki sayfa aynı ana konuyu hedeflemesin (yamyamlık).
- Var olan sitede eşlemeyi tablo hâlinde çıkar: URL | ana konu | yakın varyantlar | niyet | durum (var / yeni / birleştirilecek).
- Aynı konuyu anlatan zayıf yazılar varsa birleştirip eskisini yenisine 301 ile yönlendirmeyi öner (canlı site değişikliği, onay gerekir).

## Blog içerik planı

1. **Önce satışa yakın sayfalar:** Hizmet ve kategori sayfaları zayıfsa blog yazmak sonraya kalsın.
2. **Sonra satışa yakın sorular:** Fiyat, karşılaştırma, "nasıl seçilir", itiraz cevapları.
3. **Sonra bilgi içerikleri:** Bakım, kullanım, ipuçları; her biri bir ürün/hizmete bağlansın.
4. **Sezonluk içerikler:** 4-8 hafta önceden yayınla (Google'ın bulması zaman alır).
5. **Güncelleme:** Eski yazıları yenilemek, yeni yazı yazmaktan çoğu zaman daha verimlidir; "son güncelleme" tarihini dürüstçe göster.

Sıklık: Küçük bir işletme için ayda 2-4 kaliteli yazı, haftada 5 ince yazıdan iyidir. Ajansın kapasitesine göre gerçekçi plan yap.

## Yazım kuralları (blog)

- İlk paragrafta soruya doğrudan cevap ver; sonra ayrıntı.
- Başlıklar (H2/H3) insanların soruyu sorduğu biçimde olsun.
- Gerçek deneyim: kendi fotoğrafların, kendi vakaların, uzman görüşü (adı ve unvanıyla).
- Rakam verirken kaynak ve tarih ver; kaynak yoksa rakam verme.
- Sağlık, hukuk, finans konularında uzman onayı ve sektör kurallarına dikkat (marka profili → Yasal/sektörel kısıtlar).
- Her yazının sonunda konuya uygun bir CTA ve ilgili hizmet sayfasına bağlantı.
- Yapay zekâ kalıplarından kaçın (sayfa-metni.md).
- Seri hâlinde ince, birbirinin kopyası içerik üretme; Google bunu "ölçekli içerik kötüye kullanımı" olarak değerlendirebilir.

## Çıktı

Şablon: cikti-sablonlari.md → "Anahtar kelime / içerik planı". Tablo sütunları: Küme | Sayfa/yazı başlığı | Ana konu + varyantlar | Niyet | Sayfa türü | Hacim (araç: ... / "kontrol edilecek") | Öncelik | Bağlanacağı satış sayfası | Yayın ayı.
