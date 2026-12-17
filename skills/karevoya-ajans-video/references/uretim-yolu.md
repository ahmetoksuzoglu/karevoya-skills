# Üretim yolu, maliyet, onay ve devir

İş akışının 5., 6. ve 7. adımları. Bu beceri üretimi kendisi yapmaz; hangi becerinin yapacağına karar verir, maliyeti çıkarır, onayı alır ve eksiksiz bir paketle devreder.

## 1. Karar ağacı

Sırayla sor; ilk "evet" yolu belirler. Karma işlerde her planı ayrı ayrı bu ağaçtan geçir (plan listesindeki "Yol" sütunu).

1. **Ürünün kendisi birebir görünmek zorunda mı?** (yemeğin dokusu, kozmetiğin rengi, kumaşın deseni, etiket yazısı)
   → Evet: **gerçek çekim** (fotoğrafçı / kameraman) ya da müşterinin ürün çekimi + kurgu. AI yalnızca arka plan, atmosfer ya da ara plan için.
   Neden: AI modelleri ürünün şeklini, rengini ve yazısını değiştirebilir; ürünü olduğundan farklı göstermek yanıltıcı reklam riskidir.
2. **Müşterinin kendi görüntüsü mü kurgulanacak?** (konuşan kafa, röportaj, ekran kaydı, etkinlik çekimi)
   → Duraklama kırpma, altyazı, grafik, basit kurgu: **cinecode** (kendi çekimini kurgulama modu).
   → Çok kameralı kurgu, renk düzeltme, ses temizliği, sanatsal kurgu: **insan kurgucu**.
3. **Ekranda gerçekçi insanlar ya da karakterler Türkçe konuşuyor mu?** (dudak uyumu, oyunculuk, diyalog)
   → **karevoya-seedance-tr** (Higgsfield ya da BytePlus).
4. **Konuşan maskot ya da çizgi/3D karakter sahnesi mi?**
   → **karevoya-seedance-tr**, stil açıkça yazılarak ("2D anime", "3D animation" vb.). Karakter kartı ve ses örneği şart.
5. **İş yazı, logo, rakam, grafik, şekil ağırlıklı mı?** (kinetik tipografi, logo açılışı, infografik, motion graphics, stilize ürün filmi, explainer)
   → **cinecode** (amaç: Reklam ve ürün). Tek seferlik, özenli iş için.
6. **Aynı tasarımdan çok sürüm mü gerekiyor?** (20 ürün, 10 şehir, 3 boyut, haftalık tekrar eden format, otomatik altyazı)
   → **Remotion** (`remotion:remotion-best-practices` ile başla; altyazı için `remotion:remotion-captions`, çıktı için `remotion:remotion-render`).

Her yolda geçerli iki kural:
- **Ekrandaki yazılar** (altyazı, fiyat, CTA, yasal ibare, logo kartı) AI modeline yazdırılmaz; kodla (cinecode ya da Remotion) eklenir. Modeller okunaklı yazıyı güvenilir üretemez.
- **Ses ve müzik** ayrı düşünülür: konuşma (insan seslendirmen, izinli ses, üretilmiş ses), müzik (lisanslı), efekt. Karışım -14 LUFS'a göre son aşamada yapılır.

## 2. Yollar arasında karşılaştırma

| Yol | Güçlü olduğu | Zayıf olduğu | Para | Süre |
|---|---|---|---|---|
| karevoya-seedance-tr | Gerçekçi ya da çizgi karakter, oyunculuk, Türkçe diyalog, hareketli sahne | Okunaklı yazı, ürünün birebir görünümü, uzun tek plan; her denemede sonuç değişir | Saniye başına kredi / dolar; tekrar payı şart | Klip başına dakikalar; denemelerle saatler |
| cinecode | Tipografi, logo, grafik, stilize dünya, marka renklerinin birebir kullanımı, -14 LUFS'lu bitmiş MP4 | Gerçekçi insan yüzü ve oyunculuk | Üretim ücreti yok (bilgisayar zamanı); müzik lisansı gerekebilir | Hızlı mod: aynı gün; Film modu: onaylı aşamalarla daha uzun |
| Remotion | Şablondan çok sürüm, veriyle değişen içerik, otomatik altyazı | Tek seferlik sanatsal iş için kurulum yükü fazla | Ücretsiz lisans en fazla 3 kişilik şirketler için; daha büyükse şirket lisansı gerekir (remotion.dev/docs/license, Kasım 2026) | Şablon kurulumu bir kez, sonra dakikalar |
| Gerçek çekim + insan kurgucu | Ürün doğruluğu, gerçek insan ve mekan, en yüksek güven | Pahalı, takvim, izin formları | Çekim ekibi ve kurgucu ücreti (ajansın kendi fiyatları) | Günler |

