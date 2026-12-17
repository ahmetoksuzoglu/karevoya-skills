# Schema (Yapılandırılmış Veri) Örnekleri

Schema, sayfadaki bilgiyi arama motorlarının ve yapay zekâ sistemlerinin makine diliyle anlamasını sağlayan bir işarettir. Biçim: JSON-LD (Google'ın önerdiği biçim), `<head>` içine veya `<body>` sonuna `<script type="application/ld+json">` olarak eklenir.

## İçindekiler
- Temel ilkeler
- Google'ın şu an desteklediği görünümler
- Türkiye'ye özgü alan değerleri
- Organization + WebSite (ana sayfa)
- LocalBusiness (şube/işletme sayfası)
- Product (ürün sayfası)
- FAQPage (SSS)
- BreadcrumbList (içerik haritası)
- Article / BlogPosting
- Birden çok türü birleştirme (@graph)
- Uygulama yolları
- Test kontrol listesi

## Temel ilkeler

1. **Sadece sayfada görünen bilgiyi işaretle.** Sayfada olmayan fiyat, yorum puanı, adres schema'ya yazılmaz. Neden: Google bunu yanıltıcı işaretleme sayar; zengin sonuç kaybı veya manuel işlem riski doğar.
2. **Gerçek değerler.** Örneklerdeki köşeli parantezli alanları müşteriden gelen gerçek bilgiyle doldur; bilgi yoksa alanı sil, uydurma.
3. **Kendi yorumlarını yıldıza çevirme.** İşletmenin kendi sitesinde gösterdiği referanslarla LocalBusiness/Organization için yıldız (review snippet) alınamaz; Google profil puanını schema'ya kopyalamak da çözüm değildir.
4. **Doğrula.** Yayından önce Zengin Sonuç Testi ve Schema Markup Validator; yayından sonra Search Console.
5. **Schema eklemek canlı site değişikliğidir;** kodu hazırla, yerleştirmeyi kullanıcı onayıyla ve geliştiriciyle yap.

**Tespit uyarısı:** Birçok WordPress eklentisi (Yoast, Rank Math vb.) schema'yı JavaScript ile ekler; basit sayfa çekme araçları bunu göremez. "Sitede schema yok" demeden önce Zengin Sonuç Testi veya tarayıcı geliştirici araçlarıyla bak.

## Google'ın şu an desteklediği görünümler

Schema.org'da geçerli olmak, Google'da zengin sonuç almak anlamına gelmez. Güncel liste: developers.google.com/search/docs/appearance/structured-data/search-gallery.

- **FAQPage:** Google, 7 Mayıs 2026'dan itibaren SSS zengin sonuçlarını göstermiyor (Search Engine Land, Search Engine Journal ve Google'ın FAQ belgesine eklenen nota atıfla bildirildi). İşaretleme sayfadaki görünür SSS'yi tarif etmek için hâlâ kullanılabilir ve Google, sayfayı anlamak için kullanmaya devam edeceğini belirtti; ama "SSS ekleyelim, aramada açılır sorular çıksın" vaadi verilmez.
- **HowTo:** Google HowTo zengin sonuçlarını 2023'te kaldırdı.
- **WebSite / SearchAction:** Site içi arama kutusu (sitelinks search box) Kasım 2024'te kaldırıldı; `WebSite` site adı için hâlâ yararlıdır.

## Türkiye'ye özgü alan değerleri

| Alan | Değer |
|---|---|
| `addressCountry` | `"TR"` |
| `addressRegion` | İl: `"İstanbul"` |
| `addressLocality` | İlçe: `"Kadıköy"` |
| `streetAddress` | `"Caferağa Mah. Moda Cad. No: 12"` |
| `postalCode` | `"34710"` |
| `telephone` | `"+90-216-123-45-67"` (uluslararası biçim) |
| `priceCurrency` | `"TRY"` |
| `price` | Nokta ondalık ayırıcıyla, binlik ayırıcı olmadan: `"1250.00"` (sayfada "1.250,00 TL" görünse bile) |
| `openingHours` / `dayOfWeek` | İngilizce gün adları (`"Monday"`) veya `"Mo-Fr 09:00-18:00"` |
| `inLanguage` | `"tr-TR"` veya `"tr"` |
| Tarihler | ISO 8601: `"2026-11-22"` veya `"2026-11-22T10:00:00+03:00"` (Türkiye saati UTC+3) |

