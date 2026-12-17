---
name: karevoya-yapim
description: "Karevoya'nın bütün video yapımlarının yapım yöneticisi: çizgi dizi (Örnek Dizi), kısa film, sektör reklamları; yapay zekâ, gerçek oyunculu çekim ya da karma. Sahneyi sırayla yürütür (senaryo kilidi → plan listesi → kare → ses → ANİMATİK ONAY → bütçe → üretim/çekim → kurgu), para harcanmadan önce sahneyi kareler ve seslerle izletir, her harcamayı ve tekrar nedenini yapım defterine yazar. Yeni yapım, sahne, bölüm, reklam, çekim günü başlarken; 'animatik', 'ön izleme', 'üretmeden önce görelim', 'bütçe çıkar', 'ne kadar harcadık', 'nerede kaldık', 'neden tekrar ettik' denince ya da bir sahneye kredi/çekim parası harcanmak üzereyken kullan. İstem, ses, kurgu işini yapımın kendi becerisine devreder. Tamamen kodla film (cinecode) dışındadır."
---

# Karevoya yapım yöneticisi

Bu beceri bir ölçümden doğdu (Aralık 2026). Örnek Dizi'nın 17 günlük üretiminde kredinin yaklaşık **%40'ı sahneyi baştan üretmeye** gitti. Sahne üretildikten sonra "donuk", "senaryo zayıf" ya da "anime dili değil" diye bütünüyle atılıyordu. Tek tek bozuk klipler yalnız yaklaşık %10'du. Yani asıl kayıp, sahnenin **para harcandıktan sonra** ilk kez izlenmesiydi. Bu becerinin bütün işi bu sırayı çevirmektir: sahne önce ucuza izlenir, onaylanır, sonra para harcanır.

Yapımcı teknik değil, Türkçe konuşur ve işi takip etmek zorundadır. Kısa yaz, her adımda tek iş yap, seçenekleri tıklanabilir sor. Kredi ya da para gerektiren her adımda fiyatı söyle ve açık "evet" bekle. Önceki bir onay sonraki harcamayı kapsamaz.

## 1. Yapımı bul (her işin başında)

Her yapımın kökünde bir **`YAPIM.md`** bulunur. Becerinin genel kalması bu dosyaya bağlıdır: yapıma özgü her şey (tür, oran, model ve fiyat, kural dosyaları, klasör düzeni, hangi becerilere devredileceği) orada yazar, bu SKILL.md'de yazmaz.

- Çalışma klasöründe ve üst klasörlerinde `YAPIM.md`'yi ara.
- Varsa oku ve oradaki kural dosyalarını bağlayıcı say. Çelişki olursa yapımın kendi dosyası geçerlidir.
- Yoksa `references/yapim-dosyasi.md` kalıbıyla oluştur. Yapımcıya yalnız bilinmeyenleri sor (tür, oran, teslim yeri, bütçe sınırı), gerisini klasörden çıkar.

Yapım türleri ve farkları:
| Tür | Pahalı olan | Animatikte kare olarak ne kullanılır |
|---|---|---|
| Yapay zekâ üretimi (çizgi ya da gerçekçi) | video kredisi | ilk kareler (Codex/çizim, kredisiz) |
| Canlı çekim (gerçek oyuncu, mekân) | çekim günü, ekip, oyuncu, mekân | storyboard çizimi, mekân keşif fotoğrafı, oyuncu fotoğrafı, eski çekimden kare |
| Karma | ikisi | ikisi; hangi planın çekileceği, hangisinin üretileceği plan listesinde yazılır |

## 2. Sahne akışı (her sahnede bu sırayla)

Her adımın sonunda yapımcının ne gördüğünü bir cümleyle söyle. Onay isteyen adımlar **kalın**.