## 3. Maliyet hesabı

### Bilinen oranlar (Kasım 2026; her işte yeniden kontrol et)

| Kalem | Oran | Kaynak / not |
|---|---|---|
| Seedance 2.5, Higgsfield, 480p | ≈ 3 kredi / saniye | `karevoya-seedance-tr`; kesin fiyat için Higgsfield `estimate_video_cost` (ücretsiz) |
| Seedance 2.5, BytePlus, 480p | ≈ $0,103 / saniye | `karevoya-seedance-tr`; BytePlus fiyat sayfasından doğrula |
| Seedance 2.5, BytePlus, 720p | ≈ $0,231 / saniye | aynı |
| Kısa Türkçe ses örneği (Seed Audio, Higgsfield) | ≈ 0,3 kredi / kısa replik | `karevoya-seedance-tr`; ses örneği yoksa gerekir |
| cinecode | 0 kredi | Bilgisayar zamanı; açık lisanslı müzik ya da kodla yazılmış müzik seçilebilir |
| Remotion | 0 kredi / render (ücretsiz lisans kapsamındaysa) | Ajans 3 kişiyi geçiyorsa lisans maliyetini ekle |

Fiyatlar sık değişir. Higgsfield bağlıysa **her zaman** `estimate_video_cost` ile sorgula; bağlı değilse tablodaki oranlarla hesapla ve sonucu "tahmin" diye yaz.

### Tekrar payı

AI video ilk denemede nadiren tam tutar. Resmi Seedance belgeleri bile bazı hataların (ekranda altyazı çıkması, karakterin ikizlenmesi gibi) tamamen önlenemediğini söyler. Bu yüzden:
- Sakin, az hareketli, konuşmasız planlar: **×1,5**
- Konuşmalı, çok karakterli, hareketli planlar: **×2**
- Kullanıcıya hem "ilk deneme" hem "tekrar payıyla en fazla" tutarını söyle. "Kesin tutar" deme.

### Maliyet tablosu şablonu

```
MALİYET TAHMİNİ: <Proje>          Tarih: <GG.AA.YYYY>   Durum: TAHMİN

| Kalem                              | Adet | Süre   | Birim          | İlk deneme | Tekrar payı | En fazla  |
|------------------------------------|------|--------|----------------|------------|-------------|-----------|
| Seedance 2.5 480p, konuşmalı plan  | 2    | 15 sn  | 3 kredi/sn     | 90 kredi   | ×2          | 180 kredi |
| Ses örneği (Seed Audio)            | 1    | -      | ≈0,3 kredi     | 0,3 kredi  | ×2          | 0,6 kredi |
| Yazılar, son kart (cinecode)       | 1    | 3 sn   | 0              | 0          | -           | 0         |
| Müzik lisansı                      | 1    | -      | <kütüphane>    | <tutar>    | -           | <tutar>   |
|------------------------------------|------|--------|----------------|------------|-------------|-----------|
| TOPLAM                             |      |        |                | ≈90 kredi  |             | ≈181 kredi|

Not: Fiyatlar <tarih> itibarıyla; Higgsfield estimate_video_cost ile doğrulandı / doğrulanmadı.
```

### Onay kuralı (her harcama için ayrı)

1. Ne üretilecek, kaç klip, kaç saniye, hangi kalite, fiyat ve tekrar payıyla üst sınır: tek mesajda.
2. Açık bir "evet" bekle. "Tamam herhalde", sessizlik, daha önceki bir onay ya da genel "devam et" havası onay değildir.
3. Onayı `maliyet-ve-onay.md` dosyasına yaz (tarih, kalem, tutar, onaylayan). Sohbette çalışıyorsan onay özetini mesajda tekrarla.
4. Tekrar üretim gerekirse: neyin bozulduğunu, neyin değişeceğini ve yeni fiyatı söyle; **yeniden** onay al.
5. Onaylanan üst sınıra yaklaşıldığında dur ve sor; sınırı kendiliğinden aşma.

## 4. Devir paketleri

Devir paketi eksiksizse üretim becerisi kullanıcıya aynı soruları ikinci kez sormaz. Her pakete brif özeti ve teslim ölçüleri (`platform-teslim.md`) eklenir. Devirden sonra o becerinin kendi SKILL.md akışına uy; onun kurallarını değiştirme.

