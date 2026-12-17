# Site Mimarisi (Sayfa Yapısı, Menü, URL, Taşıma)

Amaç: Ziyaretçinin aradığını kolayca bulduğu, Google'ın siteyi kolayca taradığı bir yapı. Mimari platformdan önce gelir: önce hangi sayfaların olacağına karar ver, sonra bunu taşıyabilecek platformu seç.

## İçindekiler
- Başlamadan önce
- Site türüne göre başlangıç yapıları
- Hiyerarşi: 3 tık kuralı
- Menü (navigasyon)
- URL yapısı
- İç bağlantılar
- Platform seçimi
- Site taşıma (yenileme) sırasında trafik kaybetmemek
- Çıktı

## Başlamadan önce

Sor (tek mesajda):
1. Yeni site mi, var olan sitenin yeniden yapılandırılması mı?
2. Site türü: kurumsal/hizmet, e-ticaret, blog/içerik, yerel işletme, karma.
3. Sitenin ilk 3 hedefi (talep toplamak, satış, bilgilendirme, işe alım).
4. Kaç sayfa var/planlanıyor? En önemli 5 sayfa hangisi?
5. Korunması gereken eski URL'ler var mı (yönlendirme için)?
6. Ana kitleler kim, sitede ne yapmaya çalışıyorlar?

## Site türüne göre başlangıç yapıları

**Kurumsal / hizmet işletmesi (1-2 seviye):**
```
Ana Sayfa (/)
├── Hizmetler (/hizmetler)
│   ├── Ofis Temizliği (/hizmetler/ofis-temizligi)
│   ├── İnşaat Sonrası Temizlik (/hizmetler/insaat-sonrasi-temizlik)
│   └── Koltuk Yıkama (/hizmetler/koltuk-yikama)
├── Fiyatlar (/fiyatlar)
├── Referanslar (/referanslar)
├── Hakkımızda (/hakkimizda)
├── Blog (/blog)
├── İletişim (/iletisim)
└── [Altbilgi] KVKK Aydınlatma Metni (/kvkk-aydinlatma-metni), Çerez Politikası (/cerez-politikasi)
```

**E-ticaret (3-4 seviye):**
```
Ana Sayfa (/)
├── Kadın (/kadin)
│   ├── Kadın Bot (/kadin/bot)
│   │   └── Deri Kadın Bot Siyah (/urun/deri-kadin-bot-siyah)
│   └── Kadın Sneaker (/kadin/sneaker)
├── Erkek (/erkek)
├── Kampanyalar (/kampanyalar)
├── Blog / Rehber (/rehber)
├── Hakkımızda (/hakkimizda)
├── İletişim (/iletisim)
└── [Altbilgi] Mesafeli Satış Sözleşmesi, Ön Bilgilendirme Formu, İade ve Cayma Hakkı,
    KVKK Aydınlatma Metni, Çerez Politikası, Kargo ve Teslimat, Sıkça Sorulan Sorular
```
Ürün URL'sini kategoriye bağlamamak (`/urun/...`) ürün birden çok kategoride olduğunda yinelenen URL sorununu önler; kategori yolunu içeren yapı da kullanılabilir, yeter ki her ürünün tek bir asıl (canonical) URL'si olsun.

**Çok şubeli yerel işletme:**
```
Ana Sayfa (/)
├── Tedaviler (/tedaviler) → her tedavi ayrı sayfa
├── Şubelerimiz (/subeler)
│   ├── Kadıköy (/subeler/kadikoy)
│   └── Beşiktaş (/subeler/besiktas)
├── Hekimlerimiz (/hekimlerimiz)
├── Blog (/blog)
└── İletişim / Randevu (/randevu)
```

## Hiyerarşi: 3 tık kuralı

- Önemli her sayfaya ana sayfadan en fazla 3 tıkla ulaşılsın. Mutlak bir kural değil, ama kritik sayfalar 4+ seviye derindeyse bir sorun var demektir.
- Olabildiğince düz tut; menüdeki bir açılır liste 15-20 öğeyi geçiyorsa bir seviye ekle.

| Yaklaşım | Uygun | Bedeli |
|---|---|---|
| Düz (2 seviye) | Küçük siteler, portfolyo | Büyüdükçe dağılır |
| Orta (3 seviye) | Çoğu kurumsal ve içerik sitesi | İyi denge |
| Derin (4+ seviye) | E-ticaret, büyük katalog | Sayfaları gömme riski |