Türkçe karakterler JSON-LD içinde olduğu gibi yazılabilir (sayfa UTF-8 ise). URL'ler tam ve mutlak olsun (`https://...`).

## Organization + WebSite (ana sayfa)

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://www.ornekmarka.com.tr/#organization",
      "name": "[Marka Adı]",
      "legalName": "[Ticaret unvanı, ör. Örnek Marka Tekstil A.Ş.]",
      "url": "https://www.ornekmarka.com.tr/",
      "logo": "https://www.ornekmarka.com.tr/logo.png",
      "sameAs": [
        "https://www.instagram.com/[hesap]",
        "https://www.linkedin.com/company/[hesap]",
        "https://www.youtube.com/@[hesap]"
      ],
      "contactPoint": {
        "@type": "ContactPoint",
        "telephone": "+90-212-123-45-67",
        "contactType": "customer service",
        "availableLanguage": ["Turkish"]
      }
    },
    {
      "@type": "WebSite",
      "@id": "https://www.ornekmarka.com.tr/#website",
      "name": "[Marka Adı]",
      "url": "https://www.ornekmarka.com.tr/",
      "inLanguage": "tr-TR",
      "publisher": { "@id": "https://www.ornekmarka.com.tr/#organization" }
    }
  ]
}
```

## LocalBusiness (şube/işletme sayfası)

En spesifik doğru alt türü kullan (ör. `Dentist`, `Restaurant`, `HairSalon`, `Store`, `AutoRepair`); listeyi schema.org'da kontrol et. Google'ın yerel işletme özelliği adres ister; adres yayınlanamıyorsa (evden hizmet) bunu açıkla, gizli adresi schema ile yayınlama.

```json
{
  "@context": "https://schema.org",
  "@type": "Dentist",
  "@id": "https://www.ornekdis.com.tr/subeler/kadikoy#location",
  "name": "[İşletme Adı] Kadıköy",
  "image": "https://www.ornekdis.com.tr/img/kadikoy-sube.jpg",
  "url": "https://www.ornekdis.com.tr/subeler/kadikoy",
  "telephone": "+90-216-123-45-67",
  "priceRange": "₺₺",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Caferağa Mah. Moda Cad. No: 12",
    "addressLocality": "Kadıköy",
    "addressRegion": "İstanbul",
    "postalCode": "34710",
    "addressCountry": "TR"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 40.9870,
    "longitude": 29.0260
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "09:00",
      "closes": "19:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Saturday",
      "opens": "10:00",
      "closes": "16:00"
    }
  ],
  "parentOrganization": { "@id": "https://www.ornekdis.com.tr/#organization" }
}
```

Koordinatlar örnektir; gerçek konumu Google Haritalar'dan al. `priceRange` isteğe bağlıdır; kullanılacaksa sayfadaki bilgiyle tutarlı olsun.

## Product (ürün sayfası)

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Deri Kadın Bot - Siyah",
  "image": [
    "https://www.ornekmarka.com.tr/img/deri-bot-siyah-1.webp",
    "https://www.ornekmarka.com.tr/img/deri-bot-siyah-2.webp"
  ],
  "description": "Hakiki deri, kauçuk taban, 5 cm topuklu kadın bot.",
  "sku": "DB-2026-SYH",
  "gtin13": "[varsa barkod]",
  "brand": { "@type": "Brand", "name": "[Marka Adı]" },
  "offers": {
    "@type": "Offer",
    "url": "https://www.ornekmarka.com.tr/kadin-bot/deri-bot-siyah",
    "priceCurrency": "TRY",
    "price": "2499.90",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition",
    "hasMerchantReturnPolicy": {
      "@type": "MerchantReturnPolicy",
      "applicableCountry": "TR",
      "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
      "merchantReturnDays": 14,
      "returnFees": "https://schema.org/FreeReturn"
    }
  }
}
```

