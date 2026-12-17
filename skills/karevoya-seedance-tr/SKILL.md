---
name: karevoya-seedance-tr
description: "Seedance 2.5 (ByteDance) ile Türkçe konuşan yapay zeka videosunun istemini yazar, fiyatını söyleyip onay alır, Higgsfield ya da BytePlus'ta üretir ve kare kare kontrol eder. Kullanıcı 'Seedance', 'Higgsfield', 'BytePlus', 'Seedance istemi yaz', 'videoda Türkçe konuşsun', 'dudak uyumu', 'Türkçesi bozuk çıkıyor', 'yapay zeka videosu üret' dediğinde ya da elinde istem/brif/storyboard olan bir videonun yapay zekayla üretilmesini istediğinde kullan. Bir müşteri ya da marka için yeni video işi (fikir, senaryo, bütçe) ise önce karevoya-ajans-video kullanılır, üretim buraya devredilir. Örnek Dizi dizisinin klipleri için yapımın klip becerisi kullanılır; bu beceri onun ortak kurallarıdır. Organik paylaşım için kısa video fikri/metni isteniyorsa karevoya-sosyal-medya kullanılır."
---

# Seedance Türkçe — istem, maliyet, üretim, kontrol

Bu beceri, Seedance 2.5'te **Türkçe konuşan** videoları ilk denemede tutturma olasılığını en yükseğe çıkarmak için var. Kurallar ByteDance/BytePlus'ın resmi Seedance 2.5 kılavuzundan ve gerçek denemelerden geliyor (ayrıntı: `references/istem-kurallari.md`).

## Neden özel bir beceri gerekiyor

Seedance 2.5, Türkçeyi resmi dilleri arasında saymıyor (Çince, İngilizce, İspanyolca, Endonezce, Malayca, Tayca, Arapça, Portekizce, Vietnamca, Japonca, Korece). Türkçe istem yazınca hem talimatları yanlış anlıyor hem Türkçesi bozuluyor. Şu yöntemle Türkçe konuşma denemede çok iyi çıktı:

- **İstem İngilizce**, **replikler Türkçe** ve `{}` içinde, önünde dil notu: `says in natural Turkish: {...}`
- Konuşan karakterin **ses örneği** (`@Audio N`) ve sesin **sözlü tarifi**
- Resmi kılavuzun bölümlü yapısı

Bu yöntem riski çok azaltır ama sıfırlamaz; resmi belgeler bile altyazı ve "ikiz karakter" gibi hataların "yüzde yüz önlenemediğini" söylüyor. Bütçede tekrar payı bırak ve kullanıcıya "kesin tutar" deme.

## Ortama göre çalış

Bu beceri her yerde kullanılır: Claude Code (Windows, Mac, Linux), Claude masaüstü uygulaması, claude.ai. Elindeki araçlara bak ve ona göre ilerle; olmayan bir aracı varmış gibi davranma.

| Ortam | Yapabildiğin |
|---|---|
| Higgsfield bağlı (araçlar: `generate_video`, `media_upload` ...) ve dosya/komut erişimi var | Uçtan uca: istem, fiyat, yükleme, üretim, indirme, kare kontrolü |
| Higgsfield bağlı ama komut/dosya erişimi yok (ör. claude.ai) | İstem + fiyat + üretim; görselleri kullanıcı Higgsfield aracının yükleme penceresinden (`media_upload_widget`) yükler; kare kontrolü için videoyu izleyip yorum yapamazsan kullanıcıdan izlemesini iste |
| Higgsfield bağlı değil | İstemi ve yükleme listesini hazırla; kullanıcı Higgsfield/BytePlus/Dreamina arayüzünde elle yükler. Fiyatı bilinen oranlarla tahmin et ve "tahmin" olduğunu söyle |
| BytePlus API anahtarı kullanıcının ortamında (`ARK_API_KEY`) ve komut erişimi var | `references/uretim.md` B bölümüyle API'den üret |

Komutlar işletim sistemine göre değişir: Windows'ta `curl` sertifika iptal kontrolünde takılırsa `--ssl-no-revoke` ekle; Mac/Linux'ta gerekmez. `ffmpeg` yoksa resim küçültmeyi ve kare paftasını atla, kullanıcıya söyle.

## İş akışı

### 1. Bilgileri topla
Eksik olanı kullanıcıya **tek seferde** sor; çıkarılabilecek olanı sorma.
- Ne oluyor (tek cümle), kaç saniye, kaç kişi, kim ne söylüyor (replikler **aynen**)
- Görseller: ilk kare var mı; karakter, ürün, mekan, nesne görselleri
- Konuşan her kişinin ses örneği var mı (2–15 sn, temiz konuşma; en iyisi 5–10 sn)
- Stil (2D anime, 3D, gerçekçi reklam ...), en-boy oranı (16:9, 9:16 ...)
- Nerede üretilecek: Higgsfield (bu oturuma bağlı) mı, BytePlus API mı

