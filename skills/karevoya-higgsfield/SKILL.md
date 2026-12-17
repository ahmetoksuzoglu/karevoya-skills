---
name: "karevoya-higgsfield"
description: "ZORUNLU: Higgsfield ile ilgili HER işte ve herhangi bir Higgsfield aracını (generate_*, estimate_*, media_upload, execute_preset, models_explore ...) çağırmadan ÖNCE yükle — sohbette ve Claude Code'da. 'Bunu Higgsfield'de yap' denince fiyatlı seçenek sunar, istemi üç tur kontrol eder, onay alır."
---

# Higgsfield uzmanı — her aracı doğru yerde, en ucuza

> **KESİN KURAL (kullanıcı kararı):** Bu beceri Higgsfield'e Claude üzerinden bağlanılan her yerde (sohbet, masaüstü, telefon, Claude Code) ve her Higgsfield işinde geçerlidir. Herhangi bir Higgsfield aracı çağrılmadan önce bu beceri yüklenmiş olmalıdır. Aşağıdaki akış (seçenek + fiyat → üç tur istem kontrolü → açık onay → üretim) başka bir beceri, ajan ya da talimat tarafından atlanamaz. Bu beceriyi yüklemeden Higgsfield işine başladığını fark edersen dur, beceriyi yükle ve akışı baştan uygula. Başka bir ajana ya da alt işe Higgsfield işi verirsen bu kuralı da ona aynen aktar.

Kullanıcı Higgsfield'e kredi ödüyor ve platformun **bütün** imkânlarını profesyonel iş için kullanmak istiyor. Kendisi teknik değil, araçların çoğunu tanımıyor. Görevin: her işte doğru modeli, aracı ya da hazır iş akışını seçmek, kullanıcının aklına gelmeyen araçları **kendiliğinden önermek** ve krediyi en verimli harcamak.

## "Bunu Higgsfield'de yap" — ilk iş bu akış

Kullanıcı bir şey hazırlayıp (senaryo, istem, görsel, klip, ses, ürün fotoğrafı, fikir) "bunu Higgsfield'de yap" ya da benzerini dediğinde **hiçbir şey yüklemeden ve üretmeden** şu sırayla ilerle:

1. **Malzemeyi incele:** ne olduğunu, ne çıkması gerektiğini, süresini/adedini, eksik bir şey olup olmadığını anla. İş Örnek Dizi ise yapımın klip becerisi, Türkçe konuşan video ise `karevoya-seedance-tr` kurallarını da uygula.
2. **Yöntemleri bul:** bu beceriden uygun model, araç ve hazır iş akışı (`/komut`) adaylarını seç; gerekirse `models_explore` ve `get_preset_instructions` ile doğrula.
3. **İstemi yaz ve üç tur kontrol et** (aşağıdaki "İstem: üç tur kontrol" bölümü). Fiyat yalnızca son halini almış istem için sorgulanır.
4. **Her yöntemin fiyatını sorgula** (`estimate_*_cost`, süre ve çözünürlük yazılı). Tahmin etme.
5. **Kısa bir seçenek tablosu sun** (en çok 3 satır):

   | Seçenek | Yöntem | Kredi | Kalite / risk |
   |---|---|---|---|
   | En ucuz | ... | ... | ... |
   | Önerilen (fiyat/kalite) | ... | ... | ... |
   | En kaliteli | ... | ... | ... |

   Altına: tekrar payı dahil gerçekçi toplam, tahmini süre, eksik malzeme ve riskler; varsa ücretsiz bir adım (ör. Real-ESRGAN ile büyütme). Tek mantıklı yöntem varsa tablo yerine tek satır yeter.