### karevoya-seedance-tr'ye

```
DEVİR → karevoya-seedance-tr
Proje / müşteri:   <...>          Onaylı bütçe üst sınırı: <kredi / $>
Üretim yeri:       Higgsfield / BytePlus
Oran / kalite:     9:16 / 480p (taslak) → onaydan sonra 720p (ayrı onay)
Stil:              <ör. "realistic product commercial, bright studio light" / "2D anime">
Planlar:           <plan listesinden yalnızca bu yola düşen planlar: no, süre, içerik, bitiş durumu>
Replikler (AYNEN): <karakter: "replik" — senaryodan kelimesi kelimesine>
Karakterler:       <karakter kartı + görsel dosyası; ekrana giriş sırasıyla>
Ses örnekleri:     <karakter başına 5–10 sn temiz konuşma; izin belgesi var mı>
İlk kare:          <varsa dosya>
Yasaklar:          ekranda yazı/altyazı yok (yazılar sonradan eklenecek), müzik yok (müzik sonradan), gerçek kişi/marka taklidi yok
```
Not: Klip bölme, istem yazımı, ön kontrol ve kare kontrolü `karevoya-seedance-tr`'nin işidir. Gerçek bir kişinin yüzü ya da sesi kullanılacaksa önce `hukuk-etik.md` izin kontrolü.

### cinecode'a

cinecode'a tam bir brif verilirse soru sormadan taslağa geçer. Paket:

```
DEVİR → cinecode
Mod:           Hızlı (tek dosya, aynı gün) / Film (aşamalı onay)
Amaç:          Reklam ve ürün
Fikir:         <onaylı konsept, tek paragraf>
Vuruşlar:      <senaryodaki zaman kodlu satırlar: ne olur, ne zaman>
Sözler:        <seslendirme ve ekrandaki yazılar, aynen>
Süre / oran:   <ör. 15 sn; 9:16 ana, 1:1 ve 16:9 sürümler>
Marka:         renkler (hex), yazı tipleri, logo dosyası (SVG/PNG), CTA cümlesi, web adresi / hesap
Müzik:         açık lisanslı kayıt / müşterinin lisanslı parçası / kodla yazılmış / yok
Kendi çekimi:  <varsa dosyalar; kendi çekimini kurgulama modu>
Teslim:        MP4, -14 LUFS; yasal ibare ve AI ibaresi son kartta (gerekiyorsa)
```

### Remotion'a

```
DEVİR → Remotion (remotion:remotion-best-practices ile başla)
Şablon:        <sahne yapısı: kanca / ürün / fiyat / CTA; süre; oranlar>
Veri tablosu:  <CSV/JSON alanları: urun_adi, fiyat, gorsel, renk, cta, yasal_ibare ...>
Sürüm sayısı:  <ör. 20 ürün × 3 oran = 60 video>
Altyazı:       remotion:remotion-captions (Türkçe karakter kontrolü)
Çıktı:         remotion:remotion-render; MP4 H.264, -14 LUFS
Lisans:        ajans 3 kişiyi geçiyorsa Remotion şirket lisansı gerekli
```
Toplu çıktıdan önce **bir örnek sürümü** göster ve onay al; 60 videoyu hatalı üretmek zaman kaybıdır.

### İnsan kurgucuya / çekim ekibine

Brif, onaylı senaryo, storyboard, plan listesi, marka dosyaları, müzik lisansı, oyuncu ve mekan izin formları (`hukuk-etik.md`), teslim ölçüleri ve teslim kontrol listesi (`teslim-kontrol.md`). Sohbette çalışıyorsan bunları tek bir kopyalanabilir metin olarak ver.

## 5. Ortama göre üretim

- **Sohbet (claude.ai, telefon), üretim aracı yok:** Devir paketini ve üretim istemlerini kopyalanmaya hazır ver; maliyeti tahmin olarak yaz; kullanıcı üretimi ilgili sitede kendisi yapar. Hangi beceriyi kullanacağını söyle ("Bu planlar için karevoya-seedance-tr kurallarıyla istem yazdım").
- **Higgsfield bağlı:** `karevoya-seedance-tr` akışıyla, her harcama ayrı onaylı üretim.
- **Claude Code:** cinecode ve Remotion yerelde çalışır (Node, Python, ffmpeg gerekir; kurulum kontrolünü o beceriler yapar). Çıktılar proje klasörüne.
