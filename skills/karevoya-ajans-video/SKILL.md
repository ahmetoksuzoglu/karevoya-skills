---
name: karevoya-ajans-video
description: "Ajans müşterileri için video işini planlar ve doğru üretim yoluna devreder: brif, 3 konsept, Türkçe senaryo ve seslendirme metni, storyboard ve plan listesi, üretim yolu ve maliyet, onay, üretim becerisine devir, platform teslim ölçüleri, kontrol listesi. Kullanıcı bir müşteri ya da marka için 'reklam filmi', 'ürün videosu', 'tanıtım videosu', 'marka filmi', 'video reklam', 'video senaryosu', 'storyboard', 'çekim listesi', 'video brifi', 'maskot videosu', 'animasyon reklam' istediğinde ya da bir videonun bütçesini, üretim yolunu, teslim ölçüsünü sorduğunda kullan. Üretimi kendisi yapmaz: Türkçe konuşan yapay zeka karakterleri için karevoya-seedance-tr, kodla animasyon/tipografi için cinecode, şablondan çok sürüm için Remotion. Yalnızca organik sosyal medya paylaşımı için kısa Reels/TikTok fikri veya metni isteniyorsa karevoya-sosyal-medya; reklam metni, hedefleme ve bütçe için karevoya-ajans-reklam; Örnek Dizi dizisi için yapımın klip becerisi kullanılır."
license: MIT (uyarlama; bkz. references/kaynak-ve-lisans.md)
---

# Ajans Video: brif'ten teslime müşteri videosu

Bu beceri küçük bir kreatif ajansın video işlerini baştan sona **planlar** ve doğru üretim yoluna **yönlendirir**. Üretimin kendisini, o işi en iyi yapan becerilere bırakır. Böyle olmasının nedeni basit: videodaki pahalı hatalar çoğunlukla üretimde değil, planda yapılır (yanlış brif, yanlış süre, yanlış oran, yanlış yöntem, onaysız harcama). Plan sağlamsa üretim ucuz ve hızlı olur.

Sohbet dili Türkçedir; kullanıcı teknik biri değil. Kısa, net yaz; her önerinin nedenini bir cümleyle söyle; teknik terim kullanırsan yanına Türkçesini yaz.

## Bu beceri neyi yapar, neyi yapmaz

| Yapar | Yapmaz (devreder) |
|---|---|
| Video brifi, 3 konsept, zaman kodlu senaryo, Türkçe seslendirme ve diyalog metni, storyboard, plan listesi | AI video üretimi → `karevoya-seedance-tr` |
| Üretim yolu kararı ve maliyet tahmini, onay alma | Kodla film, animasyon, tipografi → `cinecode` |
| Üretim becerisine eksiksiz devir paketi | Şablonlu, çok sürümlü video → Remotion (`remotion:*`) |
| Yerel araçlarla altyazı, oran çevirme, sürüm tablosu (`scripts/`, aşağıda) | |
| Platform teslim ölçüleri, hukuk ve etik kontrolü, teslim kontrol listesi | Örnek Dizi dizisi klipleri → yapımın klip becerisi |

Kardeş beceriler (aynı işi tekrar yapma, oraya yönlendir):
- `karevoya-sosyal-medya`: organik içerik stratejisi, günlük Reels/TikTok fikri ve hook, paylaşım metni (caption), hashtag, influencer işbirliği etiketi. Üretim yolu, maliyet ve onay gerektiren bir video çıkarsa buraya gelir.
- `karevoya-ajans-reklam`: ücretli reklam kampanyası, reklam metinleri (başlık, ana metin), hedefleme, gösterim bütçesi, A/B test. Oradaki video kreatif brifi burada senaryoya ve üretime dönüşür.
- `karevoya-web-seo`: videonun web sitesinde ve aramalarda bulunması.

Kullanıcı doğrudan "kodla bir animasyon yapalım" diyorsa ve ortada müşteri brifi yoksa `cinecode` yeterlidir. Müşteri işi söz konusuysa önce burada brif ve onay, sonra devir.

## Ortama göre çalış

Elindeki araçlara bak; olmayan bir aracı varmış gibi davranma.

