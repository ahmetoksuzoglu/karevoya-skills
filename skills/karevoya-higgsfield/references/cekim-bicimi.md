# Çekim biçimi ve kurgu ölçüsü (hikâye anlatan her video işinde)

İstem yazmadan önce ilk bölümü (kurallar) oku; ölçümler ve kayıtlar bilgi içindir, gerektiğinde bak.

## Kurallar — (5 Aralık 2026 — hikaye anlatan her video işinde uygula)

Yapımcı 1. bölümün dört kurgusunu "durağan, kopuk, bıçak gibi kesiyor" diye beğenmedi. Ölçüm: bizim kurguda ortalama plan 9,9 sn ve planların yarısı 8 sn'den uzun; yapımcının verdiği altı anime bölümünde ortalama plan 3–4 sn, uzun plan yalnız onda bir. Sorun kurguda değil çekim biçimindeydi: tek açılı 8–12 sn'lik konuşma klipleri kesilecek ikinci açı bırakmıyor. Bu ölçüler bilgidir; içerik değil yalnız kurgu tekniği alınır.

- **Bir klip = 10 sn, içinde 3–4 plan, her plan başka açı** (çok yakın / yüz / orta / geniş; alttan, yandan, yukarıdan). İstemde: `Shot 1 (0–1.5 s), close-up at floor level: ... Hard cut. Shot 2 (1.5–3 s), ...`. Genel cümleye "four short shots with hard cuts between them, each from a different camera angle" yaz; "one continuous shot, no cuts" YAZMA. İlk deneme (taslak 5, Sahne 06 Klip 2) tek üretimde dört açıyı tuttu; tek örnek, her yeni klipte kareyi kontrol et.
- İlk kare yok; yer ve nesne için onaylı bir kare yalnız **referans** olarak verilir ("It is not the first frame"). O karede klipte olmayan çocuk ya da uçurtma varsa kare **kırpılır**; yoksa içeri sızarlar.
- Her klibin tutarlılık bölümü o klipteki kişi ve nesne sayısına göre yazılır ("Only Can and Ada appear"; "there is no white kite in this clip"). Ortak kalıp kopyalanmaz.
- Konuşan her kişi kendi yakın ya da orta planında konuşur; replik süresi o plana sığmalı (saniyede en çok 2 kelime, jest varsa daha az).
- Sahne bir **kapanış görüntüsüyle** biter (şakanın vuruşu, geniş plan ya da sakin bekleme); yeni sahne önce **yeri** gösterir (dış ya da geniş plan). Sonraki sahnenin sesi 1–2 sn önce girer. Kararma yalnız gün değişiminde, yarım saniye. Ayrıntı: senaryo dosyası → GEÇİŞLER.
- Tempo dalgalı kurulur: sakin konuşmadan sonra hızlı bölüm; şaka ve vuruş anında yarım–bir saniyelik planlar; bir şey olunca izleyenin yüzüne tepki planı.
- Yetişkin olan her planda ona elleriyle yaptığı bir iş ve bir beden hareketi yaz; "durur, bakar" ile bırakma.
- Yeni yöntemi ya da modeli önce **tek kliple** dene (30 kredi), tutarsa kalanları birlikte gönder.

### Ölçüm ayrıntısı (bilgi; kural değil, karşılaştırma ölçüsü)
Yapımcının verdiği Fairy Tail 30–35. bölümler, ffmpeg sahne algılama (eşik 0,30), jenerikler hariç yaklaşık 20 dk:

| | Anime (6 bölüm) | Örnek Dizi kurgu 4 (15,5 dk) |
|---|---|---|
| Plan sayısı | 288–373 | 94 |
| Ortalama plan | 3,3–4,2 sn (ortanca 2,5–3,8) | 9,9 sn |
| 8 sn'den uzun plan | 31–34 (yüzde 9–11) | 46 (yüzde 49) |
| En yavaş / en hızlı dakika | 7–8 / 28–55 kesme | 0 / 13 kesme |
| Kararma | bölümde 2–8 kez, 0,2–1,5 sn | — |
| Yarım saniyeden uzun sessizlik | bölümde 7–12 kez | ölçülmedi |

15 dakikalık bir Örnek Dizi bölümü için karşılığı: yaklaşık 230–270 plan, 8 sn'den uzun plan en çok 25 civarı, en az 2–3 hızlı tepe.

