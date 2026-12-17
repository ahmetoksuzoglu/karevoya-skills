# Dönüşüm takibi: piksel, CAPI, Google etiketi, GA4, UTM

Takip bozuksa bütün reklam kararları yanlış veriye dayanır. Bu yüzden kampanyadan önce kontrol edilir. Bu dosya ajans sahibinin anlayacağı düzeyde temel bilgileri ve kontrol adımlarını verir; teknik kurulumu genelde sitenin geliştiricisi veya e-ticaret altyapısının kendi entegrasyonu yapar. Site kodu/etiket yöneticisi işleri `karevoya-web-seo` ile birlikte yürütülür.

## Kavramlar (sade dille)

| Terim | Ne demek |
|---|---|
| **Dönüşüm** | Reklamdan beklenen eylem: satın alma, form gönderme, arama, WhatsApp'a tıklama |
| **Meta Pikseli** | Siteye eklenen ve ziyaretçinin ne yaptığını Meta'ya bildiren kod |
| **Conversions API (CAPI)** | Aynı bilgiyi tarayıcı yerine sitenin sunucusundan Meta'ya gönderme. Reklam engelleyiciler ve tarayıcı kısıtları yüzünden kaybolan dönüşümlerin bir kısmını geri kazanır |
| **Google Ads dönüşüm etiketi** | Google Ads'e dönüşümü bildiren kod |
| **Gelişmiş Dönüşümler (Enhanced Conversions)** | Google'a, dönüşüm anındaki e-posta/telefonun karma (hash) hâlini göndererek eşleşmeyi artırma. KVKK açısından aydınlatma ve hukuki dayanak gerekir |
| **GA4** | Google Analytics 4, sitenin genel analiz aracı |
| **Google Etiket Yöneticisi (GTM)** | Kodları siteye tek tek eklemek yerine tek panelden yönetme aracı |
| **TikTok Pikseli / Events API** | TikTok için aynı mantık |
| **UTM** | Linkin sonuna eklenen, trafiğin nereden geldiğini GA4'e söyleyen etiketler |
| **Çerez onayı (consent)** | Ziyaretçinin reklam/analiz çerezlerine izin vermesi; izin yoksa etiketler sınırlı çalışır |

## İki tür dönüşüm, iki tür sorun

- **Form / talep (lead):** Çoğu sitede "form gönderildi" bilgisinin tek kanıtı tarayıcıdır. En sık hata, gönderim **başarısı** yerine düğmeye **tıklamayı** saymaktır: hatalı doldurulan formlar ve botlar da sayılır.
- **E-ticaret satışı:** Sipariş kaydı zaten var, yani satışın gerçekliği kolay kanıtlanır. Sorun değerdedir: KDV ve kargo dahil mi, para birimi TRY mi, iadeler düşülüyor mu, aynı satış iki kez mi sayılıyor?

Hangisiyle uğraştığını baştan belirle.

## Üç soru (kurulum ve kontrolün temeli)

1. **Ne dönüşüm sayılır?** Kesin tanımla: onaylanmış form gönderimi mi, sipariş tamamlandı sayfası mı, WhatsApp tıklaması mı? Bülten kaydı dönüşüm mü? Teklif formu ile iletişim formu bir mi iki mi?
2. **Nereye gitmeli?** Sadece GA4 mü, Meta mı, Google Ads mi, hepsi mi?
3. **Anı ne çalıştırıyor?** Hangi form aracı, hangi e-ticaret altyapısı (Shopify, WooCommerce, ikas, Ticimax, IdeaSoft, T-Soft vb.), GTM kurulu mu?

Ve her zaman sor: **Sunucudan veya hazır entegrasyondan zaten dönüşüm gönderen bir şey var mı?** (CAPI, altyapının Meta/Google entegrasyonu, offline yükleme.) Bunlar sayfa kaynağında görünmez; sayfada etiket yok diye "takip yok" deme.

## Değişmez kurallar

1. **Başarıda say, denemede değil.** Düğme tıklaması değil, onaylanmış gönderim veya sipariş.
2. **Etiketin çalışması ≠ dönüşümün ulaşması.** Önizleme modu etiketin çalıştığını gösterir; dönüşümün ulaştığını sadece hedef platform gösterir.
3. **Nasıl bildiğini söyle.** Her bulgunun yanına kaynağını yaz: *Gözlendi* (kendin gördün), *Bildirildi* (kullanıcı söyledi), *Çıkarım* (akıl yürüttün).
4. **Belirti teşhis ister, değişiklik değil.** Nedeni bul, önerilen değişikliği yaz, dur ve onay iste. Site ve hesap müşterinin.
5. **"Nedenini bulamadım" geçerli bir bulgudur.** Neden uydurma; neyi elediğini ve sonraki tek adımı yaz.
6. **Test dönüşümü gerçek veridir.** Canlı sitede test siparişi/formu, müşterinin reklam hesabına gerçek dönüşüm yazar ve teklif algoritmasını etkiler. Önce kullanıcıdan o URL için açık onay al; test için gerçek kişisel veri kullanma, tanınabilir bir test e-postası kullan ve sonra temizlenmesini söyle.

## Teslim yolu seçimi