### 2. Klibi böl
- **Sakin konuşma sahnesi** (tek mekan, 2–3 kişi, az hareket): 15–30 sn'lik **tek parça**, içinde 2–4 plan. Ses tonu ve ışık sabit kalır.
- **Hareketli sahne** (koşma, kovalamaca, kalabalık, hızlı kesmeler): 5–10 sn'lik parçalar, kurguda birleşir.
- Bir klipte **4'ten fazla kişi olmasın**; bir planda **tek kamera hareketi**.
- Konuşma hızı: saniyede en çok ~2 kelime; replik arası ~0,5 sn.
- Parçalar arasında devamlılık için bir klibin son karesini sonrakinin ilk karesi yap.

- **Bir üretimde birkaç açı / kısa planlar:** kurallar `karevoya-higgsfield/references/cekim-bicimi.md` (tek kaynak).

### 3. İstemi yaz
Aşağıdaki kalıp resmi `sd25-pe` becerisinin yapısını zaten içerir; kota tasarrufu için `sd25-pe`'yi ayrıca yükleme (çok büyük bir dosya). Yalnızca kullanıcı özellikle isterse ya da kalıba uymayan bir iş (video düzenleme, uzatma, 3D blok referansı) varsa yükle. Kurallar ve gerekçeleri: `references/istem-kurallari.md`.

```
Audio: only the characters' dialogue and the listed sound effects. No music, no
background music, no BGM, no score, no instrumental, no melody.

【Generation Goal】
Generate [stil + ışık, ör. a 2D Japanese anime style scene, flat cel shading, soft
morning light / a realistic product commercial, bright studio light]: [tek cümle özet].

【Reference Asset Roles】
Use @Image1 as the first frame.
This first frame defines the composition, character positions, poses, prop states,
the setting and the camera direction at the start of the video.
Use @Image2 for [KİŞİ A]'s face, hair and clothing without changing the first-frame
composition defined by @Image1.
Use @Image3 for [ÜRÜN/NESNE]'s shape, colours and labels without changing ...
Use @Audio1 for [KİŞİ A]'s [ses tarifi: yaş, cinsiyet, ton, enerji] voice timbre.

【Subjects and Relationships】
[KİŞİ A] is [kısa görünüm tarifi, bir kez]. [He/She] stands [sabit bir nesneye göre yer
+ kadrajın solu/sağı], facing [kime].
[NESNE] belongs only to [KİŞİ A] and stays in [his/her] right hand.

【Event Script】
Stage 1: At the start, [durum]. [hareket, vücut parçasıyla]. [KİŞİ A] says in natural
Turkish, [söyleyiş]: {[REPLİK]} [KİŞİ B] listens with mouth naturally closed.
At the end, [görünen durum].
Stage 2: Continuing from the previous stage, [hareket]. [KİŞİ B] says in natural
Turkish, [söyleyiş]: {[REPLİK]} At the end, [görünen durum].

【Maintain Consistency】
Keep identities and clothing, [nesne] count and ownership, positions relative to
[sabit nesne], camera direction and art style stable.
Sound: <[efekt]> <[ortam]>. No subtitles appear on screen. No music of any kind.
```

Kalıbın kilit noktaları (atlanırsa tipik hata):
- `Use @Image1 as the first frame.` **tek başına ve aynen** — yumuşatılırsa kadraj kayar.
- Görseller **karakterlerin ekrana ilk giriş sırasıyla** yüklenir (hepsi ilk karede varsa kadrajda soldan sağa) — yoksa karakterler yer değiştirir.
- **İlk kare ile çelişen referans** (ör. iki farklı nesne çizilmiş bir sayfa ya da ilk karedekinden farklı bir nesne) yüklenmez; ilk kare esastır, çelişki kullanıcıya bildirilir.
- 【Unused Assets】 yalnızca **yüklenip** kullanılmayan dosyalar için; klasörde duran ama yüklenmeyen dosyalar istemde anılmaz.
- **Sağ/sol** ve **sabit nesneye göre yer** — yoksa karakter ters döner, nesne el değiştirir.
- Her aşamanın **bitiş durumu** — yoksa nesneler kaybolur.
- Süre, oran, çözünürlük **isteme yazılmaz**, ayar olarak verilir.
- Replik kelimesi kelimesine; sözün ardından kelime tekrarı ya da kelimeye ayrı ton yok (altyazı çıkarır). Söyleyiş, replikten önce yazılır (`says in natural Turkish, excited: {...}`).
- Seste "su, dalga, yankı" kelimesi yok (ses bozulması); deniz görünse bile.
- Stil açıkça yazılır ("2D Japanese anime style"); yazılmazsa gerçekçiye kayar.
- Abartılı duygu kelimesi yok (parlayan göz); duygu bedenle anlatılır.