Notlar:
- Fiyat sayfadaki KDV dahil satış fiyatıyla aynı olmalı; indirim varsa sayfadaki indirimli fiyat. Fiyat değişince schema da değişmeli (e-ticaret altyapısının otomatik üretmesi en güvenlisi).
- İade süresi ve kargo ücreti bilgisi sitedeki gerçek iade politikasıyla ve mevzuatla tutarlı olmalı (cayma hakkı ve iade kargo kuralları için yasal-uyum-tr.md). Emin değilsen `hasMerchantReturnPolicy` bloğunu çıkar.
- `aggregateRating` / `review` yalnızca sayfada gerçek müşteri yorumları görünüyorsa eklenir; puan ve sayı sayfadakiyle aynı olur.

## FAQPage (SSS)

Sadece sayfada görünen soru-cevaplar için. Google'da zengin sonuç üretmez (yukarıya bak); sayfayı anlamaya yardımcıdır.

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "İmplant tedavisi ne kadar sürer?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Sayfadaki cevabın aynısı]"
      }
    },
    {
      "@type": "Question",
      "name": "Taksitli ödeme yapabiliyor muyum?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Sayfadaki cevabın aynısı]"
      }
    }
  ]
}
```

## BreadcrumbList (içerik haritası)

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": "https://www.ornekmarka.com.tr/" },
    { "@type": "ListItem", "position": 2, "name": "Kadın Bot", "item": "https://www.ornekmarka.com.tr/kadin-bot" },
    { "@type": "ListItem", "position": 3, "name": "Deri Kadın Bot - Siyah" }
  ]
}
```

## Article / BlogPosting

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Parke Bakımı: Evde 5 Adımda Çizik Giderme",
  "image": "https://www.ornekmarka.com.tr/blog/img/parke-bakimi.webp",
  "datePublished": "2026-11-22T09:00:00+03:00",
  "dateModified": "2026-11-22T09:00:00+03:00",
  "inLanguage": "tr-TR",
  "author": {
    "@type": "Person",
    "name": "[Yazar Adı]",
    "jobTitle": "[Unvan]",
    "url": "https://www.ornekmarka.com.tr/ekibimiz/[yazar]"
  },
  "publisher": { "@id": "https://www.ornekmarka.com.tr/#organization" }
}
```

## Birden çok türü birleştirme (@graph)

Aynı sayfada birden çok tür `@graph` dizisi içinde verilebilir ve `@id` ile birbirine bağlanabilir (yukarıdaki Organization + WebSite örneğindeki gibi). Ürün sayfası için tipik: Product + BreadcrumbList; şube sayfası için: LocalBusiness + BreadcrumbList.

## Uygulama yolları

- **WordPress:** SEO eklentisi (Yoast, Rank Math vb.) temel türleri otomatik üretir; eklentinin ürettiğini kontrol et, aynı türü elle bir kez daha ekleyip çift kayıt oluşturma.
- **Hazır e-ticaret altyapıları (ör. ikas, Ticimax, IdeaSoft, Shopify):** Çoğu ürün schema'sını otomatik üretir; panelden ve Zengin Sonuç Testi'nden doğrula. Altyapıya özgü ayarı bilmiyorsan uydurma, altyapının yardım belgesine yönlendir.
- **Özel kod / statik site:** JSON-LD'yi şablona ekle; ürün sayfalarında veriler veritabanından otomatik dolsun.

## Test kontrol listesi

- [ ] İstenen Google görünümü şu an destekleniyor mu (veya başka bir amaç var mı)?
- [ ] Schema Markup Validator'da hata yok
- [ ] Desteklenen türler Zengin Sonuç Testi'nden geçiyor
- [ ] Zorunlu alan hataları giderildi, öneri uyarıları gözden geçirildi
- [ ] Tüm değerler sayfada görünen bilgiyle aynı (fiyat, adres, saat, yorum)
- [ ] Fiyat `TRY`, ülke `TR`, telefon `+90` biçiminde
- [ ] Aynı tür eklenti ve elle eklenmiş kod tarafından iki kez üretilmiyor
- [ ] Yayından sonra Search Console geliştirmeler raporu izlenecek