## Menü (navigasyon)

**Üst menü:**
- 4-7 öğe (fazlası karar felci yaratır).
- En önemli/en çok ziyaret edilen önce.
- Ana CTA butonu en sağda ("Teklif Al", "Randevu Al", "Hemen Ara").
- Logo sol üstte, ana sayfaya bağlı.
- Mobilde: telefon/WhatsApp butonu menü açılmadan görünür olsun (yerel işletmelerde ana dönüşüm).

**Altbilgi (footer):** Sütunlar hâlinde: Hizmetler/Kategoriler | Kurumsal (Hakkımızda, Kariyer, İletişim) | Yardım (SSS, Kargo, İade) | Yasal (KVKK Aydınlatma Metni, Çerez Politikası, Mesafeli Satış Sözleşmesi, Gizlilik). E-ticarette ticaret unvanı, MERSİS no, adres, KEP, e-posta, telefon gibi zorunlu iletişim bilgileri (yasal-uyum-tr.md).

**İçerik haritası (breadcrumb):** URL hiyerarşisini yansıtır: `Ana Sayfa > Kadın > Bot > Deri Kadın Bot Siyah`. Son öğe hariç hepsi tıklanabilir. BreadcrumbList schema ile işaretle.

## URL yapısı

1. **İnsan okuyabilsin:** `/hizmetler/koltuk-yikama`, `/s/a123` değil.
2. **ASCII, küçük harf, tire:** `/kadin-bot`. Türkçe karakter kullanma (neden: seo-denetimi.md → "URL'lerde Türkçe karakter"). Alt çizgi değil tire.
3. **Hiyerarşiyi yansıtsın** ama aşırı iç içe olmasın.
4. **Sondaki eğik çizgi (/) için tek kural** seç ve uygula.
5. **Kısa ama açıklayıcı:** `/blog/parke-cizik-giderme`, `/blog/evde-parke-cizikleri-nasil-giderilir-adim-adim-rehber` değil.
6. **Tarih koyma:** `/blog/2026/11/22/yazi` gereksiz uzar ve içerik eski görünür.
7. **ID ve parametre yerine kelime:** `/urun/12345` veya `/blog?id=12` değil.
8. **Tutarlı kalıp:** Bir yerde `/hizmetler/...` öbür yerde `/servis/...` kullanma.
9. **Yasal sayfalar kısa ve tahmin edilebilir:** `/kvkk-aydinlatma-metni`, `/cerez-politikasi`, `/mesafeli-satis-sozlesmesi`, `/iade-ve-cayma`.
10. **Yıl/kampanya için URL değiştirme:** Başlığı güncelle, URL'yi ve aldığı bağlantıları koru.

Örnek dönüşüm: "Şişli'de Çocuk Diş Hekimi" → `/sisli-cocuk-dis-hekimi`.

## İç bağlantılar

- **Yetim sayfa yok:** Her sayfa en az bir yerden bağlantı alsın.
- **Açıklayıcı bağlantı metni:** "buraya tıklayın" değil, "koltuk yıkama fiyatları".
- **Önemli sayfalara daha çok bağlantı:** hizmet/kategori sayfaları, fiyat, iletişim.
- **Merkez-uç (hub-spoke):** Rehber/ana konu sayfası tüm alt yazılara, alt yazılar ana sayfaya ve birbirine bağlansın (anahtar-kelime-ve-icerik.md → konu kümeleri).
- **Bölümler arası:** Blog yazısından ilgili hizmete, hizmet sayfasından ilgili referansa/vakaya.
- Kontrol listesi: kırık iç bağlantı yok, içerik haritası her sayfada, blog yazılarında "ilgili yazılar".

## Platform seçimi

Platform adı vermeden önce sor:
1. Yayından sonra siteyi kim güncelleyecek (ajans tasarımcısı, müşterinin kod bilmeyen çalışanı, yazılımcı)?
2. Site ne yapmalı (tanıtım, blog, mağaza, randevu, üyelik)?
3. Kaç sayfa, hangi veriden?
4. Neye bağlanmalı (ödeme altyapısı, kargo, e-fatura, CRM, İYS entegrasyonu, randevu sistemi)?
5. Ne kadar bağımlılık kabul edilebilir (site başka yere taşınabilir mi)?
6. Bir yıl sonraki gerçek boyutta maliyet ne?