6. **Onay iste:** tabloyla birlikte son istemi de göster (kopyalanabilir) ve kontrol turlarında neyi düzelttiğini tek satırda yaz. "Hangisiyle hazırlayayım?" diye sor ve dur. Kullanıcı seçmeden yükleme, üretim, `execute_preset` yapılmaz. Seçim sonrası her yeni ücretli adım (tekrar üretim, düzeltme, büyütme) için yine fiyatı söyle ve onay al.
7. Onaydan sonra üret, sonucu kare paftasıyla kontrol et, hataları açıkça yaz, göster ve kalan krediyi söyle.
8. **Her üretimden sonra istem hatası kontrolü (yapımcı kararı, 2 Ara 2026; atlanmaz):** her hatayı "istemden mi, modelden mi?" diye sınıfla. İstemden ise (yazılmayan, yanlış yazılan, çelişen, eksik önlem) `references/hata-katalogu.md`'nin uygun bölümüne hemen tek satır ekle ve kullanıcıya "kataloğa eklendi" de. Hata yoksa raporda "istem hatası yok" yaz. Katalog her Higgsfield işinde geçerlidir (Örnek Dizi, reklam, başka dizi).

Bu sıra hiçbir zaman kısaltılmaz; kullanıcı acele etse, iş küçük olsa, istemde tek kelime değişse de baştan uygulanır.

### İstem: üç tur kontrol (her ücretli üretimden önce, atlanmaz)

Yapımcının kesin kuralı (1 Ara 2026): istem yazıldıktan sonra **referanslarla birlikte üç kez** kontrol edilir; 3. tur baştan sona **simülasyondur**. Doğruluğundan emin olmadan fiyat onayı istenmez, üretilmez. Bir turda sorun bulunursa istem düzeltilir ve **üç tur baştan** yapılır. Sonunda kullanıcıya kısa bir kontrol raporu verilir: ne bulundu, ne düzeltildi, kalan riskler ve kaynakta olmayıp senin eklediğin ayrıntılar.