1. **Senaryo kilidi.** Replikler ve olaylar yazılı ve yapımcı onaylı mı? Değilse dur. Senaryosu oturmamış sahneye para harcamak, ölçülen en büyük kayıptı.
2. **Plan listesi.** Sahneyi planlara böl: her planda numara, süre tahmini, kadraj, eylem, replikler, efekt. Ayrıca yapım türüne göre "üretilecek / çekilecek" bilgisi. Bunu sahne klasöründe `animatik.json` olarak yaz (biçim: `scripts/animatik_kur.py` başı). Plan listesi animatiğin ve bütçenin ortak kaynağıdır, iki ayrı liste tutma.
3. **Kareler.** Her plana bir kare: ilk kare, storyboard ya da fotoğraf. Eksik plan gri kartla geçer, animatiği bekletmez. Kredili görsel üretimi gerekiyorsa önce fiyat sorulur.
4. **Ses.** Gerçek seslendirme varsa o (ör. ElevenLabs; o yapımın seslendirme becerisi), yoksa geçici ses ya da yalnız yazılı replik. Müzik varsa eklenir.
5. **ANİMATİK ONAY KAPISI.** `python scripts/animatik_kur.py <sahne>/animatik.json` çalıştırılır. Çıktılar ANIMATIK.mp4 ve ANIMATIK_RAPOR.md'dir, kredi harcanmaz. Yapımcıya iki şey ver: dosyanın yolu ve rapordaki üç ölçü (ortalama plan süresi, sözsüz plan sayısı, en uzun konuşmasız aralık). Yapımcı izler; **"onay" demeden bir sonraki adıma geçilmez.**
   - "Donuk", "uzun", "anlaşılmıyor" derse: düzeltme senaryoya ve plan listesine yapılır, animatik yeniden kurulur. Bu ücretsizdir, sahneyi üretip atmaktan her zaman ucuzdur.
   - Kör izleme: yapımcıdan önce senaryoyu okumamış bir alt ajana yalnız animatiği izlet ve "4–8 yaşında bir çocuk / bu reklamın hedef müşterisi ne anlar?" diye sor. Yapımcıya onun cevabını da götür. İsteğe bağlıdır, uzun sahnelerde öner.
   - Canlı çekimde bu kapı **çekim gününden önce** yapılır. Animatikte sığmayan replik ya da gereksiz plan, sette yarım gün demektir.