Tarafsız genel çerçeve (güncel plan ve özellikleri kontrol et, buradaki bilgi kesin değildir):
- **WordPress:** En geniş eklenti ekosistemi, içerik ağırlıklı siteler, tam sahiplik. Eklenti yığını, güvenlik güncellemeleri ve hosting kalitesi dikkat ister.
- **Görsel site kurucular (ör. Webflow, Framer, Wix, Squarespace):** Tasarımcı ve pazarlamacının kendisi güncelleyebilir; kod ve taşınabilirlik kontrolü daha azdır.
- **Türkiye'de yaygın hazır e-ticaret altyapıları (ör. ikas, Ticimax, IdeaSoft, T-Soft) ve uluslararası altyapılar (ör. Shopify, WooCommerce):** Türk ödeme kuruluşları, kargo, e-fatura ve pazar yeri entegrasyonları altyapıya göre değişir; müşterinin ihtiyaç listesiyle karşılaştır.
- **Özel kod (ör. Next.js, Astro):** Tam kontrol; her değişiklik geliştirici ister.

Hiçbir platformu "en iyisi" diye sunma; 2-3 seçeneklik kısa liste ver, seçimi neyin değiştireceğini söyle, mevcut platformu da seçenekte tut. Sorun içerik veya yapıysa platform değiştirmek genelde kazandırdığından fazlasına mal olur.

## Site taşıma (yenileme) sırasında trafik kaybetmemek

Site yenileme veya platform değişikliği bir SEO olayıdır. Taşıma sonrası trafik kayıplarının çoğu platformdan değil, yönlendirmesiz değişen URL'lerden, kaybolan başlık/açıklamalardan ve kırık iç bağlantılardan gelir.

**Önce:**
1. Mevcut sitenin tüm URL'lerini, başlıklarını, açıklamalarını, H1'lerini, durum kodlarını kaydet (site tarayıcı veya altyapının dışa aktarımı).
2. Search Console ve GA4'ten en çok tıklama, gösterim, dönüşüm ve bağlantı alan sayfaları çıkar; bunlar en çok özeni hak eder.
3. URL'leri mümkünse aynen koru. En güvenli taşıma sadece platformu değiştirir.
4. URL değişecekse **yönlendirme haritası** hazırla: her eski URL → en yakın yeni karşılığı, 301. Her şeyi ana sayfaya yönlendirme.
5. İçe aktarmanın neyi taşımadığını kontrol et (başlıklar, açıklamalar, yönlendirmeler, schema, görsel alt metinleri).

**Yayın anında** (bu adımlar canlı site değişikliğidir; her biri onay gerektirir):
- Yönlendirmeler geçişle aynı anda devreye girsin.
- Yeni site haritasını Search Console'a gönder.
- En önemli sayfaları tek tek kontrol et: içerik, başlık, açıklama, canonical, schema, 200 kodu.
- GA4, dönüşüm takibi, formlar, çerez bandı, ödeme adımları çalışıyor mu?
- Test ortamından kalan `noindex` veya `Disallow: /` var mı?

**Sonra:**
- İlk iki hafta her gün, sonra haftalık Search Console'da 404 ve kapsam düşüşlerine bak; eksik yönlendirmeleri ekle.
- Trafiği sayfa bazında önceki dönemle karşılaştır. Birkaç haftalık düşüş normal olabilir; belirli sayfalarda kalıcı düşüş genelde eksik yönlendirme veya kaybolan içerik demektir.
- İç bağlantıları yeni URL'lere güncelle; yönlendirmeye yaslanma.

## Çıktı

Site mimarisi planı şunları içerir:
1. **Sayfa ağacı** (yukarıdaki gibi, her düğümde URL ile).
2. İstenirse **görsel harita** (Mermaid `graph TD`; sohbet ortamında düz ağaç yeterli).
3. **URL tablosu:** Sayfa | URL | Üst sayfa | Menüdeki yeri | Öncelik.
4. **Menü planı:** Üst menü öğeleri (sıralı, CTA ile), altbilgi sütunları, içerik haritası notu.
5. **İç bağlantı planı:** Merkez sayfalar ve uçları, bölümler arası bağlantılar.
6. Taşıma varsa **yönlendirme haritası:** Eski URL | Yeni URL | Not.
