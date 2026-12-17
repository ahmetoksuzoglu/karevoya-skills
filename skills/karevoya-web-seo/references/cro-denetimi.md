# Dönüşüm Oranı (CRO) Denetimi

Dönüşüm: Ziyaretçinin sayfanın ana hedefini yapması (aramak, form göndermek, satın almak, WhatsApp'tan yazmak). CRO denetimi, "neden yapmıyorlar ve önce neyi değiştirmeliyiz" sorusuna cevap verir.

## İçindekiler
- Başlamadan önce
- Analiz çerçevesi (etki sırasıyla)
- Sayfa türüne göre
- Formlar
- Açılır pencereler (pop-up)
- Kayıt / üyelik akışları
- Etik ikna: psikoloji ilkeleri
- Test fikirleri ve ölçüm
- Rapor biçimi

## Başlamadan önce

Tespit et (yoksa sor, bilinmiyorsa varsayımı yaz):
1. **Sayfa türü:** Ana sayfa, açılış, ürün, hizmet, fiyat, blog.
2. **Ana dönüşüm hedefi:** Tek bir eylem.
3. **Trafik kaynağı:** Organik arama, reklam, Instagram, e-posta. Reklamdan geliyorsa reklamın vaadini de iste.
4. **Elde veri var mı:** GA4, Search Console, ısı haritası veya oturum kaydı (ör. Microsoft Clarity ücretsizdir), şu anki dönüşüm oranı. Yoksa bulgular "uzman değerlendirmesi" düzeyindedir; bunu raporda söyle.

Sayfayı görme yolu: Web aracı varsa herkese açık sayfayı oku (sadece okuma). Yoksa masaüstü ve mobil ekran görüntüsü iste; mobil görüntü özellikle önemli, Türkiye'de trafiğin büyük kısmı mobilden gelir (müşterinin kendi GA4 verisiyle doğrula).

## Analiz çerçevesi (etki sırasıyla)

### 1. Değer önermesi netliği (en yüksek etki)
- Ziyaretçi 5 saniyede bunun ne olduğunu ve neden umursaması gerektiğini anlıyor mu?
- Ana fayda net, somut ve rakipten farklı mı?
- Müşterinin dilinde mi, şirket jargonunda mı?
- Sık sorunlar: özellik odaklılık, fazla belirsiz ya da fazla "yaratıcı" başlık, her şeyi aynı anda söyleme çabası.

### 2. Başlık
- Değer önermesini taşıyor mu? Trafik kaynağının vaadiyle uyumlu mu?
- Somut mu (sayı, süre, bölge, kitle)?

### 3. CTA yerleşimi, metni, hiyerarşisi
- Tek bir net ana eylem var mı? Kaydırmadan görünüyor mu?
- Buton metni değer anlatıyor mu ("Teklif al" > "Gönder")?
- Ana / ikincil CTA ayrımı mantıklı mı? Karar anlarında tekrar ediyor mu?
- Türkiye'ye özgü: Telefon ve WhatsApp butonu mobilde tıklanabilir mi (`tel:` ve `wa.me` bağlantıları)? Birçok sektörde (klinik, emlak, tadilat, restoran) asıl dönüşüm budur.

### 4. Görsel hiyerarşi ve taranabilirlik
- Sadece göz gezdiren biri ana mesajı alıyor mu?
- En önemli öğeler görsel olarak en belirgin mi? Yeterli boşluk var mı?
- Görseller mesajı destekliyor mu, dikkat mi dağıtıyor? (Ayrıntı: tasarim-kalite-kontrol.md)

### 5. Güven unsurları ve sosyal kanıt
- Müşteri logoları, isimli ve fotoğraflı gerçek yorumlar, gerçek rakamlı vaka özetleri, Google yorum puanı ve sayısı.
- E-ticarette: iletişim bilgileri, iade koşulları, güvenli ödeme, kargo süresi görünür mü?
- Yerleşim: CTA'ların yakınında ve fayda iddialarından hemen sonra.
- Uydurma yorum önerme; yorum yoksa `[GEREKLİ: gerçek müşteri yorumu]`.

### 6. İtiraz karşılama
- Fiyat/değer kaygısı, "benim durumuma uyar mı?", uygulama zorluğu, "ya işe yaramazsa?"
- Çözüm: SSS, garanti, karşılaştırma, sürecin şeffaf anlatımı.

### 7. Sürtünme
- Gereksiz form alanları, belirsiz sonraki adım, karmaşık menü, zorunlu üyelik, mobilde kırık düzen, yavaş açılış (PageSpeed Insights ile ölç).

## Sayfa türüne göre

- **Ana sayfa:** Soğuk ziyaretçiye net konum; en yaygın dönüşüme hızlı yol; "hemen almak isteyen" ile "araştıran" için ayrı yollar.
- **Açılış sayfası:** Kaynakla mesaj uyumu; tek CTA; mümkünse menüsüz; argümanın tamamı tek sayfada.
- **Fiyat sayfası:** Net paket karşılaştırması, önerilen paket işareti, "hangisi bana uygun" kaygısına cevap.
- **Hizmet/ürün sayfası:** Özellik → fayda bağlantısı, kullanım örnekleri, denemeye/almaya net yol.
- **Blog yazısı:** Konuyla uyumlu bağlamsal CTA, doğal duraklama noktalarında metin içi CTA.

## Formlar

- **Her alan bir maliyettir.** Her alan için sor: "Bu bilgi olmadan ilk görüşmeyi yapabilir miyiz?" Yapabiliyorsak alanı kaldır veya isteğe bağlı yap.
- Sık görülen fazlalıklar: şirket büyüklüğü, adres, "bizi nereden duydunuz", ikinci telefon.
- Alan etiketleri alanın üstünde ve her zaman görünür olsun (sadece yer tutucu metin değil).
- Hata mesajı alanın yanında, ne yapılacağını söylesin ("Telefon numarası 10 haneli olmalı").
- Mobilde doğru klavye: telefon için `type="tel"`, e-posta için `type="email"`.
- Gönder butonu sonucu söylesin: "Teklifimi gönder". Altına ne olacağını yaz: "1 iş günü içinde sizi arayacağız."
- **Yasal:** Kişisel veri topluyorsan aydınlatma metni bağlantısı form yanında; pazarlama izni (SMS/e-posta) ayrı ve önceden işaretlenmemiş kutu; aydınlatma metni için "okudum, onaylıyorum" kutusu koyma. Ayrıntı: yasal-uyum-tr.md.
- Çok adımlı form: Uzun formlarda (ör. sigorta, kredi, tadilat teklifi) önce kolay sorular, ilerleme göstergesi; kişisel bilgiyi sona bırak.

## Açılır pencereler (pop-up)

- **Zamanlama:** Çok erken = rahatsızlık. Sayfaya girer girmez açılan pop-up genelde zarar verir. Seçenekler: belirli süre sonra, sayfanın bir kısmı kaydırıldıktan sonra, çıkış niyetinde (masaüstü), bir butona tıklayınca.
- **Değer açık olsun:** "Bültenimize abone olun" değil, "İlk siparişte geçerli kargo bedava kodu" (teklif gerçekse).
- **Saygı:** Kolay kapanan, görünür bir kapatma butonu; kapatan kişiye aynı oturumda tekrar gösterme; "Hayır, indirim istemiyorum" gibi utandırıcı ret metni kullanma.
- **Mobil:** Ekranın tamamını kaplayan pop-up hem kullanıcıyı hem Google'ı rahatsız eder; alt banner veya küçük kayan kutu tercih et.
- E-posta/SMS toplayan pop-up İYS ve KVKK kurallarına tabidir (yasal-uyum-tr.md).
- Çerez bandı bir pazarlama pop-up'ı değildir; tasarımı yasal-uyum-tr.md'deki kurallara göre yapılır.

## Kayıt / üyelik akışları

- Satın almadan önce zorunlu üyelik istemek terk oranını artırır; "misafir olarak devam et" seçeneği sun.
- Sadece o an gereken bilgiyi iste; gerisini sonra tamamlat.
- Şifre kurallarını baştan göster; şifreyi göster/gizle seçeneği ekle.
- Google/Apple ile giriş seçenekleri sürtünmeyi azaltabilir (kitleye göre).
- Kayıt sonrası boş ekran bırakma; bir sonraki adımı göster.

## Etik ikna: psikoloji ilkeleri

Bu ilkeleri gerçeğe dayanarak kullan; sahte aciliyet ve sahte kıtlık hem güveni bozar hem reklam mevzuatında risklidir.

| İlke | Doğru kullanım | Kaçın |
|---|---|---|
| Sosyal kanıt | Gerçek yorum sayısı ve puanı, gerçek müşteri logoları | "10.000+ mutlu müşteri" (kanıtsız) |
| Kıtlık / aciliyet | Gerçek stok, gerçek kampanya bitiş tarihi | Her gün sıfırlanan geri sayım |
| Çapa etkisi | Paketleri önce kapsamlıdan göstermek | Hiç uygulanmamış "eski fiyat" (indirim kuralları için yasal-uyum-tr.md) |
| Seçim çokluğu | 3 paket, net öneri | 7 paket, belirsiz farklar |
| Karşılıklılık | Gerçekten işe yarayan ücretsiz rehber, ölçü tablosu | İçi boş "e-kitap" |
| Kayıptan kaçınma | "Teklifsiz kalan bütçe" gibi gerçek bir maliyeti göstermek | Korku tellallığı |
| Varsayılan etkisi | Kullanıcı lehine varsayılanlar | Önceden işaretli pazarlama izni (yasaya da aykırı) |
| Hick yasası | Az ve net seçenek | Menüde 15 öğe |

## Test fikirleri ve ölçüm

- Kesin bilinmeyen önerileri "test fikri" olarak yaz: hipotez + neyi değiştir + neyi ölç.
- Örnek: "Başlıkta bölge adını kullanmak ('Kadıköy'de') yerel ziyaretçinin form doldurma oranını artırabilir. Ölçüm: form gönderimi / ziyaretçi, en az 2-4 hafta."
- Az trafikli sitelerde A/B testi istatistiksel olarak anlamlı sonuç vermeyebilir; bunu söyle ve önce bariz sorunları düzelt.
- Ölçüm için GA4'te dönüşüm olayları (form gönderimi, telefon/WhatsApp tıklaması) kurulu mu kontrol ettir; kurulum değişikliği onay gerektirir.

## Rapor biçimi

Şablon: cikti-sablonlari.md → "CRO denetim raporu". Kurallar:
- Bulgular **öncelik sırasıyla**: önce en büyük etki / en az emek.
- Her bulgu: **Sorun → Neden önemli → Öneri** (+ gerekiyorsa hazır metin).
- Gruplar: Hemen yapılabilecekler, Yüksek etkili değişiklikler, Test fikirleri, Metin alternatifleri (başlık ve CTA için 2-3 seçenek ve gerekçe).
- Kanıt düzeyini belirt: "GA4 verisine dayalı" / "ekran görüntüsüne dayalı uzman görüşü".
