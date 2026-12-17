# Seedance 2.5 — kilitler ve ek teknikler

**Kaynak:** Higgsfield ekibinin Ağustos 2026'da yayımladığı resmî Seedance 2.5 istem kılavuzu (on kategori, her biri birkaç üretimle denenmiş) ve 110 dakikalık bir Seedance filminin açıklanan yapım yöntemi. OpenMontage deposundaki özetten (AGPL) okundu, 17 Ara 2026'da kendi sözümüzle yazıldı. Asıl kaynaklar: https://higgsfield.ai/blog/seedance-2-5-prompting-guide , https://higgsfield.ai/original-series/cully-hill-boys/full-film

**Öncelik:** Ana kalıp (`SKILL.md` → 3. adım) ve Örnek Dizi'da denenmiş kalıp (yapımın klip becerisi) esastır. Buradakiler, bir klipte belirli bir kayma riski varsa eklenen araçlardır; her isteme hepsini doldurma. İstemin karmaşıklığı, kayabilecek şey kadar olur: insan yoksa neredeyse hiç kilit gerekmez.

## 1. İstemin iskeleti
- En üstte **tek görsel kural** (stil, ışık, görünmeyecekler), en altta **tek ses kuralı**, arası planlara bölünmüş. Bizim kalıp zaten böyle: `Audio:` başta, 【Maintain Consistency】 sonda.
- Birden çok açılı her işte **plan plan döküm**, tek paragraf sahne tarifinden daha iyi tutuyor. Belirsiz geçiş, dizinin dağılmasının en sık nedeni: her planın ölçeği ve kadrajı yazılır.
- **Mekân kişilerden ayrı yazılır.** Belirsiz mekân, çok planlı sahnede planlar arası kaymanın bir numaralı nedeni. Sabit eşyalar ve yerleri bir kez, kişilerden önce.
- Hiç görmemiş biri istemden sahneyi kafasında kuramıyorsa, model de kuramaz.

## 2. Kilitler (gerektiğinde 【Maintain Consistency】 içine adlı satır olarak)
Kilitler sona eklenen bir "no ..." listesi değildir; neyin **korunduğunu** olumlu cümleyle söyleyen adlı satırlardır.

| Kilit | Ne zaman | Örnek |
|---|---|---|
| Sayı kilidi | Fazladan kişi/çocuk/hayvan riski | `Exactly three children in the whole clip, never four; no background double, no reflection showing an extra copy.` |
| Ekran yönü kilidi | Karşılıklı konuşma, ters açı, kovalamaca | `Ela is always on screen-left and Can on screen-right; when the camera reverses they never swap sides.` |
| Konum yüzdeyle | Kişiler yer değiştiriyorsa | `Ela at about 30% of frame width, Can at about 65%.` |
| Durgunluk kilidi | Bir şeyin olmaması gerekiyorsa | `Nobody stands up; the kite stays on the table; no hand leaves the railing.` |
| Olumlu kilitler | Kapanış | Planlar boyunca neyin aynı kaldığının olumlu özeti |
| Özgünlük kilidi | Reklam ve yeni karakter | `A wholly original, invented face; no logos, no readable text, no recognisable melody.` |

## 3. Devamlılık teknikleri
- **Durum yalnız ilerler, geri dönmez.** Islaklık artar, kurabiye küçülür (bütün → ısırılmış → yarım → bitti), yırtılan uçurtma yırtık kalır, kirlenen kıyafet temizlenmez. Bu ilerleme plan plan yazılır; yazılmazsa model bir sonraki kesimde karakteri "temizler". (Örnek Dizi 10 Ara dersi: bitmiş uçurtma, ip gelmeden önce görünmüştü.)
- **Tekrarlanan eylemin tek dili.** Bir eylem tekrar ediyorsa tek bir yapılış biçimi tanımlanır, ötekiler kapatılır. Yavaş çekim yalnız adı ve saniyesi verilen anlarda.
- **Ortam sesi olay listesi.** Rüzgâr, kuş, uçurtma pırpırı gibi sesler doku diye değil, saniyeli olay listesi diye yazılır, düzensiz aralıklarla. (Bizim kural: seste "su, dalga, yankı" kelimesi yine yok.)
- **Yasaklamak yerine yerine koy.** "No X" tek başına zayıf; yerine ne olacağı yazılır. Örn. savaş yok kuralında "no smoke" yerine "clear sky with a few small white clouds".
- **Görsel hile kuralla tarif edilir, sıfatla değil.** Bir efekt varsa nasıl çalıştığı yazılır: nereden başlar, hangi hızla yayılır, neyi değiştirir, kalır mı. Model kuralı her planda aynı uygular; sıfatı her planda yeniden uydurur.
- **Duygu, görünen nedeniyle yazılır.** "Üzgün" değil "omuzlar düşük, boş sandalyeye bakıyor"; "heyecanlı" değil "parmak uçlarında zıplıyor, iki eliyle gösteriyor".

