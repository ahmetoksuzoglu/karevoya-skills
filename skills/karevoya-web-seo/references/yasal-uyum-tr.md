# Web Siteleri İçin Türk Mevzuatı Kontrol Listesi

> **Son kontrol tarihi: Kasım 2026. Yayından önce güncelliğini doğrula.**
> Bu liste hukuki görüş değildir. Ajansın müşteriyle konuşurken ve site hazırlarken atlamaması gereken başlıkları toplar. Hazırlanan her yasal metin **taslaktır**; yayından önce müşterinin avukatı veya KVKK danışmanı kontrol etmelidir. Mevzuat sık değişir; her maddenin kaynağını açıp güncel hâline bak.

## Durum işaretleri

- **[Doğrulandı]** Resmî kaynakta (kvkk.gov.tr, ticaret.gov.tr, resmigazete.gov.tr, btk.gov.tr) Kasım 2026'da kontrol edildi.
- **[Kısmen doğrulandı]** Resmî kaynakta varlığı/tarihi görüldü, ayrıntılar hukuk sitesi veya haber kaynaklarından alındı.
- **[Doğrulanmadı]** Resmî metinde kontrol edilemedi; iyi uygulama veya ikincil kaynak bilgisi. Kesin kural gibi sunma.

Kural uydurma. Bu listede olmayan bir yükümlülük sorulursa "bunu doğrulamadım, resmî kaynaktan/hukukçudan teyit edilmeli" de.

## İçindekiler
- Hangi site hangi bölümlere bakmalı
- 1. KVKK: aydınlatma metni
- 2. KVKK: açık rıza
- 3. Formlar
- 4. Çerezler
- 5. Ticari elektronik ileti ve İYS (bülten, SMS, kampanya)
- 6. E-ticaret: iletişim bilgileri
- 7. E-ticaret: ETBİS kaydı
- 8. E-ticaret: Mesafeli Sözleşmeler (ön bilgilendirme, cayma hakkı)
- 9. Fiyat gösterimi
- 10. İndirim ve kampanya gösterimi
- 11. Yanıltıcı iddialar, yorumlar, sektör kuralları
- 12. Alan adı (.tr)
- Hızlı kontrol listesi

## Hangi site hangi bölümlere bakmalı

| Site türü | Bölümler |
|---|---|
| Sadece tanıtım (form yok, analitik var) | 1, 4, 11 |
| İletişim/teklif formu olan site | 1, 2 (gerekirse), 3, 4, 11 |
| Bülten/SMS izni toplayan site | + 5 |
| E-ticaret | Hepsi |

## 1. KVKK: aydınlatma metni

- **Dayanak:** 6698 sayılı Kişisel Verilerin Korunması Kanunu md. 10; Aydınlatma Yükümlülüğünün Yerine Getirilmesinde Uyulacak Usul ve Esaslar Hakkında Tebliğ (RG 10.03.2018, sayı 30356). **[Doğrulandı]** https://www.kvkk.gov.tr/Icerik/4132/aydinlatma-yukumlulugunun-yerine-getirilmesinde-uyulacak-usul-ve-esaslar-hakkinda-teblig
- **Ne zaman:** Kişisel veri toplanırken (form, üyelik, sipariş, çerez, canlı destek).
- **İçerik (Kanun md. 10'da sayılanlar; metni kvkk.gov.tr'den kontrol et):** veri sorumlusunun kimliği; verilerin hangi amaçla işleneceği; kimlere ve hangi amaçla aktarılabileceği; toplama yöntemi ve hukuki sebebi; ilgili kişinin Kanun md. 11'deki hakları.
- **Uygulama:** Veri toplanan her noktada (form yanı, sipariş adımı) aydınlatma metnine bağlantı; altbilgide kalıcı bağlantı (`/kvkk-aydinlatma-metni`).
- **İspat yükü veri sorumlusundadır** (Tebliğ ve KVKK duyuruları). **[Kısmen doğrulandı]**
- Genel, her siteye kopyalanmış metin kullanma; müşterinin gerçek veri işleme süreçlerine göre hazırlanmalı (hangi form, hangi analitik aracı, hangi kargo/ödeme firmasına aktarım).