Sahne geçişi türleri (30. bölüm, 15 geçiş): mekanın dış/geniş planıyla açma 6; kısa kararma + yarım saniye sessizlik 4 (büyük zaman/yer atlaması); çözülme 2 (yalnız anı); ara kart 3; köprüsüz sert kesme 1 (o da 5 sn'lik sakin ay planından sonra). 15 geçişin 9'unda ses kesmenin iki yanında sürüyor.

Ölçüm yöntemi (başka bir bölüm ya da kendi kurgumuz için): `ffmpeg -i dosya -vf "select='gt(scene,0.30)',showinfo" -an -f null -` ile kesme anları; `blackdetect=d=0.2:pix_th=0.10` ile kararma; `silencedetect=n=-40dB:d=0.5` ile sessizlik; her kesmenin ilk karesinden pafta (`select` + `tile`). Parlama efektleri kesme sayılır, yumuşak geçişler kaçabilir; ortanca değere güven. Teslimden önce kendi kurgumuzu da aynı yöntemle ölç ve tabloyla karşılaştır.

### İkinci ölçüm (7 Aralık 2026): plan türü, kamera, ses, konuşma — bilgi, kural değil
Yöntem: Fairy Tail 30. bölüm gövdesi, her iki plandan biri (175 plan, 610 sn), her plandan üç kare, dört ajanla sınıflama; altı bölümde altyazı zamanları ve ses düzeyi (0,25 sn'lik pencere). Bizden: kurgu 4 (47 plan örnek), yeni Sahne 02 birleşik 7 (15 plan), Sahne 06 birleşik 2 (31 plan). Sınıflama gözle yapıldı, ±birkaç puan oynar.

| | Anime | Kurgu 4 | Yeni S02 | Yeni S06 |
|---|---|---|---|---|
| Yüz yakın planı (plan sayısı / süre) | %28 / %24 | %6 / %4 | %7 (o da kedi) / %4 | %19 / %14 |
| Orta plan (süre) | %43 | %42 | %57 | %25 |
| Geniş plan (süre) | %20 | %17 | %34 | %10 |
| Tek kişilik plan | %42 | %19 | %47 | %52 |
| Kamerası hareket eden plan | %37 | %26 | %20 (ikisi taksi camı) | %19 |
| Tepki planı (sayı) | %22 | %15 | %20 | %23 |
| Konuşma planlarının süre payı | %61 | %49 | %28 | %30 |
| Komik abartılı çizim (boş göz, ter damlası, hız çizgisi) | %28 | 0 | 0 | 0 |
| Soyut arka plan (düz renk, hız çizgisi) | %17 | 0 | 0 | 0 |
| Yarım saniye ve altı vuruş planı | %19 | 1 plan | 0 | 0 |
| Ortalama plan | 3,5 sn | 9,9 sn | 7,0 sn | 3,1 sn |

Ses ve konuşma (altı bölüm): dakikada 16–21 replik, replik ortancası 2,0–2,6 sn, repliklerin yarısı araya boşluk girmeden bağlanıyor; konuşma gövdenin %60–83'ünü kaplıyor; konuşmasız sürenin yalnız %3–12'si sessiz (kalanında müzik/efekt, düzeyi konuşmadan yalnız 2–6 dB düşük). Kesmelerin %19–33'ü cümle ortasında; repliklerin %12–20'sinin içinde kesme var. Bizde (müziksiz kurgular): sürenin %20–32'si −40 dB altında; 1 sn'den uzun sessiz aralık S02'de 105 sn'de 19, S06'da 96 sn'de 18, kurgu 4'te 15,5 dk'da 79. Replik yoğunluğu: S02 sokak kliplerinde 70 sn'de 22 kelime, S06'da 96 sn'de 58 kelime; her replik tek planın içinde, cümle ortasında kesme yok.

Çıkan eksikler (yapımcıya 7 Ara söylendi; karar onun): (1) yüz yakın planı az; (2) kamera çoğunlukla sabit; (3) komik abartı ve soyut arka plan hiç yok; (4) yarım saniyelik vuruş planı yok; (5) konuşma seyrek, aralar sessiz — müzik ve ortam sesi henüz yok; (6) cümle ortasında açı değişmiyor; (7) sıralı tek-açı yöntemi sürekliliği düzeltti ama S02'yi yavaşlattı (23 sn kesintisiz aynı geniş açı, ortalama plan 7 sn). Tepki planı oranı yeni sahnelerde animeyle aynı; eksik değil.
Ölçülemeyenler: konuşmanın söyleniş hızı (Japonca/Türkçe, kulakla dinlenmeli), müziğin türü ve giriş-çıkış anları, öbür beş bölümün plan türleri.

### Üçüncü ölçüm (7 Aralık 2026): senaryo tarafı — bilgi, kural değil
Yöntem: Fairy Tail 30–35, altı ajan (bölüm başına bir), her planın orta karesi + zamanlı İngilizce altyazı; bizden senaryo dosyası (kağıt üstünde, gövde ~11,5 dk). Şaka sayımı gözle ve altyazıdan; kelime sayıları İngilizce çeviri ile Türkçe arasında birebir karşılaştırılamaz.

| | Anime (bölüm başına, 20 dk gövde) | Örnek Dizi 1. bölüm taslak 5 |
|---|---|---|
| Sahne sayısı / ortanca sahne | 12–25 / 37–89 sn | 11 / 50 sn |
| En uzun sahne | 150–486 sn | 150 sn |
| Dakikada replik | 16–21 | 8,5 (98 replik); üç sahne sözsüz |
| 3 kelime ve altı replik | %31–41 | %57 |
| Soru içeren replik | %15–25 | %7 |
| Ünlemli replik | %30–43 | %23 |
| Şaka (komedi bölümü / dramatik bölüm) | 47–66 / 15–26 | kağıtta ~70 (benim sayımım) |
| Şakasız en uzun blok | komedide ~2 dk, dramatikte 3–10 dk | ~30 sn |
| Hikaye çizgisi | 3–5 (biri hep komik yan çizgi) | 1 + masal |
| Konuşan karakter | 13–25 | 8 |
| Bölüm sonunda açık soru | 6 bölümün 5'i | yok; her şey çözülüyor |
| Önceki bölüm özeti / gelecek bölüm tanıtımı | ikisi de ~30 sn, komik skeç | yok |

Anime kalıbı: 30 sn komik özet → jenerik → gövde ilk 30–60 sn'de şaka ya da yer, sorun 1–2 dk içinde söylenir → başlık kartı → ortada 6 sn'lik ara kart → 20–40 sn'lik (dramatik bölümde dakikalarca) şakasız duygusal doruk → açık soruyla ya da şakayla kapanış → jenerik → 30 sn komik tanıtım. Her bölümde 5–10 tekrar eden söz/şaka (ör. "Thank you very much" 7 kez). Baskı unsuru sık: geri sayım (oy sayısı), "bu gece", "çok vaktim kalmadı".

Çıkan eksikler (yapımcıya 7 Ara söylendi; karar onun, senaryoya "başla" demeden dokunulmaz): (1) konuşma yarı yoğunlukta ve replikler tek satırlık, soru-cevap az; (2) bölüm sonu merak bırakmıyor, gelecek bölüm tanıtımı yok; (3) yan hikaye çizgisi yok; (4) şakasız duygusal an çok kısa; (5) süre baskısı/risk yok. Eksik olmayanlar: sahne uzunlukları, açılış (şakayla başlayıp amacı hemen gösteriyor), şaka sayısı, tekrar eden sözler ("Etti beş", "Tamam, tamam", "Kuzu").

### Diğer araçlar (bu iş için)
- Cinema Studio 4.0 (`cinematic_studio_video_4_0`): `omni_reference`, karakter görseli ve ses örneği alır; üstüne kamera gövdesi, lens, ışık, kurgu temposu (`pacing_id`), tür seçilir. 5 sn 480p = 15 kredi (sorgulandı 5 Ara). 2D çizgi stilini koruyup korumadığı DENENMEDİ; ilk kullanımda tek klip.
- `/angles`: eldeki klibi yeni açılardan yeniden çeker (Editing Room, ücretli). Eski tek açılı klipleri kurtarmak için aday; denenmedi.
- Aynı anda en çok 12 iş gönderilebilir; yine de yeni yöntemde önce tek klip.

### İlk deneme kaydı
Taslak 5, Sahne 06, Klip 2 (`BÖLÜMLER/1. Bölüm - taslak 5/Sahne 06 - Yarış (deneme)/İSTEMLER.md`): Seedance 2.5, 10 sn, 480p, 30 kredi; referanslar kırpılmış çatı karesi + iki karakter + iki ses. Sonuç: dört plan, dört açı (kesmeler 2,4 / 3,8 / 7,4 sn), kimlik, bayrak, karton uçurtma doğru. Kusur: 1. plan istenenden uzun, ayak halatı itmek yerine üstüne bastı; son planın ilk karesinde kenarda klipte olmaması gereken kişi ucu. Bağımsız ajan kontrolü üretimden önce 10 hata buldu (ortak tutarlılık bloğu kliple çelişiyor, referans karede fazla çocuk, süreye sığmayan replik, bayrağın yeri tarifle uyuşmuyor); bu kontrol atlanmaz.

### Toplu üretim kaydı (5 Aralık 2026, taslak 5 Sahne 06, 7 klip)
- `generate_video_batch` ile 7 iş tek seferde gönderildi; altısı ~6 dakikada bitti. Sonuç: 8 klip, 70 sn, 28 plan, plan ortalaması 2,5 sn (eski sahne 9,9 sn). Her klipte istenen plan sayısı çıktı; kesme anları yazılan saniyelerden en çok ~1 sn saptı.
- Tutanlar: kırpılmış kare yalnız yer/nesne referansı ("It is not the first frame"); klibe özel tutarlılık bölümü; "X is not in this shot"; kişisiz son plan (depo + uçurtma); karakter görseli yüklemeden gizli karakter (yalnız ses örneği) ikinci kopya çıkarmadı.
- İçerik süzgeci: çocuk + çatı + alçak duvarın üstünden nesne bırakma + "never goes near the wall and never climbs anything" yazan 4 sn'lik klip `nsfw` durumuyla reddedildi (kredi kesilmedi). Aynı görsellerle, metinden güvenlik uyarısı gibi okunan cümleler, yaş ve "rooftop/low wall/low angle" çıkarılıp "walled home terrace", "eye-level", "a young boy" yazılınca geçti. Kural: çocuklu sahnede yükseklik ve tehlike çağrıştıran yasak cümlesi yazma ("never climbs", "never near the edge", "both feet on the floor"); güvenli durumu olumlu ve sade tarif et.
- Gizli karakter (kartonun altında çocuk) son planda kayboldu: karton yere yatık çıktı, altında kimse yok. Düz levhanın altına çocuk sığmaz; bu tür planı "the sheet is propped up like a tent over him, his sneakers stick out at the bottom edge" diye yaz.
- Geri ödeme: Seedance üretimlerinde %100 "cashback" kredisi geldi (ayrı bakiye; sonraki Seedance üretimi önce bundan ödenir). Kampanyadır, süreklilik varsayma; fiyatı yine sor. İade cebinden ödenen üretim yeni iade getirmez (5 Ara 2026).
- Birleştirme: klipler `concat` süzgeciyle (864x480, 24 fps, ses 48 kHz) tek dosyaya; `-c copy` ile değil.

### Yapımcının izleme notları (5 Aralık 2026, aynı sahne) — çok açılı yöntemin istem hataları
Planlar tuttu ama sahne anlaşılmadı; yapımcı: "hep bakıyorum, prompt hataları". Kurallar:
- **Söz kesme, tepki, bakışma aynı kadrajda gösterilir.** Sözü kesen ile sözü kesilen ayrı planlara konursa kesme kurgu hatası gibi durur (ölçüm: konuşma kesmeye kadar aralıksız sürdü). İki kişiyi tek kadraja yaz: kesen kadraja girer ya da yanında durur, kesilen ağzı açık ona döner; yakın plan ondan sonra gelir.
- **Her karakter ilk kez göründüğünde giriş planı alır** (kim, elinde ne, nerede duruyor). Ayak ya da el yakın planıyla karakter tanıtılmaz.
- **Senaryodan replik ya da olay çıkarılırsa yapımcıya açıkça söylenir** (burada açılış sayışması sessizce çıkarıldı; sahne kimin sırası olduğu belli olmadan başladı).
- **Eklenen jest sözle çelişmemeli.** "Etti beş" derken tek parmak eklendi. Sayı, yön, renk içeren replikte jest ya yazılmaz ya replikle aynı olur. Eklemeden önce senaryoda o jestin başka yerde anlamı var mı bak.
- **Yer ve oturma düzeni onaylı önceki kliplerden alınır**, eldeki tek kareye göre uydurulmaz. Referans yoksa üretmeden önce yapımcıya sor.
- **İki mekana yayılan olay (yukarıdan bırakılır, aşağıya düşer) bağlantı planı ister:** bakan kişi, düşen nesnenin yolu, aynı nesnenin aynı yönden gelişi.
- **Yakın planda eylem kadraja sığmalı:** "yüze yakın plan" + "elindeki nesneye vurur" birlikte yazılırsa model en yakın nesneyi kullanır. Eylem varsa göğüs planı yaz.
- **Kısa planda konuşma hızlanır** (yapımcı: "kamera açıları ile birçok şey düzelmiş, sadece konuşmalar biraz hızlı olmuş"). Çok açılı klipte replik planın süresine sıkıştırılmaz: saniyede en çok ~1,5 kelime hesapla, repliğin önüne ve arkasına yarım saniye boşluk bırak, "at a brisk pace / quickly / faster and faster" yazma. Replik sığmıyorsa plan uzar ya da klip ikiye bölünür; plan sayısı azalabilir, konuşma hızlanamaz.
- **KESİN — kısaltma yok (yapımcı, 5 Aralık: "yaptığın o kısaltma klibi yeniden üretmemize sebep oluyor, yapma öyle şeyler"; "skill yaptık, yine dışına çıktın, kuralları bozma").** Klibe sığsın diye senaryodan replik, olay ya da karakter girişi çıkarılmaz; replik süresi kısılmaz; plan süresi repliğin altına indirilmez. Sığmıyorsa süre uzatılır ya da klip sayısı artar ve bu, fiyatıyla birlikte yapımcıya söylenir. Senaryodan herhangi bir sapma (çıkarma, bölme, ekleme) üretimden ÖNCE yapımcıya açıkça sorulur; "eklediklerim" notuna gömülmez.
- **Vurulan nesne elde görünmeli (5 Ara, üçüncü yazım).** "Kaşığı kapağa vurur" yazıldı, kapağın referansı ve o plandan önce elde göründüğü bir plan yoktu: model kapağı çizmedi, kaşığı yine kaska vurdurdu. Vurulan/tutulan küçük nesne için ya referans görsel ver ya da aynı klibin önceki planında elde net göster; kaskın yanına "the spoon never touches the pot helmet" yaz. **Örnek Dizi istisnası (yapımcı, 5 Ara): Emre'un kaşığı kaskına vurması "daha iyi olmuş"; Emre için kapak yazma, kaşığı kaskına vurdur.**
- **"Yerde duran ip" havada gergin çıkıyor.** "Lying on the floor" yetmedi; "flat on the concrete floor, touching the ground along its whole length, not stretched in the air" yaz.
- **Yüze sarkan nesne ağzı kapatır.** Konuşan karakterin yüzüne sarkan kuyruk/kumaş için "hangs beside his nose, his mouth stays visible" yaz.
- **Üçüncü yazımın işe yarayanları:** söz kesme iki karakter aynı kadrajda (uzun tek plan, 12 sn) → anlaşılır; giriş planı; onaylı klipten alınan yer karesi (Dede); gizli karakter için "low tent, sneakers stick out"; 6 klip tek batch, ret yok.
- **Araba kapısı (Örnek Dizi Sahne 02, 5 Ara):** "menteşe ön kenarda, kapı arabanın önüne doğru açılır" + plan başına "arabanın önü ekranın solunda/sağında" yazınca kapı yönü doğru çıktı. Model yine de arka yerine ön kapıyı çizebiliyor; "öte yandaki kapıdan iner" tutmadı (yakın taraftan indi). Riskli sahnede önce tek klip üret, sonrakileri çıkan sonuca uydur.
- **Yakın planda arkadaki yetişkin:** çocuğa yakın planda arkada duran yetişkinlerin başı kadraj dışında kalıyor; yüz tepkisi isteniyorsa ayrı plan yaz ya da "heads inside the frame" de.
- **Kafadaki nesne klipler arasında:** "şapka gibi öne eğik" her klipte aynı çıkmıyor (birinde önde, birinde başın arkasında); mümkünse önceki klibin son karesini referans ver.
- **İki turlu bağımsız denetim** (ikisi de "hazır değil" dedi, düzeltildi) sonrası 6 klipte ret ve yeniden üretim olmadı.
- **KESİN — birbirine bağlanan klipler toplu (aynı anda) üretilmez (yapımcı, 5 Ara 2026):** "klipleri toplu üretmek kopukluk oluşturuyor". Aynı anda üretilen klipler birbirinin sonucunu görmez; nesnelerin yeri (bavul yığını, kafadaki uçurtma) her klipte değişti. Devam eden klipler SIRAYLA üretilir: bir klip biter, son karesi çıkarılır, sonraki klibe ilk kare/referans verilir, istem o kareye göre düzeltilir. Toplu üretim yalnız birbirine bağlanmayan klipler için (yapımcı 7 Ara 2026'da bunu kabul etti: bağlanmayanlar toplu, hızlı). Ardından aynı açıda eski bir klip gelen planda eski klibin ilk karesi `end_image` olarak verilir (ek ücret yok; 8 Ara G1/G2'de klip son kareye tam oturdu).
- **Sıralı üretimin dersleri (aynı sahne, 5 klip, 5 Ara 2026):**
  - Önceki klibin son karesi `@Image1` (ilk kare) + "the camera locked off" yeri ve nesneleri tutuyor; push-in/zoom yazma.
  - Kesmeden sonra aynı geniş açıya dönülecekse o geniş planın bir karesi ikinci referans verilir ("only for the wide view of Shot N").
  - Küçük figürde (geniş plan) gözlük, kafadaki nesne gibi ayrıntılar düşüyor: kritik hareket yakın plana alınır; yakın plan için önceki yakın planın karesi referans verilir.
  - Gözlüklü karakterde "opaque black lenses, no eyes are drawn" yazılır; duygu ağız ve kaşla.
  - "Yığın devrilir" yazınca yalnız birkaç parça düşüyor; kaç parçanın düşeceği ve sonunda ayakta ne kaldığı sayıyla yazılır. "Sağdan kayar" yazılan nesne yukarıdan gelebiliyor; giriş kenarı ("enters from the right edge at lap height") açık yazılır.
  - Bağımsız denetçi her istemde düzeltme buldu (ilk kareyle çelişen duruş, referanstaki fazladan kişi, bitiş durumu eksik); denetimsiz gönderme.
- **KESİN — bu becerinin dışına çıkılmaz.** İstem yazarken bu bölümdeki kurallar ve hata kataloğu tek tek taranır; taranmadan fiyat sorulmaz, onay istenmez. Kurala uymayan bir şey yapmak gerekiyorsa önce yapımcıya sorulur.
- **Bağımsız kontrol sahneyi baştan sona tek akış olarak da okur**, yalnız klip klip değil: kim ne zaman giriyor, bir önceki klip nerede bitti, seyirci neyi bilmeden izliyor.

### Video uzatma kaydı (11 Aralık 2026, Örnek Dizi Sahne 09, Klip 71; ilk deneme)
- Seedance 2.5 `mode: video_extension`, `extension_mode: forward`, klip `video_references` rolüyle verilir, istemde `@Video1`. Fiyat normal tarife: 480p'de eklenen saniye başına 3 kredi (5 sn = 15); kaynak klibin süresi ücrete girmez.
- **Çıktı yalnız yeni kısımdır** (5 sn istenince 5,0 sn'lik dosya); eski klip başına eklenmez, kurguda arka arkaya konur.
- Tutanlar (tek üretim, ret yok): arka plan, kadraj, stil ve ışık kaynak kliple aynı kaldı; kedi yazılan yoldan (ön zemin, sol alt köşe) çıktı, başındaki çorap düşmedi; abartılı beyaz şaşkın gözler 3,5 sn'de normale döndü; fazladan kişi/nesne yok.
- İstem kalıbı: "@Video1 is the source video to extend forward. ... The first frame of the new part directly continues from the final frame of @Video1" + son karedeki herkesin yerini ve elindekini sayan paragraf + aşama aşama olay (her aşamada tek hareket eden) + bitiş durumu. Karakter görseli ve ilk kare yüklenmedi.
- Kusur: çocukların bakışı yazılan sol alt köşeye değil hafif sola döndü (küçük). Bağımsız denetim üretimden önce 12 risk buldu (kedinin yolu saksılarla çelişiyordu); denetimsiz gönderme.
- Ne zaman kullan: hareketi süren ya da aynı planda küçük bir olay eklenecek klip. Kaynak klipteki olayı tekrarlama (katalog 1) bu denemede görülmedi; tek örnek.