**Ek kilitler ve teknikler** (Higgsfield'in resmî Seedance 2.5 kılavuzundan; ayrıntı ve örnek cümleler `references/kilitler-ve-teknikler.md`). Kalıbın yerine geçmez; klipte belirli bir risk varsa eklenir:
- Fazladan kişi riski → **sayı kilidi** ("exactly three children, never four, no background double").
- Karşılıklı konuşma ya da ters açı → **ekran yönü kilidi** (kim hep solda, kim hep sağda; kamera dönünce yer değiştirmezler).
- Nesne ya da kıyafet durumu değişiyorsa → **durum yalnız ilerler**, plan plan yazılır (yırtık yırtık kalır, ıslak kurumaz).
- Bir şey yasaksa yerine ne olacağı yazılır ("no smoke" değil "clear sky with a few small clouds").
- Mekân kişilerden ayrı ve önce yazılır.
- Tek yanlış öğe için yeniden üretmek yerine düzenleme: "change only X ... keep everything else unchanged".
- **2D/anime işte** (9. bölüm, henüz denenmedi): lens/bokeh/alan derinliği kelimesi yok, stil cümlesi her klipte aynı; tek ana aksiyon; konum sabit nesneye bağlı; plan sonunda kilit satırı; eşya defteri; kaza bitiş noktası olmaz; moderasyon reddinde dram korunup tetikleyen kelime değiştirilir.

### 4. Ön kontrol
Higgsfield'de üretilecekse önce `karevoya-higgsfield` becerisini yükle ve onun "Tek seferde tutma" listesini ve `references/hata-katalogu.md`'nin ilgili bölümlerini tara (geçmişte kredi yakmış istem hataları ve önlemleri; her iş türünde geçerli). Üretimden sonra çıkan istem hatasını o kataloğa ekle.
Göndermeden önce `references/on-kontrol.md` listesinden geç. Özellikle: her görselin tek görevi var mı, replikler kaynakla birebir aynı mı, iki yerde çelişen bir şey var mı, referans resimler çıktı çözünürlüğünden büyük mü (büyükse küçült; büyük resim çimende "parmak izi" dokusu yapıyor).

### 5. Maliyeti söyle ve onay al — ATLANMAZ
Kullanıcının parası harcanır; her üretimden önce **ne üretileceğini, sürede ve kredi/dolar olarak fiyatı** söyle, açık bir "evet" bekle. Dolaylı cevap, önceki bir onay ya da "devam" havası onay sayılmaz. Fiyatı tahmin etme, sorgula:
- Higgsfield: `estimate_video_cost` (ücretsiz). Bilinen: Seedance 2.5, 480p ≈ saniyesi 3 kredi.
- BytePlus resmi: Seedance 2.5, 480p ≈ $0,103/sn, 720p ≈ $0,231/sn (Kasım 2026; fiyat sayfasından doğrula).
Tekrar üretim gerekirse onu da ayrıca sor.

### 6. Üret
Higgsfield ya da BytePlus adımları: `references/uretim.md`. Kısaca: dosyaları yükle → üret → bitmesini bekle → indir.

### 7. Kontrol et ve göster
- İndirilen videodan kare paftası çıkar ve **kendin bak**: kimlik, kıyafet, ters dönme, nesne kaybı/çoğalması, fazladan kişi, yazı/altyazı, stil kayması.
- Türkçeyi sen dinleyemezsin; kullanıcıdan dinlemesini iste. "Türkçe doğru" diye iddia etme.
- Videoyu kullanıcıya gönder; gördüğün sorunları açıkça yaz.

## Ses örneği yoksa
Konuşan kişinin örneği yoksa Türkçe bozulma riski belirgin artar. Seçenekler: (a) önce Seed Audio ile o karaktere kısa bir Türkçe ses örneği üret (çok ucuz; Higgsfield `seed_audio`, kısa replik ≈ 0,3 kredi) ve onu `@Audio` olarak ver; (b) ilk düzgün çıkan klipten 5–10 sn temiz konuşma kesip örnek yap. Kullanıcıya hangisini istediğini sor; ikisi de kredi harcar.

## Reklam işlerinde yapay zeka bildirimi (Türkiye)
Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği'nde 1 Temmuz 2026 değişikliği (Resmî Gazete 33297, yürürlük 1 Ağustos 2026): insandan ayırt edilemeyen dijital/yapay zeka karakterleri reklamda **açık, anlaşılır ve ayırt edilebilir** biçimde belirtilmeli; gerçek bir kişinin yapay zeka kopyasının ürünü kullanmış gibi gösterilmesi yasak. Reklam videolarında kullanıcıya bu bildirimi hatırlat (ayrıntı: `karevoya-ajans-video` ve `karevoya-ajans-reklam`). Kaynak: https://www.resmigazete.gov.tr/eskiler/2026/07/20260701-9.htm — yayından önce güncelliğini doğrula.

## Yapma
- Kredi harcayan hiçbir işi onaysız başlatma.
- API anahtarı, kart ya da şifre isteme, yazma, sohbete yapıştırtma. BytePlus anahtarını kullanıcı kendi bilgisayarına ortam değişkeni olarak kaydeder.
- Gerçek kişi, marka logosu ya da telifli karakter taklidi isteyen işleri bu beceriyle üretme.