## 2. KVKK: açık rıza

- **Ayrı metin, ayrı onay:** İşleme açık rızaya dayanıyorsa aydınlatma ile açık rıza **ayrı ayrı** yapılır (Tebliğ md. 5). **[Doğrulandı]** Kişisel Verileri Koruma Kurulu'nun 18.02.2026 tarihli ve 2026/347 sayılı İlke Kararı da açık rıza metni ile aydınlatma metninin ayrı düzenlenmesi gerektiğini vurgular. **[Kısmen doğrulandı]** KVKK kamuoyu duyurusu: https://www.kvkk.gov.tr/Icerik/8710/ (karar metnini ve Resmî Gazete yayımını aç; ikincil kaynaklar RG tarihini 24.03.2026 olarak veriyor).
- **Başka hukuki sebep varsa açık rıza isteme:** Sözleşmenin ifası (siparişin teslimi), yasal yükümlülük (fatura) gibi sebeplere dayanan işlemede ayrıca açık rıza metni sunulmamalı, sadece aydınlatma yapılmalı. **[Kısmen doğrulandı]** (İlke Kararı'na ilişkin hukuk kaynakları; karar metninden teyit et.)
- **"Aydınlatma metnini okudum, onaylıyorum" kutusu koyma:** Aydınlatma bir bilgilendirmedir, onay gerektirmez; iki metni iç içe veya tek onayla sunmak sık ihlal olarak bildirildi. **[Kısmen doğrulandı]**
- Açık rıza: belirli bir konuya ilişkin, bilgilendirmeye dayanan, özgür iradeyle verilen; önceden işaretlenmemiş, hizmet şartına bağlanmamış onay. Açık rıza gerektiren tipik web durumları: pazarlama amaçlı profil çıkarma, yurt dışına aktarım gerektiren bazı araçlar, zorunlu olmayan çerezler. Hangi durumda gerektiğini hukukçu belirlemeli. **[Doğrulanmadı: duruma göre değişir]**

## 3. Formlar

- [ ] Sadece gerekli alanlar (veri minimizasyonu; KVKK'nın "amaçla bağlantılı, sınırlı ve ölçülü" ilkesi, Kanun md. 4).
- [ ] Form yanında aydınlatma metni bağlantısı.
- [ ] Pazarlama izni (SMS/e-posta/arama) ayrı, **önceden işaretlenmemiş** kutu; form gönderimi bu izne bağlanmamış.
- [ ] Açık rıza gerekiyorsa ayrı metin ve ayrı onay kutusu.
- [ ] Form verisinin nereye gittiği (e-posta, CRM, üçüncü taraf form aracı) aydınlatma metninde yer alıyor.
- [ ] Sağlık, din, etnik köken gibi **özel nitelikli** veri toplanıyorsa (ör. klinik formu "şikâyetiniz nedir?") ek koruma gerekir; mutlaka hukukçuya sor. **[Doğrulanmadı: ayrıntılar]**

## 4. Çerezler

- **Kaynak:** KVKK, Çerez Uygulamaları Hakkında Rehber (ilk yayım 2022; güncel sürüm Temmuz 2025, KVKK Yayınları No: 69). **[Doğrulandı: rehberin varlığı ve sürümü]** https://kvkk.gov.tr/Icerik/7353/Cerez-Uygulamalari-Hakkinda-Rehber
- Rehber bağlayıcı mevzuat değil, Kurum'un yol gösterici belgesidir; ama Kurul kararlarında (ör. e-ticaret sitesinin çerez politikasının açık ve eksiksiz olmadığına ilişkin 2022/229 sayılı karar, https://www.kvkk.gov.tr/Icerik/7275/2022-229) aynı ilkeler uygulanır. **[Kısmen doğrulandı]**
- **Zorunlu (kesinlikle gerekli) çerezler:** Sitenin çalışması ve kullanıcının talep ettiği hizmet için gerekli olanlar (oturum, sepet, güvenlik, çerez tercihini hatırlama). Rehbere göre bunlar için açık rıza aranmayabilir; aydınlatma yine gerekir. **[Kısmen doğrulandı]**
- **Analitik, reklam/pazarlama, kişiselleştirme çerezleri:** Genel kabul gören yorum, bunlar için açık rıza gerektiğidir. **[Kısmen doğrulandı: ikincil kaynaklar; rehberin ilgili bölümünü oku]**
- **Çerez bandı tasarımı (iyi uygulama, rehber metninde ayrıca kontrol et):** **[Doğrulanmadı]**
  - [ ] "Kabul et" ve "Reddet" eşit görünürlükte, aynı katmanda.
  - [ ] Kategoriler önceden işaretli değil.
  - [ ] Onay verilmeden analitik/reklam çerezleri ve pikselleri (GA4, Meta Pikseli, TikTok Pikseli vb.) çalışmıyor. Teknik doğrulama: tarayıcı geliştirici araçlarında, onay vermeden önce bu araçların istek göndermediğini kontrol et.
  - [ ] Kullanıcı tercihini sonradan değiştirebiliyor (altbilgide "Çerez Tercihleri" bağlantısı).
  - [ ] "Siteyi kullanmaya devam ederek çerezleri kabul etmiş sayılırsınız" türü örtülü onay kullanılmıyor.
- **Çerez politikası metni:** Kullanılan çerezlerin listesi (ad, sağlayıcı, amaç, süre, birinci/üçüncü taraf), hukuki sebep, tercih yönetimi.
- Rehberin kapsamı çerezlerle sınırlıdır; piksel, yerel depolama, parmak izi gibi benzer teknolojiler için de KVKK ilkelerinin uygulanıp uygulanmayacağını hukukçuya sor. **[Doğrulanmadı]**
- GA4'te onay moduna (Consent Mode) uygun kurulum, ölçüm kaybını azaltırken onay tercihine uyar; kurulum değişikliği onay gerektirir.

## 5. Ticari elektronik ileti ve İYS (bülten, SMS, kampanya)

- **Dayanak:** 6563 sayılı Elektronik Ticaretin Düzenlenmesi Hakkında Kanun; Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik (İYS ile ilgili değişiklik 04.01.2020). İleti Yönetim Sistemi (İYS), onayların alınması, ret hakkının kullanılması ve ispat için kurulmuş merkezî sistemdir. **[Doğrulandı]** https://ticaret.gov.tr/ic-ticaret/ticari-elektronik-iletiler/ileti-yonetim-sistemi-iys
- **Onay:** Tüketicilere SMS, e-posta veya arama ile ticari ileti (kampanya, indirim, bülten) göndermek için önceden onay gerekir; ticari ileti gönderen hizmet sağlayıcılar İYS'ye kayıt olur. **[Kısmen doğrulandı]**
- **İYS dışında alınan onay** (ör. web sitesindeki bülten formu) **üç iş günü içinde İYS'ye kaydedilmelidir;** ret bildirimleri de üç iş günü içinde İYS'ye iletilir. **[Kısmen doğrulandı: yönetmelik değişikliğine dayanan ikincil kaynaklar; yönetmelik metninden teyit et]**
- **Esnaf ve tacirler:** Esnaf ve tacirlere önceden onay olmadan ileti gönderilebilir, ancak ret hakkını kullanmışlarsa gönderilemez ve adreslerinin gönderimden önce İYS'ye kaydedilmesi gerekir. **[Kısmen doğrulandı]**
- **KVKK açık rızası ile İYS onayı ayrı rejimlerdir;** biri diğerinin yerine geçmez. **[Kısmen doğrulandı]**
- Web sitesi kontrolü:
  - [ ] Bülten/SMS formu kanal bazında onay alıyor (SMS / e-posta / arama ayrı ayrı veya açıkça belirtilmiş).
  - [ ] Onay kutusu önceden işaretli değil; satın alma veya üyelik onaya bağlanmamış.
  - [ ] Site/e-ticaret altyapısı onayları İYS'ye aktarıyor (entegrasyon var mı, altyapı sağlayıcısına sor).
  - [ ] Her iletide ret (abonelikten çıkma) yolu var.
  - [ ] Yorum isteme mesajları ve kampanya duyuruları da ticari ileti sayılabilir; onaysız kişilere gönderme. **[Doğrulanmadı: duruma göre]**

## 6. E-ticaret: iletişim bilgileri

- **Dayanak:** Elektronik Ticarette Hizmet Sağlayıcı ve Aracı Hizmet Sağlayıcılar Hakkında Yönetmelik md. 5 (RG 29.12.2022, sayı 32058). **[Doğrulandı]** https://www.resmigazete.gov.tr/eskiler/2022/12/20221229-5.htm
- Kendi e-ticaret sitesinin **ana sayfasından doğrudan ulaşılabilen "İletişim" başlığı** altında:
  - [ ] Tacirler için: ticaret unvanı, MERSİS numarası, merkez adresi. Esnaf için: adı soyadı, vergi kimlik numarası, merkez adresi.
  - [ ] KEP adresi, e-posta adresi, telefon numarası; varsa işletme adı veya tescilli marka.
  - [ ] Bağlı olunan meslek odası, tabi olunan meslek kuralları ve bunlara elektronik erişim yolu.
- Yönetmelikte 2026'da değişiklikler yapıldığı görülüyor; bu maddenin güncel hâlini mevzuattan kontrol et. **[Doğrulanmadı: 2026 değişikliklerinin bu maddeye etkisi]**

## 7. E-ticaret: ETBİS kaydı

- Elektronik ticaret veya aracılık faaliyetinde bulunan hizmet sağlayıcılar **faaliyete başlamadan önce** e-Devlet üzerinden Elektronik Ticaret Bilgi Sistemi'ne (ETBİS) kayıt olmalıdır. Tacirler MERSİS ve vergi numarası, esnaf T.C. kimlik ve vergi numarasıyla; e-ticarette kullanılan alan adı ve mobil uygulama bildirilir; KEP adresi, ödeme yöntemleri gibi bilgiler de istenir. **[Doğrulandı]** https://ticaret.gov.tr/ic-ticaret/elektronik-ticaret/elektronik-ticaret-bilgi-sistemi-etbis
- Sadece pazar yerinde (kendi sitesi olmadan) satış yapanların durumu konusunda kaynaklar farklı şeyler söylüyor; ayrıca yurt dışı merkezli aracı platformlar üzerinden satış yapanlar için bildirim yükümlülüğü belirtiliyor. **[Doğrulanmadı: müşterinin durumuna göre bakanlık SSS'sinden veya hukukçudan teyit et]**
- Sitede ETBİS logosu/karekodu gösterme zorunluluğu bakanlık sayfasında belirtilmiyor. **[Doğrulanmadı]**

## 8. E-ticaret: Mesafeli Sözleşmeler (ön bilgilendirme, cayma hakkı)

- **Dayanak:** 6502 sayılı Tüketicinin Korunması Hakkında Kanun md. 48; Mesafeli Sözleşmeler Yönetmeliği (RG 27.11.2014, sayı 29188) ve değişiklikleri. **[Kısmen doğrulandı]**
- **Ön bilgilendirme formu:** Tüketici siparişi onaylamadan önce ön bilgilendirme yapılmalı ve tüketicinin bunu okuduğunu teyit etmesi sağlanmalı; içerikte satıcı bilgileri, malın temel nitelikleri, vergiler dahil toplam fiyat, teslimat, cayma hakkının koşulları, süresi, usulü ve iade için taşıyıcı bilgisi gibi unsurlar bulunur. **[Kısmen doğrulandı: maddelerin tam listesini yönetmelik md. 5'ten al]**
- **Cayma süresi 14 gün:** 2022 değişikliğiyle 7 günden 14 güne çıkarıldı (RG 23.08.2022). **[Kısmen doğrulandı]** https://ticaret.gov.tr/haberler/internet-ve-telefon-vasitasiyla-yapilan-satislara-yeni-standartlar-geldi
- **1 Ocak 2026'da yürürlüğe giren değişiklikler** (Mesafeli Sözleşmeler Yönetmeliğinde Değişiklik, RG 24.05.2025, sayı 32909; haber ve hukuk kaynaklarına göre): **[Kısmen doğrulandı: RG metnini aç]**
  - Cep telefonu, akıllı saat, tablet ve bilgisayarda cayma hakkı istisnası kaldırıldı.
  - Cayma hakkıyla iade edilen ürünün kargo ücreti tüketiciden alınamaz.
  - Ön bilgilendirmede, dava açmadan önce arabulucuya başvuru şartının belirtilmesi gerekir.
- **Cayma hakkı istisnaları** (kişiye özel üretilen ürünler, çabuk bozulan ürünler, ambalajı açılmış hijyen ürünleri vb.) yönetmelik md. 15'te sınırlı sayıdadır; ürüne uygulanıp uygulanmadığını hukukçuya sor. **[Doğrulanmadı: güncel liste]**
- Web sitesi kontrolü:
  - [ ] Ödeme adımından önce ön bilgilendirme formu ve mesafeli satış sözleşmesi gösteriliyor, onay alınıyor.
  - [ ] Ürün sayfasında ve "İade ve Cayma" sayfasında 14 günlük cayma hakkı, nasıl kullanılacağı ve iade kargo bilgisi doğru ve güncel yazıyor (2026 öncesi metinlerde "iade kargo ücreti alıcıya aittir" gibi eskimiş ifadeler olabilir).
  - [ ] Toplam fiyat (kargo dahil) ödeme öncesi net görünüyor.
  - [ ] Teslim süresi belirtiliyor.

## 9. Fiyat gösterimi

- **Dayanak:** Fiyat Etiketi Yönetmeliği (2022 ve sonraki değişiklikler). **[Kısmen doğrulandı]**
- Satış fiyatı **tüm vergiler dahil** gösterilmeli; uygun ürünlerde birim fiyat (kg, litre, metre başına) de gösterilmeli; 2022 değişikliğiyle fiyatın uygulanmaya başladığı tarih bilgisi de istenmektedir. **[Kısmen doğrulandı: ikincil kaynaklar; çevrim içi satışa nasıl uygulandığını güncel yönetmelik metninden doğrula]**
- [ ] Fiyatlar TL ve KDV dahil.
- [ ] "Fiyat sorunuz" yerine fiyat veya fiyatı belirleyen etkenler açıkça yazılı (yasal zorunluluk ürüne/hizmete göre değişir; dönüşüm ve yapay zekâ okunabilirliği için de önerilir).
- [ ] Ek ücretler (kargo, kurulum, hizmet bedeli) ödeme adımından önce görünür.

## 10. İndirim ve kampanya gösterimi

- **Dayanak:** Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği; değişiklik RG 01.07.2026, sayı 33297, **1 Ağustos 2026'da yürürlükte.** **[Doğrulandı]** https://ticaret.gov.tr/haberler/ticaret-bakanligindan-indirimli-satis-reklamlarinda-seffafligi-artiracak-yeni-duzenleme
- **İndirimden önceki fiyat = indirimin başlangıcından önceki son on gün içinde uygulanan en düşük fiyat.** (2022-2026 arası bu süre 30 gündü; eski kurala göre hazırlanmış metinleri güncelle.) **[Doğrulandı]**
- Meyve-sebze gibi çabuk bozulan mallar ve hizmetlerde indirimli fiyattan bir önceki fiyat esas alınır. **[Doğrulandı]**
- **Şartlı kampanyalar** ("2 al 1 öde", "sepette %20" gibi şartlı satış reklamları) da indirimli satış hükümlerine tabi. **[Doğrulandı]**
- Aynı değişikliğin influencer içeriklerinde "reklam" ibaresi, tüketici yorumları, akademik unvanların kullanımı ve çocuklara yönelik profilleme reklamları konularında da kurallar getirdiği bildiriliyor. **[Doğrulanmadı: ayrıntıları RG metninden oku]** Sosyal medya tarafı için `karevoya-sosyal-medya`, reklam tarafı için `karevoya-ajans-reklam`.
- Web sitesi kontrolü:
  - [ ] Üstü çizili "eski fiyat" son 10 günün en düşük gerçek fiyatı; e-ticaret altyapısı fiyat geçmişini tutuyor mu?
  - [ ] Kampanya koşulları ve süresi açık.
  - [ ] Sahte geri sayım, gerçek olmayan "son 2 ürün" uyarısı yok.

## 11. Yanıltıcı iddialar, yorumlar, sektör kuralları

- "En iyi", "Türkiye'nin 1 numarası", "%100 doğal", "garantili sonuç", "doktorların önerdiği" gibi iddialar kanıt gerektirir; kanıtlanamayan iddia aldatıcı reklam riski taşır. Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği reklamların doğru ve dürüst olmasını ister. **[Doğrulanmadı: ilgili madde numaralarını yönetmelik metninden kontrol et]**
- Sahte, satın alınmış veya seçilerek gösterilen yorum kullanma. **[İlke; 2026 değişikliğindeki yorum kurallarının ayrıntısı doğrulanmadı]**
- **Sektöre özel kurallar** (sağlık hizmetleri ve sağlık beyanı, gıda takviyesi, kozmetik, ilaç, finans, alkol, eğitim, emlak vb.) ayrıca düzenlenir. Bu beceri bu kuralları ayrıntılı bilmez; marka profilindeki "Yasal/sektörel kısıtlar" alanını oku ve şüphede hukukçuya yönlendir. **[Doğrulanmadı]**

## 12. Alan adı (.tr)

- .tr alan adlarının yönetimi 2022'de Bilgi Teknolojileri ve İletişim Kurumu'na (BTK) devredildi; tahsis TRABİS (trabis.gov.tr) üzerinden, kayıt kuruluşları aracılığıyla yapılır. **[Kısmen doğrulandı]** https://www.btk.gov.tr/en/news/trabis-in-tanitimi-kamuoyuna-yapildi
- com.tr, net.tr, org.tr artık belgesiz ve "ilk gelen alır" esasıyla tahsis ediliyor (haber kaynaklarına göre). **[Kısmen doğrulandı]** Ücret ve kurallar için btk.gov.tr ve trabis.gov.tr'yi kontrol et.
- Marka adının .com.tr ve .com uzantılarını müşterinin adına (ajansın değil) kaydettirmesini öner; alan adı, DNS ve hosting değişiklikleri onay gerektirir.

## Hızlı kontrol listesi

Kurumsal site:
- [ ] KVKK aydınlatma metni (altbilgide ve formların yanında)
- [ ] Çerez bandı (Kabul/Reddet eşit) + çerez politikası; onaysız analitik/piksel yok
- [ ] Formlar: gerekli alanlar, önceden işaretsiz pazarlama izni, aydınlatmada "okudum onaylıyorum" yok
- [ ] Kanıtsız üstünlük iddiası yok

E-ticaret (yukarıdakilere ek):
- [ ] "İletişim" başlığında unvan, MERSİS, adres, KEP, e-posta, telefon, meslek odası
- [ ] ETBİS kaydı yapıldı (müşteriye sor; ajans e-Devlet işlemi yapmaz)
- [ ] Ön bilgilendirme formu + mesafeli satış sözleşmesi ödeme öncesi onaylı
- [ ] Cayma 14 gün, iade kargo ücreti tüketiciye yüklenmiyor, arabuluculuk bilgisi var (2026 kuralları)
- [ ] Fiyatlar TL, KDV dahil; birim fiyat gerekiyorsa var
- [ ] İndirimli fiyatta referans fiyat son 10 günün en düşüğü
- [ ] Bülten/SMS onayı kanal bazında, İYS'ye aktarılıyor

Her teslimde ekle: "Son kontrol tarihi: Kasım 2026. Yayından önce güncelliğini doğrulayın; metinler avukat/KVKK danışmanı onayından geçmelidir."

## Resmî kaynaklar

- KVKK: https://www.kvkk.gov.tr (rehberler, Kurul kararları, ilke kararları)
- Ticaret Bakanlığı: https://ticaret.gov.tr (e-ticaret, ETBİS, İYS, reklam ve tüketici mevzuatı)
- Resmî Gazete: https://www.resmigazete.gov.tr
- Mevzuat Bilgi Sistemi: https://www.mevzuat.gov.tr (güncel konsolide metinler)
- BTK: https://www.btk.gov.tr ve https://www.trabis.gov.tr (.tr alan adları)
- İYS: https://iys.org.tr (sistem işleyişi)