## 4. Referans görseller
- **Tutarlı kalması gereken her öğeye bir referans** (bir yüz, bir nesne, bir mekân, bir stil). Kalabalık referans seti, seçilmiş küçük bir setten daha kötü sonuç veriyor.
- **Karakter kâğıdı: yüz yalnız bir levhada.** Tam boy önden ve arkadan levhalarda yüz olmaz; yüz, yakın 3/4 levhada iki halde durur: gülümseyen ve nötr. Neden: geniş planda yüz küçük ve bulanıktır, model o bulanıklığı kopyalar; gülen hali yoksa diş uydurur. (Örnek Dizi katalog 82'de "saç görseli only for hair + ayrı yüz görseli" tutmuştu; aynı mantık.)
- **Her durum ayrı referans:** temiz kıyafet, ıslak kıyafet, yırtık kıyafet ayrı görseller; istemde tarif etmekten ucuz.
- **On kuralı:** Yeni bir karakter ya da nesne görselini kabul etmeden önce farklı poz ve ışıkta (ucuz görsel modeliyle) on kez üret; onunda da tanınıyorsa kabul et. Kredi harcar: fiyat ve onay.
- **Yeni mekân:** önden düz bir resim yerine boş mekânın kamera yavaşça gezinen kısa videosu üretilir, öteki açılar ondan alınır. Resim bir duvar verir, gezinti geometri verir. Kredi harcar: onay.

## 5. Ses
- Karakterin **ses tarifi bir kez yazılır ve her klipte kelimesi kelimesine aynı yapıştırılır.** Kelime değişirse ses oynar.
- Aksan, kişinin nereli olduğuyla değil ağzın ne yaptığıyla anlatılır.
- Ses ve müzik aynı referans dosyasında olmaz.
- **Şarkı:** model şarkıyı kendisi tutturamaz. Parça önceden kaydedilir, ~12 sn'lik dosyalara bölünür, istemde rolü açıkça yazılır: `THE TRACK THEY ARE PERFORMING`. ("audio guide, for sync only" işe yaramıyor.)

## 6. Modelin zorlandığı yerler
- **Çok kişili sahne** en zor kategori: kişi sayısı arttıkça her yüze daha çok referans gerekir; üçüncü dördüncü kesimde yüzler sıradanlaşır.
- **Sürekli beden teması** (kavga, sarılma, iki bedenin sürekli değmesi): telefonla çekilmiş bir hareket videosu hareket referansı olarak verilir; yirmi denemeden ucuzdur.

## 7. Düzeltme ve zincirleme
- **Tek yanlış öğe için yeniden üretme, düzenle** (Higgsfield Seedance `video_edit`): `Around the 2-second mark, change only [X] from [before] to [after]. Keep the characters, movement, camera, lighting, composition and timing unchanged.`
- 30 sn'yi aşan devam: önceki klibi uzat ya da video referansı olarak ver ve ne olacağını yaz. Tek kısa istemden "uzun video" diken satıcı seçenekleri kullanılmaz.
- **Bilgi:** 110 dakikalık Seedance filmi başlangıç karesini hiç kullanmadı; devamlılığı referanslarla taşıdı, çünkü önceki klibin son karesi kendi kaymasını taşıyor. Örnek Dizi'nın ilk kare yöntemi denendi ve tutuyor; bu bilgi yalnız zincirleme kayma görülürse hatırlanır. Onarılmış bir kareyi başlangıç karesi yapmak tek noktalı düzeltmedir, devamlılık yöntemi değildir.

## 8. Deneme disiplini
- Varlıklar (karakter, mekân, ses) üretimden önce kilitlenir. Modelin hafızası yok: her seferinde her şey yeniden tarif edilir.
- **Her denemede tek değişiklik**; yoksa neyin düzelttiği bilinmez.
- **10–15 başarısız denemeden sonra kelimeleri değil sahneyi değiştir:** böl ya da sadeleştir.
- En düşük çözünürlükte ara, yalnız tutanı büyüt.
- Sürüm günlüğü: sürüm, ne değişti, sonuç.
- **Tek kareye değil bütün klibe bak.** İyi bir kare, 9. saniyede dağılan bir üretimden de çıkabilir.
- Kesmeler hareketin üstüne düşer, duran pozun üstüne değil.

## 9. 2D anime grameri ve çok kişili sahne (17 Ara 2026 eki)
Kaynak: GitHub'daki MIT lisanslı iki Seedance becerisi ([Emily2040/seedance-2.0](https://github.com/Emily2040/seedance-2.0) → `references/2d-anime-grammar.md`, `failure-atlas.md`; [manju-laoli-skill](https://github.com/lixiaoxiao9888-create/manju-laoli-skill) → `blocking-direction.md`, `style-prefix-blocks.md`). Fikir alındı, metin kopyalanmadı. **Örnek Dizi'da henüz denenmedi:** ilk kullanımda sonucu `KLİP LİSTESİ.md`'ye yaz; tutmayanı buradan sil. Ana kalıp ve Örnek Dizi'da denenmiş kalıp yine önceliklidir.

**Gerçekçiliğe kaymaya karşı**
- 2D istemde **lens ve fotoğraf kelimesi yok:** lens, mm, bokeh, depth of field, shallow focus, focal length, kamera gövdesi/marka, "cinematic photography", "film grain". Bu kelimeler görüntüyü canlı çekime çeker. Plan ölçeği ve kamera hareketi (wide, close-up, push in, pan, fixed camera) serbesttir.
- Kamera, çizimin üstünde kayan masa kamerası gibi tarif edilir: boyalı arka plan üzerinde kaydırma (pan across the painted background), duran yüze yavaş yaklaşma. Gerçek kamera gibi "dolly/handheld" gerekmedikçe yazılmaz.
- Işık çizilmiş gibi yazılır: `hard two-tone cel shadow`, `flat painted sky` (gerçek ışık fiziği değil).
- **Stil cümlesi her klipte kelimesi kelimesine aynı.** Örnek Dizi'da bu 【Generation Goal】 içindeki sabit cümledir; klipten klibe eş anlamlı kelimeyle oynanmaz, yalnız `<ışık>` kısmı değişir. Değişen kelime planlar arası stil titremesi yapar.
- Yasak listesi en sona, kısa ve tetikleyen kelimeyi değiştirerek: "no" cümlesine güvenme, gerçekçiliğe çeken kelimeyi hiç yazma.

**Donukluğa ve süzülmeye karşı** (denenecek)
- Karakter hareketi için `animated on twos`; tek gösteri anı için `on ones`.
- Hareket patlamaları ile duran anlar dönüşümlü; duran arka plan bilinçliyse yazılır (`the background is a held painting while ...`).
- Hızlı harekette hız çizgisi ve smear; saç ve kumaş gövde durduktan sonra kısa bir süre daha sallanır (`hair and scarf settle a moment after she stops`).
- **Hızlı aksiyonda yüzü korumak:** hız yüze değil çizgilere ve kayan arka plana verilir, ardından duran bir kareye kesilir.

**Çok kişili sahnede kaosa ve yer değiştirmeye karşı**
- **Tek ana aksiyon.** Planda büyük hareketi tek karakter yapar; ötekiler küçük tepki (baş çevirme, yarım adım, göz kırpma), arka plan döngüsel iş. Model adı geçen her karaktere tam hareket çizer; herkes hareket edince kare dağılır ya da donar. (Sayı kilidiyle birlikte kullanılır.)
- **Konum sabit bir nesneye bağlanır.** Her karakter için tek satır: `Ela stands screen-left, her back to the blue door, turned 45° to the right.` Sabit nesneye bağlanmayan konum en çok kayan konumdur. Yüzde konum (2. bölüm) bununla birlikte kullanılabilir. Kat planı ya da ASCII çizim **isteme girmez**; model onu yanlış okur. Kat planı gerekiyorsa iç notta kalır.
- Eksen çizgisi (180° kuralı) ekran yönü kilidiyle birlikte yazılır: kamera hep aynı tarafta kalır.
- **Plan sonunda kilit satırı:** her plan, ışık + kimlik + konumlar + kameranın hangi tarafta olduğunu yeniden söyleyen tek satırla biter. Model, tekrar yazılmayan hiçbir şeyi kesimden sonra korumaz. (Örnek Dizi'da bu, 【Maintain Consistency】 içinde plan plan yazılır.)

**Eşya defteri**
- El değiştiren ya da durumu önemli olan her eşya için iç notta: kim tutuyor, hangi el, durumu ne (uçurtma, makara, tencere, oyuncak tavşan). İstemde her planda bu yazılır.
- Kesimde el değişimi en gizli devamlılık hatasıdır: el değişecekse ekranda bir hareketle gösterilir (`she passes the spool to her left hand`).

**Kaza bitiş noktası olmaz**
- İstemin sonucu istemsiz bir olay olmamalı (kayma, düşme, dökülme, ipin kopması). Model bunu kasıtlı bir hareket gibi oynar. Kaza gerekiyorsa nedeni ve hareketi kendi planında yazılır (bkz. yapımın klip becerisi "Eylemin kendisi ayrı plan") ya da sonuç bir sonraki planın başlangıç durumu olarak verilir.

**Referans görselin tek görevi**
- Her görselin tek görevi yazılır (kimlik / ilk kare / mekân / stil / nesne). Aynı boyutta iki görsel yarışıyorsa hangisinin geçerli olduğu söylenir; görevi kalmayan görsel yüklenmez.

**Denetime (moderasyon) takılırsa**
- Zararsız bir sahne reddedilirse dram korunur, tetikleyen kelimeler değiştirilir: weapon, gun, injury, wound, blood, police, hospital, child in danger gibi. Örn. "soldiers block the road" yerine "two uniformed men stand at a closed gate". Bu yalnız red gelince yapılır; senaryo ve replik değişmez (replikler senaryodaki gibi kuralı geçerli).

**Çok kişili pahalı klipten önce plan tablosu**
- Üç ve daha fazla kişili ya da çok açılı klipte, fiyat sorulmadan önce şu tablo iç notta doldurulur ve istem satırları ondan yazılır: Plan | Kamera | Kadrajda kim | Bakış | Aksiyon (tek ana) | Işık | Son kare.