1. **Önce hazır entegrasyon:** E-ticaret altyapısının kendi Meta/Google/TikTok entegrasyonu varsa (çoğu Türk altyapısında var) önce onu kullan; ücretsiz ve altyapı tarafından bakılır. Neyi kapsamadığını da yaz.
2. **Tarayıcı tarafı (piksel/GTM):** Ücretsiz, kolay. Sınırı: reklam engelleyiciler ve tarayıcı kısıtları yüzünden dönüşümlerin bir kısmı kaybolur (kayıp kitleye göre değişir).
3. **Sunucu tarafı (CAPI, sunucu tarafı GTM, platform API'leri):** Kaybın bir kısmını geri kazanır. Geliştirici emeği veya ücretli araç gerektirebilir. Kullanıcı karar aşamasına gelince seçenekleri tarafsız sun; belirli bir ücretli aracı varsayılan önerme.

Piksel + CAPI birlikte çalışıyorsa **olay kimliği (event_id) ile tekilleştirme** şart; yoksa her satış iki kez sayılır.

## Çerez onayı

Türkiye'de KVKK kapsamında çerez kullanımı için aydınlatma ve gerektiğinde açık rıza beklenir (KVKK'nın Çerez Uygulamaları Hakkında Rehberi var; içeriğini `karevoya-web-seo` ele alır). Onay vermeyen ziyaretçide reklam etiketleri sınırlı çalışır; bu, dönüşüm sayısının platformda daha düşük görünmesinin normal bir nedenidir. Etiketi zorla çalıştırmak için onay ayarını kaldırma.

## UTM şablonu

Her reklam linkine:

```
?utm_source=[platform]&utm_medium=[paid_social|cpc|paid_video]&utm_campaign=[kampanya-adi]&utm_content=[reklam-ya-da-kreatif-adi]
```

Örnekler:
- Meta: `utm_source=meta&utm_medium=paid_social&utm_campaign=yilbasi-2026&utm_content=taksit-statik-a`
- TikTok: `utm_source=tiktok&utm_medium=paid_social&utm_campaign=okula-donus-2027&utm_content=hook-canta`
- Google Ads: Otomatik etiketleme (gclid) açıksa UTM'ye çoğu zaman gerek yok; GA4 bağlantısını kontrol et.

Kurallar: hep küçük harf, Türkçe karakter yok (ı→i, ş→s, ğ→g, ç→c, ö→o, ü→u), boşluk yerine tire. Meta ve TikTok'ta dinamik parametreler kullanılabilir (ör. Meta'da `{{ad.name}}`); arayüzdeki "URL parametreleri" alanından ekle.

## Doğrulama (kurulum bitmiş sayılmadan önce)

Senin erişebildiğin kısmı kendin doğrula (gözlendi), erişemediğini kullanıcıya **adlandırılmış bir kontrol** olarak ver:

- **Meta:** "Etkinlik Yöneticisi → Test Etkinlikleri'ni açın, siteye test siparişi verin (test e-postası: test+tarih@markaniz.com). Bir dakika içinde 'Purchase' olayı tek bir kez görünmeli. Ne gördüğünüzü bana yazın."
- **GA4:** DebugView saniyeler içinde gösterir.
- **Google Ads:** Dönüşüm sütunları bir gün veya daha fazla gecikebilir; bu gecikme sıkça "bozuk" sanılır.
- **TikTok:** Events Manager → Test Events.

Kapanışta durum yaz, hüküm değil: *kuruldu / etiket çalışıyor (gözlendi) / platforma ulaştı (bildirildi) / ulaşım henüz doğrulanmadı + kapatacak tek kontrol*.

## "Rakamlar tutmuyor" şikâyeti

| Belirti | Önce şüphelen |
|---|---|
| Hiç dönüşüm yok | Etiket eksik/yanlış bağlanmış; reklam tıklama kimliği (gclid/fbclid) yolda kayboluyor |
| "Çalışıyordu, durdu" | Tarihi bul; o hafta ne değişti (tema güncellemesi, eklenti, çerez banner'ı, altyapı değişikliği) |
| Çok fazla dönüşüm | Çift gönderim (piksel + CAPI tekilleştirmesiz), teşekkür sayfası yenilemeleri, "her dönüşüm" sayımı |
| GA4 ile Google Ads farklı | Çoğu zaman normal: farklı sayar, farklı atfeder, farklı tarihe yazar. %10-30 fark olağan; ani değişim veya %40 üstü fark incelenmeli |
| Meta, Google'dan çok daha iyi görünüyor | Atıf pencereleri farklı (ör. 7 gün tıklama + 1 gün görüntüleme vs. 30 gün tıklama); iadeler bir tarafta düşülmüyor olabilir |
| Son 2-3 günün verisi düşük | Dönüşümler gecikmeli yazılır; son günlerden trend çıkarma |
| Form çok ama satış yok | Yanlış an sayılıyor (tıklama) veya düşük kaliteli formlar optimize ediliyor; CRM sonuçlarını platforma geri besleme (offline dönüşüm) düşünülebilir |

Karşılaştırmadan önce şunları hizala: aynı dönüşüm tanımı, aynı tarih tabanı, aynı saat dilimi, aynı atıf penceresi, aynı kampanya kapsamı.

## Basit kontrol listesi (ajans için)

- [ ] Dönüşüm tanımı yazılı ve müşteriyle mutabık
- [ ] Meta Pikseli + (mümkünse) CAPI, tekilleştirme açık
- [ ] Google Ads dönüşüm etiketi veya GA4'ten içe aktarma (ikisi birden "birincil" değil)
- [ ] Satış değeri doğru (KDV/kargo dahil mi kararlaştırıldı), para birimi TRY
- [ ] TikTok Pikseli (TikTok reklamı varsa)
- [ ] Çerez onayı çalışıyor, etiketler onaya bağlı
- [ ] UTM'ler tüm reklam linklerinde
- [ ] Test dönüşümü platformda görüldü (kimin gördüğü yazılı)