| Ortam | Ne yaparsın |
|---|---|
| claude.ai sohbet ya da telefon (dosya yok, çoğu zaman Higgsfield yok) | Brif, konseptler, senaryo, storyboard, plan listesi, üretim istemleri ve maliyet tahminini **kopyalanmaya hazır** bloklar halinde verirsin. Üretimi kullanıcı ilgili sitede elle yapar. |
| claude.ai + Higgsfield bağlı | Yukarıdakiler + `karevoya-seedance-tr` ile onaylı üretim. |
| Claude Code (dosya ve komut erişimi) | Her şeyi `musteriler/<musteri-adi>/` altında dosya olarak kaydedersin; `cinecode`, Remotion, `karevoya-seedance-tr` ile üretime geçebilirsin. |

Dosya düzeni (Claude Code):
```
musteriler/<musteri-adi>/
  marka-profili.md
  video/<YYYY-AA-proje-adi>/
    brif.md  konseptler.md  senaryo.md  plan-listesi.md
    maliyet-ve-onay.md   (her harcama onayı tarih ve tutarla buraya yazılır)
    teslim-kontrol.md
    izinler/             (oyuncu izin formları, müzik lisansları)
    teslim/              (son dosyalar)
```

## Değişmez kurallar: para ve onay

Bunlar hiçbir durumda esnemez, çünkü ajansın parası ve müşteri ilişkisi doğrudan etkilenir.

1. **Her ücretli üretimden önce** (kredi ya da dolar) şunları tek mesajda söyle: ne üretilecek, kaç klip, kaç saniye, hangi kalite, birim fiyat, toplam, tekrar payı. Sonra **o harcama için** açık bir "evet" bekle.
2. **Önceki onaylar taşınmaz.** "Dünkü onay", "devam et havası", "olur herhalde" onay değildir. Tekrar üretim, yeni klip, kalite yükseltme: her biri ayrı onay.
3. **Tekrar payı bırak.** AI video ilk denemede nadiren tam tutar; resmi Seedance belgeleri bile bazı hataların (altyazı çıkması, karakterin ikizlenmesi gibi) tamamen önlenemediğini söylüyor. Bütçeyi en az 1,5 kat, konuşmalı sahnelerde 2 kat planla ve kullanıcıya "kesin tutar" deme.
4. **Müşteriye gönderme ve yayınlama yok**, kullanıcı açıkça istemedikçe. Taslak her zaman önce ajans sahibine gider.
5. **Fiyatı tahmin etme, sorgula.** Higgsfield bağlıysa `estimate_video_cost` (ücretsiz) ile sor; bağlı değilse bilinen oranlarla hesapla ve "tahmin" olduğunu yaz. Oranlar: `references/uretim-yolu.md`.
6. **Gerçek kişi, ünlü, rakip marka taklidi yok.** Uydurma iddia, uydurma müşteri yorumu, sahte öncesi-sonrası yok. Nedeni ve yasal dayanağı: `references/hukuk-etik.md`.

Onay cümlesi kalıbı:
> Şunu üreteceğim: 2 klip × 15 sn, Seedance 2.5, 480p, 9:16. Fiyat: yaklaşık 90 kredi; tekrar payıyla en fazla 180 kredi. Bu harcamayı onaylıyor musun?

## Adım 0: Marka profili