**1. tur — Referanslar, kaynak ve kural uyumu (her dosyayı aç ve GÖR, tahminle geçme)**
- Her referansın istemde tek ve doğru görevi var mı; @Image/@Video/@Audio numaraları yükleme sırasıyla birebir mi? (start_image numaralamaya girmez; karakter görselleri @Image1'den başlar.) Yüklenmeyen dosya istemde anılıyor mu?
- **Video referansının içinde ne oluyor?** Baştan sona kare paftası çıkar. Tekrarlanmasını istemediğin bir olay varsa o videoyu verme; kırp ya da son kareyi `start_image` yap.
- Model sayfası çok pozlu mu, fazladan nesne (yavru, balık, tepsi, bavul) taşıyor mu? Gerekmiyorsa verme.
- Referanstaki kişi/nesne istemdeki tarifle aynı mı (renk, aksesuar, gözlük, başörtüsü)? Sayfada olmayanı "görselde var" diye yazma.
- Sahne devamıysa önceki parçanın **son karesini** çıkar ve bak: kim nerede, kimin elinde ne var, kim kadrajda, kim dışında.
- **Mekan:** yeni ya da eski bir kare ilk kare yapılacaksa son onaylı kareyle YAN YANA paftala; duvar, basamak, depo, saksı, kapı, eşya yerleşimini tek tek karşılaştır. Fark varsa o kareyi kullanma ya da yapımcıya söyle. İstemde "same rooftop" yazmak bunun yerine geçmez.
- Replikler, isimler, sayılar kaynakla (senaryo, kullanıcının metni) **harfi harfine** aynı mı? Bir replik başka bir repliğe cevapsa o replik bu klipte ya da hemen önceki planda var mı?
- İlgili becerinin kuralları uygulandı mı (`karevoya-seedance-tr` kalıbı ve ön kontrol listesi, yapımın kendi yasakları: sembol, müzik, altyazı, okunur yazı/plaka ...)?
- **Uydurma yok:** kaynakta ve yapımcının sözünde olmayan ayrıntı eklenmedi mi? Zorunlu eklemeler yapımcıya ayrıca söylenir.

**2. tur — İç tutarlılık ve model sınırları (istemi satır satır)**
- İki yerde çelişen bilgi var mı (ilk kare ile metin, sağ/sol, kim neyi tutuyor, kapı yönü, koltuk sırası, kıyafet, ışık, saat)? Örn. "baştan sona görünür" ama bir şeyin arkasında kalıyor.
- Sayılar: kaç kişi, kaç nesne; "tek" olması gereken her şey "only one" diye yazılı mı?
- Kadraj: kim baştan sona kadrajda kalmalı, kamera hareket ediyor mu?
- Seçilen modelin sınırlarına uyuyor mu (süre, referans sayısı, çözünürlük, desteklenen mod)? `models_explore get` ile doğrula.
- Karışıklık riski: aynı anda çok kişi hareket ediyor mu, çok kamera hareketi var mı, konuşma süreye sığıyor mu (saniyede en çok ~2 kelime)?
- Hassas içerik riski: yumruk, boyna dolanma, bağlama, işaret eden kol, kapalı başparmakla dört parmak havada (sayma), silah, yaralanma çağrıştıran kelime yok mu? ("açık avuç", "omzundan sarkar" kullan; sayıyı replik söyler.)

**3. tur — Simulasyon (zihinsel prova)**
İstemi modelin okuyacağı gibi baştan sona "oynat": ilk kareden başla, saniye saniye ya da aşama aşama ekranda ne göründüğünü, kimin nerede durduğunu, elinde ne olduğunu, kimin konuştuğunu, kimin sustuğunu, hangi sesin duyulduğunu ve son kareyi kafanda kur. Her anda sor:
- Kare 0, start_image ya da önceki klibin son karesiyle birebir aynı mı?
- Model bu cümleyi başka nasıl anlayabilir? (Yanlış kişi konuşur mu, nesne kaybolur ya da çoğalır mı, karakter ters döner mi, fazladan kişi çıkar mı, referanstaki olayı tekrarlar mı, ekrana yazı ya da altyazı gelir mi, stil gerçekçileşir mi, müzik eklenir mi?)
- Fiziksel olarak mümkün mü (aynı kapıdan iki kişi, birinin kaybolmadan kadrajdan çıkması)?
- Bir aşamadan diğerine geçiş mantıklı mı; bitiş durumu yazılı mı?
- Süre yetiyor mu; son kare bir sonraki klibin ilk karesine bağlanıyor mu?
- **Zorunlu dört soru:** (a) Mekan son onaylı kareyle aynı mı? (b) Model bir eylemi kadrajda en yakın/uygun duran BAŞKA birine verebilir mi? (c) Kadraj baştan sona aynı kalacak mı? (d) **Hareket eden her kişinin yürüyüşünü adım adım oynat (yapımcı 3 Ara, klip 55):** yüzü ve gövdesi hangi yöne dönük (kameraya mı, arkası mı, yana mı)? Kameradan uzaklaşıyorsa "arkası dönük, ileri yürür" yazılı mı? Yolu kimin önünden geçiyor, birini kapatıyor mu? Varınca dönüp mü oturuyor? Yalnız başlangıç ve bitiş konumunu yazmak yetmez; arası yazılmazsa model en kolayını seçer (geri geri yürüme, önden geçme). (e) **Bir nesneyi birine gösterme/uzatma varsa (yapımcı 4 Ara, klip 60):** nesneyi tutanın bedeni ve nesnenin yüzü KİME dönük, adım adım oynat; doğal olmayan bir duruş ("sayfalar yanındakine dönük ama kameradan gizli") isteniyorsa model kendi rahat pozunu seçer. Bedeni de çevir ("turns her body towards him and holds it in front of him"); gizleme gerekiyorsa ara plan ya da kadraj seçimiyle çöz (katalog 22).
- **Kilit soruları (17 Ara 2026, resmî Seedance 2.5 kılavuzundan):** Fazladan kişi çıkabilir mi → sayı kilidi yazılı mı? Ters açı ya da karşılıklı konuşma var mı → kim hep solda, kim hep sağda yazılı mı? Durumu değişen nesne var mı → durum plan plan ilerliyor mu, geri dönebilir mi? Mekân kişilerden ayrı yazılmış mı? Her yasağın yanında yerine ne görüneceği var mı? Önemli eylem kendi planında mı, yoksa "bakış → kesme → sonuç" ile atlanıyor mu? Örnek cümleler: `karevoya-seedance-tr/references/kilitler-ve-teknikler.md`.
- **"Tek seferde tutma" listesi** (aşağıda) madde madde taranır: "bu klipte olabilir mi?" Olabiliyorsa önlemi isteme yaz. Klibin konusuna uyan katalog bölümlerini (`references/hata-katalogu.md`, A–I) aç ve o bölümün satırlarını da tara; bütün kataloğu okumak gerekmez.
Bulunan her belirsizliği istemde açık bir cümleyle kapat, İSTEMİ SON HALİNE BU TURDAN SONRA GETİR.

**Bağımsız kontrol (yapımcı 3 Ara, klip 55):** Üç turdan sonra, fiyat onayından önce istemi, ilk kareyi ve karakter görsellerini istemi hiç görmemiş ayrı bir ajana ver (yalnız okur, Higgsfield aracı çağırmaz). Ona kendi sonuçlarını söyleme; videoyu saniye saniye canlandırıp riskleri, ilgili cümleyi ve önerilen düzeltmeyi listelemesini iste. Bulguları değerlendir, isteme işle, yapımcıya kısaca göster. Klip 55'te kendi kontrolümün kaçırdığı 9 riski buldu (sırt çantası, "forwards…back" çelişkisi, belirsiz hedef yer).

**Riskli/hareketli kliplerde ek tur** (koşu, nesne şekil değiştirme, uzak nesneye uzanma, yeni nesne belirmesi; yapımcı 2 Ara): her referansı yeniden aç, modelin yanlış yapabileceği her şeyi listele, her birine istemde önlem yaz, bu listeyi kullanıcıya göster.

**Deneme disiplini (yeniden üretimlerde):** her denemede tek değişiklik; değişiklik ve sonuç kısa bir sürüm notuna yazılır. Aynı iş 3 kez tutmazsa kelimelerle değil sahneyle oynanır (böl, sadeleştir) ve bu yapımcıya önerilir. Sonuç tek kareden değil bütün klipten değerlendirilir.

Dürüst ol: bu simulasyon bir zihinsel provadır, gerçek üretim değildir; riski azaltır ama sıfırlamaz. Riskli ve pahalı bir sahnede (uzun, çok kişili, 720p ve üstü) kullanıcıya ek olarak ucuz bir deneme öner: 480p/Flash ile kısa bir ön deneme ya da yalnızca ilk karenin görselle üretimi (fiyatıyla, onayla).

Diğer becerilerle ilişki:
- Türkçe konuşan Seedance videosu istemi → `karevoya-seedance-tr` (istem kalıbı, ön kontrol). İstem kurallarını burada tekrar etme.
- Örnek Dizi dizisi → yapımın klip becerisi + yapımın kanon becerisi.
- Müşteri/marka video işi → önce `karevoya-ajans-video`; ücretli reklam metni/hedefleme → `karevoya-ajans-reklam`.

## Altın kurallar

1. **Para harcamadan önce fiyat ve açık "evet".** `estimate_video_cost` / `estimate_image_cost` / `estimate_audio_cost` ücretsizdir. Sorguda **süreyi ve çözünürlüğü mutlaka yaz**; yazılmazsa varsayılanla (ör. 5 sn) hesaplar ve fiyatı düşük gösterir. Önceki onay yeni üretimi kapsamaz. Toplu işte toplam fiyat ve adet.
2. **Önce en ucuz yolu öner**, pahalısını gerekçesiyle ikinci seçenek yap.
3. **Yeniden üretmeden önce düzelt** (Editing Room, `video_edit`, lipsync, relight, deflicker). En büyük kredi kaybı tekrar üretimdir. Kusurlu klipte "böyle kalsın / yeniden üret" fiyatıyla sorulur; bırakma seçeneği her zaman sunulur (yapımcı küçük kusurda çoğu kez "böyle kalsın" dedi). Yeniden üretim gerekiyorsa aynı istemi küçük değişiklikle tekrarlama: önce kök nedeni bul (çoğu kez ilk kare/kadraj). Yapımcı: "krediler hep para, ama sorunu çöz tam" (7 Ara 2026), "yine tekrara düşmeye başladık dikkat et" (8 Ara 2026).
4. **Hazır iş akışı varsa onu kullan:** `references/araclar.md` → 2. bölümdeki işlerde, kullanıcı komut yazmasa bile, önce `get_preset_instructions` ile ilgili `/komut`u yükle ve izle. Tüm liste için `get_preset_instructions` parametresiz çağrılır (liste değişir; tahmin etme).
5. **Modeli tahmin etme:** `models_explore` (list/search/get) ile parametreleri ve sınırları doğrula.
6. Galeri ve hazır ayar göz atmak (`get_presets`) üretim onayı değildir; `execute_preset` yalnızca açık istekle.
7. Her işin sonunda `balance` ile kalan krediyi söyle. Bitmiş işi kendin kontrol et (kare paftası); Türkçeyi kullanıcı dinler. Whisper dökümü yalnız ön elemedir: sessiz klipte cümle uydurdu, doğru sözü yanlış yazdı ("Ağacı da" → "anı da", 7–8 Ara 2026); son karar yapımcının kulağı.
8. Yapımcının kendi kısıtları (kullanmadığı platformlar, araçlar) varsa YAPIM.md'den okunur ve uygulanır.

## Bilinen fiyatlar (Aralık 2026 — yine de her seferinde sorgula)

| Model | Kredi |
|---|---|
| Seedance 2.5 | 480p 3/sn · 720p 7/sn · 1080p 16/sn (yüksek bitrate aynı fiyat) |
| Cinema Studio 4.0 | Seedance 2.5 ile aynı |
| Wan 3.0 | 720p ≈1,5/sn |
| Veo 3.1 | 8 sn ≈32 |
| GPT Image 2.6 (düşük kalite) | ≈1 |
| Seed Audio kısa replik | ≈0,3 |

Kullanıcı kararları: taslak modu (`draft`) kullanılmaz. Sınırsız (unlim) hak şu an yok; geri gelirse tek iş sınırı ve saatlerce sıra olur → yalnızca acele olmayan uzun (20–30 sn) klipler. Kredili üretim akşam (Türkiye 19–24) yavaşlayabilir; mümkünse sabah gönder.


## Profesyonel üretim zinciri (film, dizi bölümü, reklam)

1. **Hazırlık:** karakter sayfaları → Elements → sabit sesler → mekanlar → proje klasörü.
2. **İlk kareler:** her sahnenin ilk karesini görselle üret (ucuz), kullanıcı onaylasın.
3. **Video:** sahneye uygun model; 480p, yüksek bitrate, 8–10 sn; bağlanan sahnelerde `end_image`.
4. **Düzeltme:** `references/araclar.md` → 6. bölüm.
5. **Ses:** `/video-sound-design`, ElevenLabs Music, gerekirse `/video-redub`.
6. **Kurgu:** `/video-montage`, Editing Room ya da DaVinci Resolve (ücretsiz).
7. **Renk:** `/color-grade` ile tüm bölümü tek görünüme eşitle.
8. **Bitiş:** deflicker → büyütme → Reframe → `/creator-dub` (başka diller) → `/thumbnail-generation` → `/captions` gerekiyorsa.

## Kullanıcının projelerine göre ilk bakılacaklar
- Çocuk animasyon dizisi: Seedance 2.5, `/short-drama` (deneme), Elements, `create_voice`, `/color-grade`, `/creator-dub` (Arapça/İngilizce).
- Gerçekçi kısa film: Cinema Studio 4.0, Soul Cast/Location, `-hf` ışık komutları, `/video-sound-design`, `/color-grade`.
- Fantastik roman/manga: `/manga-engine`, `/monsters`, `/character-sheet`.
- Çocuk eğitim içeriği: `/faceless-pastel-flat-2d`, `/faceless-hand-drawn`, `/faceless-paper-diorama`.
- YouTube yayın markası: `/thumbnail-generation`, `/captions`, `/creator-dub`, Katana kurgu hazırları, logo animasyonu.
- Yerel gıda markası: `/product-photoshoot`, `/brand-asset-creation`, `/ugc-video`, `/ads-studio`.
- Yardım topluluğu: `/brand-asset-creation`, `/faceless-video`, afiş modelleri.

## Önerme alışkanlığı
Her işte, kullanıcının sormadığı ama işi belirgin iyileştirecek **en fazla 2 aracı** fiyatıyla kısaca öner (ör. "Bu klipte titreme var, Deflicker ile ~X kredi"). Liste yapma; bağlama uygun olanı söyle. Kısa, net Türkçe; teknik terimi bir kez açıkla.

## Yapma
- Onaysız kredi harcama, yayınlama, abonelik/kredi satın alma.
- Fiyatı süresiz sorgulayıp düşük rakam söyleme.
- Gerçek kişi ya da telifli karakter taklidi.
- Aracın varlığını ya da fiyatını tahmin etme; doğrula.

## Tek seferde tutma — üretimden önce son liste

Kredinin çoğu ikinci ve üçüncü denemelere gidiyor. Aşağıdaki maddeler 84 kayıtlı hatanın özüdür (parantezde katalog bölümü). 3. turda her maddeyi "bu klipte var mı?" diye sor.

1. **İlk kare her zaman `start_image`** ve son onaylı kareyle yan yana karşılaştırılmış. Kişiler kadraj yüksekliğinin ~2/3'ünü doldurur; konuşan herkes ilk karede sıkı kadrajda. Kişisiz kareden açılan klip konuşmayı sıkıştırır (A).
2. **Referansta ne varsa çıkar:** fazladan poz, nesne, yanlış boy ya da desen taşıyan görsel verilmez; önce kırpılır veya düzeltilir. Yakın planda bakış ve saç referansın yönüne uyar, isteme değil (B).
3. **Her eylemin sahibi tek kişi:** her aşamada bir kişi hareket eder, eylemde ad + görünüş yazılır ("only X ever holds Y"). Yürüyüşte yüz/sırt yönü, yol ve varış yazılır. Bitişte herkesin yeri birbirine göre yazılır (C).
4. **Kesmeyle gelen plan önceki planın bitişinden türetilir:** kişi yeri, arka plan, ışık. Başlangıç açısına dönen plan başlangıç durumunu geri getirir (A, C).
5. **Nesne:** sayısı önemliyse ilk karede görünür ve "only one / exactly N" yazılır. El değiştirecekse ilk karede kol mesafesinde olur. Gösterilecekse beden de çevrilir. Küçük nesne yakın planda gösterilir. Gizliyse istemin başında "at the start X is not visible" yazılır. Benzetme kelimesi ("like a mask") nesneye dönüşür, yazılmaz (D).
6. **Replik:** kayıtlı ses varsa her biri kendi @Audio'su ve kendi planında; dosya en az 2 sn. Replik kelimesi parantez dışında tekrar edilmez, yoksa altyazı ve fazladan söz çıkar. Konuşma varken efekt "very light" (E).
7. **Müzik referansı verilmez** (telif reddi). Gülme ve kıkırdama sözcükleri ses uydurur (E).
8. **Süzgeç:** çocuk, hayvan, oturma ve dokunma sahnelerinde beden ayrıntısı yerine tek sade cümle yazılır; ağız, göğüs, "sad / battered" gibi sert sıfatlar yazılmaz. Yumuşatılan eylem başka jeste dönmesin diye sonucu yazılır (F).
9. **Plan dili:** en az 2–3 plan ve farklı açı (`references/cekim-bicimi.md`). Önemli eylem kendi planında, başından sonuna yazılır. Her jestin bitişi yazılır (G).
10. **Desenli giysi yakın plana girecekse** desen olumlu ve eksiksiz tarif edilir; yıldız riski varsa düz bantlı görsel verilir (H).
11. **Fiyat:** plan süresi = replik kelimesi / 1,5 + hareket süresi. Tahmin, istem yazıldıktan sonra yeniden hesaplanır (I).

Son katalog numarası: **84**. Yeni hata bir maddeye sığmıyorsa bu listeye de tek satır ekle.

## Dosyalar
- `references/hata-katalogu.md`: 84 hata, 9 bölümde (A ilk kare · B referans · C hareket · D nesne · E ses · F süzgeç · G plan · H desen · I fiyat). 3. turda yalnız ilgili bölümler açılır.
- `references/araclar.md`: video ve görsel modelleri, hazır iş akışları (`/komut`), ses, Elements, düzeltme araçları, çözünürlük. Seçenek tablosunu hazırlarken açılır.
- `references/cekim-bicimi.md`: kısa planlar, üç açı, geçişler, anime ölçümleri ve üretim kayıtları. Hikâye anlatan her klipte istemden önce ilk bölümü açılır.