6. **Bütçe.** Onaylı plan listesinden hesapla (bkz. 4. bölüm). Fiyatı söyle, onay al.
7. **Üretim ya da çekim.** Yapımın becerisine devret (YAPIM.md → "Devredilecek beceriler"). Higgsfield'e dokunan her işte önce **karevoya-higgsfield** yüklenir ve onun akışı izlenir. Canlı çekimde: çekim listesi (plan sırası değil mekân/ışık sırası), günlük çekim çizelgesi, oyuncu ve ekip listesi, **rıza formları** (bkz. 5. bölüm). Her harcama deftere yazılır.
8. **Kurgu ve kontrol.** Yapımın kurgu becerisi (Örnek Dizi'da yapımın kurgu becerisi). Animatik bu aşamada da işe yarar: üretilen planları animatiğin üzerine koyup boşluğu görmek için `gorsel` alanına mp4 verilebilir.

## 3. Yapım defteri

Her yapımın kökünde `DEFTER.csv` bulunur (Excel'de açılır). Para ya da kredi harcayan her iş bir satırdır. Satır `scripts/defter.py` ile eklenir, elle yazma:

```
python scripts/defter.py ekle <YAPIM kökü> --sahne "S02" --plan "P04" --tur video --arac "Seedance 2.5 720p" --tutar 70 --birim kr --sonuc tekrar --neden istem --is "job-id" --not "kol bayrağa uzanmadı"
python scripts/defter.py ozet <YAPIM kökü>
```

- `--sonuc`: `tuttu`, `tekrar` (yeniden üretildi/çekildi), `kurguda` (kusur var ama montajda kapanacak), `atildi` (sahne toptan atıldı).
- `--neden` (tekrar ve atildi için zorunlu): `senaryo`, `istem`, `devamlilik`, `model` (rastgelelik), `filtre`, `teknik` (ses, dosya, ayar), `oyuncu`, `hava-mekan`, `yapimci-degisikligi`.
- `--birim`: `kr` (kredi) ya da `TL`. Canlı çekim masrafları (oyuncu, ekip, mekân, ekipman kirası) TL olarak yazılır.

Neden önemli: hangi nedenin para yediği ancak böyle görünür. Ölçüm, bunun tahminle bilinemeyeceğini gösterdi. Özet `DEFTER_OZET.md`'ye yazılır. Yapımcı "nerede kaldık" ya da "ne harcadık" dediğinde önce özeti güncelle, sonra cevap ver.

İş yarıda kalırsa önce defter, sonra üretim aracının son işleri (Higgsfield'de `show_generations`) okunur. Bitmiş ya da süren iş yeniden başlatılmaz.

## 4. Bütçe

Sahne başında: `plan süreleri toplamı × birim fiyat × (1 + tekrar payı)`.
- Birim fiyat YAPIM.md'den alınır, emin değilsen aracın kendi fiyat sorgusundan (ör. `estimate_video_cost`).
- Tekrar payı: o yapımın defterinde en az 10 satır varsa gerçek oran (`ozet` verir), yoksa %25.
- Canlı çekimde gün sayısı × günlük ekip/mekân/oyuncu, artı %10 yedek.
- Yapımcıya en ucuz / önerilen / en kaliteli diye üç seçenek, her birinin fiyatıyla. Sahne bitince tahmin ile gerçek harcama karşılaştırılır ve defter özetine yazılır.

## 5. Gerçek insanlar

- Görüntüsü ya da sesi kullanılan her gerçek kişi için yazılı **rıza ve kullanım izni**: süre, mecra, yapay zekâyla düzenlemeye izin. Çocuk oyuncuda veli imzası şarttır. KVKK aydınlatma metni de olmalı. Bunlar yapım klasöründe `IZINLER/` altında tutulur, çekimden önce eksik listesi yapımcıya verilir.
- Gerçek bir kişinin yüzü ya da sesi yapay zekâyla üretilecek ya da değiştirilecekse yalnız o kişinin açık izniyle yapılır. Ünlü ya da üçüncü kişiler taklit edilmez.
- Reklamda yapay zekâyla üretilmiş gerçekçi insan kullanılıyorsa bunu yapımcıya hatırlat. Mecranın etiket kuralı ve müşteri onayı gerekebilir.
- Hukuki metni Claude yazabilir, ama son metne yapımcının avukatı ya da müşterisi bakmalıdır. Bunu bir kez söyle.

## 6. Sınırlar

- Bu beceri istem yazmaz, seslendirmez, kurguyu puanlamaz. Bunlar yapımın becerilerindedir. Burada yalnız sıra, kapı, defter ve bütçe tutulur.
- Kaynak dosyaların üzerine yazılmaz. Animatik ve özetler yeni dosyalardır, her sahnede tek sürüm tutulur (ANIMATIK.mp4'ün üstüne yazılır, ara kopya bırakılmaz).
- Yapımcı bir adımı atlamak isterse ("animatiğe gerek yok, üret") itiraz etmeden bir cümleyle riski söyle ve isteneni yap. Kapı yapımcıyı korumak içindir, onu bekletmek için değildir.

## 7. Dosyalar

- `scripts/animatik_kur.py`: animatik.json → ANIMATIK.mp4 + ANIMATIK_RAPOR.md. Görsel png/jpg ya da mp4 olabilir. Oran 16:9, 9:16 ya da 1:1. Kredisizdir.
- `scripts/defter.py`: DEFTER.csv'ye satır ekler, DEFTER_OZET.md üretir.
- `references/yapim-dosyasi.md`: YAPIM.md kalıbı ve doldurulmuş Örnek Dizi örneği.