Tüm ajans becerileri aynı dosyayı kullanır: `musteriler/<musteri-adi>/marka-profili.md`. Önce onu ara (Claude Code'da dosyayı oku; sohbette kullanıcıdan yapıştırmasını iste ya da konuşmada daha önce verildiyse onu kullan).

Alanlar (bu adlarla, bu sırayla):
- Marka adı
- Sektör
- Hedef kitle
- Ton ve üslup (örnek cümlelerle)
- Kullanılan/kaçınılan kelimeler
- Renkler ve logo notları
- Rakipler
- Yasal/sektörel kısıtlar
- Onay veren kişi

Profil yoksa: eksikleri **tek seferde** sor (en az marka adı, sektör, hedef kitle, ton, onay veren kişi), sonra "Bunu marka profili olarak kaydedeyim mi?" diye teklif et. Boş şablon: `references/marka-profili.md`. Profil neden önemli: ton, yasak kelimeler ve yasal kısıtlar senaryonun her satırını etkiler; her işte yeniden sormak müşteriyi yorar.

## İş akışı

Her adımın sonunda kullanıcıya göster ve onay al; onaylanan adım bir sonrakini aynı mesajda başlatır. Kullanıcı tam bir brif verdiyse (amaç, süre, platform, mesaj, CTA belli) soruları atla, doğrudan konseptlere geç.

### 1. Video brifi
Şablon ve sorular: `references/brif-ve-konsept.md`. Alanlar: **amaç, hedef kitle, platform, süre, mesaj, CTA, ton, zorunlu öğeler, yasaklar, bütçe, teslim tarihi.** Eksikleri tek mesajda sor; marka profilinden çıkarılabilecek olanı sorma. Tek ve ölçülebilir bir amaç seç (bilinirlik mi, satış mı, başvuru mu); iki amaçlı video ikisinde de zayıf kalır.

Reklam videosunda şu alanlar da **zorunlu** (boşsa konsepte geçme): **hedef kitlenin derdi** (bir cümle, onların sözüyle), **ana fayda** (tek), **kanıt noktaları** (rakam, belge, gerçek yorum; videodaki her iddia buradan çıkar), **CTA türü** (doğrudan, merak, aciliyet, risksiz deneme, sosyal kanıt) ve **huni aşaması** (tanımayan / düşünen / almaya hazır). Kanıtı olmayan iddia senaryoya girmez.

### 2. Üç konsept
Her konsept: bir başlık, **tek paragraf** anlatım, **neden işe yarar** (bir iki cümle, hedef kitleye ve amaca bağlı), önerilen üretim yolu ve kaba maliyet aralığı. Üç konsept birbirinin kelime oyunu olmasın; farklı açılardan gelsin (ör. sorun-çözüm, gerçek kullanıcı anı, maskotlu mizah). Önerdiğini ★ ile işaretle. Ayrıntı: `references/brif-ve-konsept.md`.

Her konseptin başına kısa bir **görünüm profili** (17 Ara 2026; OpenMontage'ın "tat yönü" yönteminden uyarlandı):
- **Tek cümlelik okuma:** video neyi, kime, nasıl hissettirecek ve neden. Yalnız sıfat yetmez ("modern ve şık" zayıf; "anneler için sakin ve güven veren, süssüz, ürün hep elde" güçlü).
- **Üç ayar, 1–10:** görsel çeşitlilik (her plan aynı dil mi, her vuruş başka mı), hareket yoğunluğu (sakin duruşlar mı, hızlı kinetik dil mi), bilgi yoğunluğu (karede tek fikir mi, yoğun yazı mı). Sonraki kararlar (kesme hızı, yazı miktarı, geçişler) bu sayılarla tutarlı olur.
- **Kaçınılacaklar** listesi (ör. sebepsiz mor-mavi yapay zekâ degradesi, her kesimde aynı geçiş, durağan yazı kartları).
- **Sınama sorusu:** başlığı değiştirsek bu konsept başka bir markaya da uyar mı? Uyuyorsa fazla geneldir, yeniden yaz.

**Kanca ve sürüm tablosu (reklamda konsept aşamasında).** Onaylanan konsept için ilk 3 saniyeye **5 kanca** yaz, her biri ayrı formülden:
1. **Beklenmedik kırılma:** alışılmış bir an bozulur (kupa ters dolar, ses birden kesilir).
2. **Soru:** izleyicinin derdini soran tek cümle ("Sabah kahven seni yoruyor mu?").
3. **Cesur iddia:** kanıt noktasına dayanan net söz ("90 saniyede hazır").
4. **Birinci şahıs bakış (POV):** kamera izleyicinin gözü ("Ofiste 08.59, toplantı 09.00").
5. **Rakam ya da otorite:** istatistik, uzman, gerçek müşteri (yalnız kanıtı varsa).

Gövde yapısı tek ve sabit kalır: **Sorun-Kışkırt-Çöz** (2–3 sn / 3–5 sn / 5–8 sn), özellik dizisi, sosyal kanıt ya da önce/sonra (önce/sonra yalnız gerçek görüntüyle). Sürüm tablosu: **5 kanca × aynı gövde × aynı CTA.** Her test turunda **tek değişken** değişir; sıra **kanca > CTA > format > süre**. Her sürüm ayrı reklam setinde, aynı hedefleme ve bütçeyle; **3. gün en kötü iki sürüm durur, 7. gün kazanan büyütülür** ve kazanandan yeni kancalar yazılır. Tabloyu ve dosya adlarını `scripts/surum_matrisi.py` çıkarır (aşağıda). Hedefleme ve gösterim bütçesi `karevoya-ajans-reklam`'ın işidir.

### 3. Senaryo
Zaman kodlu üç sütun: **görüntü | ses/diyalog | ekrandaki yazı.** Diyalog ve seslendirme doğal, konuşulan Türkçe; saniyede en çok 2–2,5 kelime (AI konuşmasında 2). Şablon, video türüne göre yapılar ve Türkçe yazım kuralları: `references/senaryo-ve-storyboard.md`.
- Bölümler "ve sonra" ile değil **"ama" / "bu yüzden"** ile bağlanır: kur, ama beklenmedik bir şey, bu yüzden çözüm. "Ve sonra" ile dizilen senaryo liste gibi akar, izleyiciyi tutmaz.
- Görüntü sütununa duygu değil **duyguyu doğuran görüntü** yazılır: "etkileyici an" değil "alttan yakın plan, ışık gözyaşının kenarına vuruyor"; "coşkulu müzik" değil "müzik 0:12'de kesilir, 1,5 sn sessizlik, yarı tempoda geri gelir". Sıfat üretim modeline hiçbir şey söylemez.
- Seslendirme varsa her bölüme söyleyiş yönü yazılır: hız, enerji, vurgulanan kelime, öncesi/sonrası duraklama. "Doğal oku" tek başına yön değildir.

### 4. Storyboard ve plan listesi
Her plan için: numara, süre, plan ölçeği (geniş, orta, yakın), kamera hareketi (tek), ne görünüyor, kim ne söylüyor, gereken görsel ve ses kaynakları, **planın görevi** (bilgi mi veriyor, tepki mi gösteriyor, yer mi kuruyor; görevi söylenemeyen plan çıkarılır). Bir kişi ya da ürün plana giriyor, çıkıyor ya da odak birinden ötekine geçiyorsa bu geçişin biçimi adıyla yazılır (kamera gösterir / kadrajdan çıkar / odak kayar). Aynı plan ölçeği ve aynı süre art arda üç kez gelmez. Her plana iki işaret daha: **9:16 kırpma** (✓ ortadan kırpılınca konu, yazı ve ürün kadrajda kalıyor / ✗ dikey için ayrı kadraj gerekiyor) ve **AI** (planda yapay zekâ ile üretilmiş insan ya da gerçekçi karakter var mı; teslimde ibare kapısını bu işaret açar). Sohbette metinle tarif edilir; görsel taslak gerekirse üretim yoluna göre (cinecode stil karesi, AI ilk kare görseli) ayrıca onayla. Şablon: `references/senaryo-ve-storyboard.md`.

Plan listesi `karevoya-yapim` biçiminde `animatik.json` olarak yazılır; aynı liste animatiğin ve bütçenin kaynağıdır, ikinci bir liste tutulmaz. Para harcanmadan önce animatik ajans sahibine (gerekirse müşteriye) izletilir.

### 5. Üretim yolu kararı
Aşağıdaki tabloya bak; kararı kullanıcıya tablo halinde, maliyetiyle sun. Ayrıntılı karar ağacı ve maliyet hesabı: `references/uretim-yolu.md`.

| İhtiyaç | Yol | Neden |
|---|---|---|
| Gerçekçi insanlar ya da karakterler Türkçe konuşuyor, dudak uyumu gerekli | `karevoya-seedance-tr` | Türkçe diyaloğu en iyi tutturan yöntem ve fiyat-onay akışı orada |
| Konuşan maskot, çizgi karakter, 2D/3D animasyon sahnesi | `karevoya-seedance-tr` (stil açıkça yazılarak) | Karakter hareketi ve diyalog aynı anda üretilir |
| Logo animasyonu, kinetik tipografi, infografik, motion graphics, stilize ürün filmi | `cinecode` (amaç: Reklam ve ürün) | Yazılar okunaklı, marka renkleri birebir, ücretli üretim yok |
| Aynı şablondan çok sürüm (ürün listesi, şehirler, boyutlar), otomatik altyazı | Remotion (`remotion:remotion-best-practices` ile başla) | Veri değişir, tasarım sabit kalır; yüzlerce sürüm tek seferde |
| Müşterinin kendi çekimi (konuşan kafa, ekran kaydı) | Basit kurgu: `cinecode` kendi çekimini kurgulama modu; çok kameralı, renk düzeltmeli kurgu: insan kurgucu | Kod tabanlı kurgu duraklama kırpma ve grafikte iyi, sanatsal kurguda değil |
| Ürünün dokusu, rengi, etiketi birebir görünmeli (gıda, kozmetik, tekstil) | Gerçek çekim + kurgu; AI yalnızca arka plan ya da ara plan için | AI ürünü değiştirebilir; ürünü olduğundan farklı göstermek yanıltıcı reklam riski |

Karma yol sık görülür ve çoğu zaman en iyisidir: Seedance ile sahneler, cinecode ya da Remotion ile altyazı, logo ve son kart. Nedeni: video modelleri ekranda okunaklı yazıyı güvenilir üretemez; yazılar her zaman sonradan kodla eklenir.

### 6. Maliyet tahmini ve onay
Kalem kalem tablo (adet × süre × birim fiyat + tekrar payı), toplam ve "tahmin" notu. Kurallar yukarıda; tablo şablonu `references/uretim-yolu.md`. Onay `maliyet-ve-onay.md` dosyasına tarih, tutar ve onaylayan kişiyle yazılır (yalnız müşteri/ajans onayı). Gerçek harcamalar ve tekrar nedenleri ayrıca tutulmaz: `karevoya-yapim` becerisinin yapım defterine (`DEFTER.csv`) yazılır.

### 7. Üretim becerisine devir
Seçilen becerinin SKILL.md'sindeki akışa uy; kendi kurallarını onun yerine koyma. Devir paketi (brif özeti, onaylı senaryo, plan listesi, varlıklar, teslim ölçüleri) her yol için `references/uretim-yolu.md` içinde hazır. Paket eksiksizse üretim becerisi soru sormadan çalışır; eksikse kullanıcıya ikinci kez aynı soruları sorar.

### 8. Teslim ölçüleri
Her platform için oran, çözünürlük, süre, güvenli alan, dosya biçimi: `references/platform-teslim.md` (son kontrol: Kasım 2026). Tek videodan birden çok platform çıkacaksa en baştan söyle: dikey (9:16) çekilen bir videodan yatay sürüm çıkarmak ayrı çalışma ister; kadrajı ona göre planla.

Sıra: **önce 9:16 ana video** bitirilir ve onaylanır, sonra 1:1 / 4:5 / 16:9 sürümleri ondan çıkar. Elde yatay görüntü varsa (eski film, yatay AI klibi) dikeye `scripts/dikey_kadraj.py` ile çevrilir: `takip` (kadraj konuyu izler), `sabit` (her sahnede tek kadraj), `sigdir` (kırpmadan, bulanık arka planla; logo ve ekran yazısı olan planlar için). Çıktının yanındaki `.kontrol.jpg` her sahnede seçilen kadrajı gösterir; kullanıcıya göster, konu kaçmışsa o sahneyi `sabit` ya da `sigdir` ile tekrar al.

### 9. Kontrol ve teslim
`references/teslim-kontrol.md` listesini baştan sona uygula: teknik (format, oran, süre), altyazı (Türkçe karakterler, güvenli alan), ses (sosyal medya için -14 LUFS), marka (logo, renk, son kart), yasal ibareler (AI ibaresi, reklam etiketi, kampanya koşulları), AI kare kontrolü. Türkçe konuşmayı sen dinleyemezsin; kullanıcıdan dinlemesini iste ve hangi saniyelere dikkat edeceğini söyle.

- **Altyazı onaylı metinden yapılır**, sesten yeniden yazılmaz: `scripts/altyazi_hizala.py` onaylı senaryoyu seslendirmeye kelime kelime oturtur; ş, ğ, ı, İ, rakamlar ve marka adı metindeki gibi kalır. Sessiz izleme için altyazı videoya gömülür (`--gom`). Aracın "zamanı tahmin edildi" dediği kelimeleri kullanıcıya saniyesiyle söyle.
- **Büyük harf tuzağı:** altyazı ya da ekran yazısı HTML/CSS ile (Remotion, HyperFrames, cinecode) büyük harfe çevriliyorsa kapsayan öğede `lang="tr"` şart; yoksa `text-transform: uppercase` "i"yi "I" yapar (Örnek Dizi → ORNEK_DIZI). Fontta ğ, ş, İ, ı olduğunu bir karede gözle kontrol et.

**Uyum kapısı (teslimden önce, hepsi ✓ olmadan teslim yok):**
1. **AI ibaresi:** storyboard'da **AI** işaretli plan varsa ekranda okunur Türkçe ibare var (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği, 1 Temmuz 2026 değişikliği, Resmî Gazete 33297, yürürlük 1 Ağustos 2026; ayrıntı `references/hukuk-etik.md` ve `karevoya-seedance-tr`). Gerçek bir kişinin AI kopyası ürünü kullanıyormuş gibi gösterilmiyor.
2. **"Reklam" etiketi:** influencer ya da iş birliği videosunda ibare var (yer ve biçim: `karevoya-sosyal-medya`).
3. **İddia = kanıt:** videodaki her iddia, rakam ve "en" sözü brifteki kanıt noktalarından birine dayanıyor; dayanmayan çıkar.

### 10. Müşteri onayı ve arşiv
Taslağı ajans sahibine göster; müşteriye göndermek onun kararı. Revizyon notlarını senaryo ve plan listesine işle (yalnızca değişen planlar yeniden üretilir, bu da para kazandırır). Son teslimde izin formlarını, müzik lisansını, istemleri ve harcama kaydını proje klasöründe tut.

### 11. Yayından sonra: kanca ve tutma oranı
Reklam yayındaysa 3. ve 7. günde her sürüm için iki sayı iste (platformun reklam panelinden): **kanca oranı** = 3 sn izlenme ÷ gösterim, **tutma oranı** = tamamlanan izlenme ÷ 3 sn izlenme. Sürüm tablosuna yaz ve yorumla: kanca oranı düşükse ilk 3 saniye değişir; kanca iyi ama tutma düşükse gövde kancanın vaadini sürdürmüyor. Kazanandan yeni 5 kanca yaz ve bir sonraki tek değişkenli turu `surum_matrisi.py --tur 2 --kazanan kanca=K3` gibi çıkar.

## Yerel araçlar (`scripts/`)

Hepsi bu bilgisayarda, ücretsiz ve internetsiz çalışır. **Kural: araçlar yalnız yerelde çalıştırılır; hiçbir araca ücretli API anahtarı verilmez** (OpenShorts bulut, Creatify, altyazı servisleri gibi ücretli yollar kullanılmaz). Çalıştırma: `python <betik> ...`. Çıktılar proje klasörüne (`musteriler/.../`) ya da geçici klasöre yazılır; kaynak dosyaların üstüne asla yazılmaz.

| Betik | Ne yapar | Örnek |
|---|---|---|
| `altyazi_hizala.py` | Onaylı metni sese oturtur: `.srt` (varsayılan 2 satır × 32 karakter, 9:16), kelime zamanlı `.json`, istenirse gömülü video. Metin yoksa önce döküm çıkarır (`.dokum.txt`; düzeltip `--metin` ile tekrar). Boş satır = yeni altyazı. | `altyazi_hizala.py ses.wav --metin senaryo.txt --cikti teslim/ --gom --buyuk-harf` |
| `dikey_kadraj.py` | 16:9 → 9:16 / 4:5 / 1:1 (ya da tersi), sesi korur; sahne kesmesinde kadrajı sıfırlar, titremez. | `dikey_kadraj.py film.mp4 film_9x16.mp4 --oran 9:16 --mod takip` |
| `surum_matrisi.py` | Kanca/gövde/CTA/platform/oran/dil/süre listesinden tek değişkenli test tablosu (`.md` + `.csv`, dosya adlarıyla); `--teslim` ile kazananın platform × oran × dil sürümleri. CSV, Remotion ya da ffmpeg montajını besler. | `surum_matrisi.py brif.csv --cikti video/ --tur 1` |

Notlar: Türkçe hizalama önce WhisperX'in Türkçe modelini dener; inemezse (ağ engeli) yerel Whisper ile hizalar, kelime zamanı ±0,2 sn civarıdır. Yüz algılama için YuNet modeli yoksa kadraj hareket ve göze çarpan bölgeyle seçilir; çizgi filmde iyi, kalabalık planda `.kontrol.jpg`'ye mutlaka bak.

**Şablon motoru lisansı:** Remotion ücretsizdir ama yalnız **en çok 3 çalışanlı** şirketler (ve bireyler, kâr amacı gütmeyenler) için; daha büyük şirkete ücretli Company License gerekir. Ajansın (AjansRoy) çalışan sayısı bilinmiyorsa Remotion'a geçmeden önce kullanıcıya sor. MIT/Apache lisanslı seçenekler: revideo ve HyperFrames; HyperFrames komut satırı aracı kurulu: `<kullanıcı klasörü>` klasöründe `npx hyperframes`.

## Kısa video için temel kurallar

Bu kurallar Reels, TikTok, Shorts ve reklam videolarının çoğu için geçerlidir. Nedenleri ve örnekleri `references/brif-ve-konsept.md` içinde.

- **İlk 3 saniye her şeydir.** İzleyici ilk saniyelerde kalır ya da geçer. Hareketle başla; durağan logo, siyahtan açılış, uzun giriş yok.
- **Kanca üç parçadır:** görüntüde ne oluyor, ilk söz, ekrandaki yazı. Üçü aynı şeyi tekrar etmesin; işi bölüşsün.
- **Sessiz izlemeye göre tasarla.** Sosyal videoların büyük kısmı sesi kapalı izlenir; hikâye ses olmadan da anlaşılmalı. Altyazı her zaman olsun.
- **Kanca vaadini hemen sürdür.** 3–15. saniyeler kancanın açtığı soruyu sürdürmeli; birden ürün övgüsüne geçmek izleyiciyi kaçırır.
- **Doğru oran baştan seçilir:** 9:16 Reels/TikTok/Shorts/Stories, 4:5 akış, 16:9 YouTube ve web, 1:1 gerekiyorsa.
- **Önemli yazı ve logo güvenli alanda kalır.** Platform düğmeleri ve açıklama metni videonun üstünü, altını ve sağını kapatır.
- **Marka erken görünür ama durağan logo ile değil:** ürün ya da marka rengi ilk saniyelerde kadrajda olsun; logo kartı sonda.
- **Tek video, tek mesaj, tek CTA.**

## Yapma

- Onaysız kredi ya da para harcama; önceki onayı yeni harcamaya sayma.
- Müşteriye ya da yayına onaysız gönderme.
- Gerçek kişi, ünlü, ünlü sesi, rakip marka, logo, slogan, jingle taklidi.
- Lisanssız müzik; "internette buldum" müzik; izinsiz yüz ya da ses.
- Kanıtlanamayan iddia ("Türkiye'nin 1 numarası", "en ucuz"), uydurma yorum, sahte öncesi-sonrası.
- AI modeline ekranda yazı yazdırmak (yazılar kodla eklenir).
- Türkçeyi dinlemeden "doğru" demek.
- API anahtarı, kart bilgisi ya da şifre istemek veya sohbete yazdırmak.
- Yerel araçları ya da GitHub'dan alınan araçları ücretli API anahtarıyla çalıştırmak.
- Uyum kapısından (AI ibaresi, "Reklam" etiketi, iddia = kanıt) geçmemiş videoyu teslim etmek.

## Kaynaklar

Kısa video ilkelerinin bir kısmı MIT lisanslı `coreyhaines31/marketingskills` deposundan uyarlandı; ayrıntı ve lisans: `references/kaynak-ve-lisans.md`.

Görünüm profili, "ama / bu yüzden" bağı, duygu yerine görünen neden ve plan görevi fikirleri AGPL-3.0 lisanslı `OpenMontageInc/OpenMontage` deposundan (17 Ara 2026) okunup kendi sözümüzle yazıldı; metin kopyalanmadı.

Zorunlu reklam brifi alanları, 5 kanca formülü, gövde süreleri, tek değişkenli sürüm testi, kanca/tutma oranı ve "önce 9:16" sırası MIT lisanslı `creatify-ai/video-ad-generator` becerisindeki yöntemden (17 Ara 2026) kendi sözümüzle uyarlandı; ücretli API'si kullanılmaz. `scripts/` altındaki üç betik bu ajans için yazıldı; WhisperX (BSD-2), openai-whisper (MIT), OpenCV (Apache-2.0) ve PySceneDetect (BSD-3) kütüphanelerini kullanır.
