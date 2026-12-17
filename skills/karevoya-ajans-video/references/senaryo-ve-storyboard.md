# Senaryo, storyboard ve plan listesi

İş akışının 3. ve 4. adımları.

## 1. Senaryo şablonu (zaman kodlu)

Üç sütun her zaman yazılır. Zaman kodu `0:00–0:03` biçiminde. Seslendirme (dış ses) `DIŞ SES:`, karakter konuşması `AD:` ile başlar.

```
SENARYO: <Müşteri> / <Proje> / <Sürüm: 15 sn, 9:16>        Taslak no: 1

| Zaman      | Görüntü                                   | Ses / diyalog                                   | Ekrandaki yazı           |
|------------|-------------------------------------------|-------------------------------------------------|--------------------------|
| 0:00–0:03  | KANCA. Yakın plan: boş fincan, saat 8:55. | DIŞ SES: "Toplantıya beş dakika var."           | Kahvesiz sabahlara son   |
| 0:03–0:08  | Orta plan: Elif kapsülü makineye atar,    | Makine sesi. ELİF: "Otuz saniye, yeter."        | 30 saniyede taze kahve   |
|            | kahve akar.                               |                                                 |                          |
| 0:08–0:12  | Elif fincanla toplantıya girer, gülümser. | DIŞ SES: "Ofisine bir makine, sabahına bir mola."|                          |
| 0:12–0:15  | Son kart: ürün + logo + CTA.              | DIŞ SES: "Profildeki linkten ilk kutu indirimli."| İlk kutu %20 indirimli*  |
|            |                                           |                                                 | *Kampanya koşulları ...  |

Müzik: <kaynak ve lisans>   Ses efektleri: <liste>   Kelime sayısı: 24 (15 sn için uygun)
```

### Süre ve kelime hesabı

Konuşma hızı videonun en sık bozulan yeridir: çok kelime yazılırsa ya seslendirmen koşturur ya video uzar.

| Süre | İnsan seslendirme (≈2–2,5 kelime/sn) | AI konuşması (Seedance, ≤2 kelime/sn) |
|---|---|---|
| 6 sn | 10–12 kelime | 8–10 kelime |
| 15 sn | 25–32 kelime | 20–25 kelime |
| 30 sn | 55–65 kelime | 45–55 kelime |
| 60 sn | 110–130 kelime | 90–110 kelime |

Kancaya, sessiz anlara ve son karta zaman bırak; hesap üst sınırdır, hedef değil.

## 2. Doğal, konuşulan Türkçe

Senaryo okunmak için değil, **söylenmek** için yazılır. Sesli okuyunca takılan cümle, ekranda da takılır.

- **Kısa cümle.** Bir cümle, bir fikir. Yan cümleli uzun yapılar konuşmada kaybolur.
- **Hitap baştan seçilir:** "sen" mi "siz" mi, marka profilindeki tona göre; video boyunca değişmez.
- **Çeviri kokan kalıplardan kaçın:** "X değil, Y" sloganları, "adeta", "peki ya...?", "hayal edin ki", "bir adım öne çıkın", "deneyimleyin". Bunlar yapay ve reklamvari duyulur.
- **Rakamlar söylendiği gibi:** Seslendirme metninde "%20" değil "yüzde yirmi"; ekrandaki yazıda "%20". AI modeline verilen replikte de söylendiği gibi yaz.
- **Marka ve ürün adlarının okunuşu:** Yazılışı okunuşundan farklıysa senaryoya okunuşu ekle: `Nestlé (okunuşu: nesle)`. Seslendirmen ve AI aynı biçimde söylesin.
- **Yöresel ağız ve argo** yalnızca marka tonu istiyorsa ve hedef kitle tanıyorsa; abartı karikatüre döner.
- **Yasak ve kaçınılan kelimeler** marka profilinden kontrol edilir.
- **Söz ile yazı aynı olmasın:** Ekrandaki yazı sesi kopyalamaz; ya özetler ya ek bilgi verir (altyazı hariç).
- **İddia içeren her cümle** için kanıt sorulur (`hukuk-etik.md`).

Senaryoyu teslim etmeden önce bir kez "sesli okuyormuş gibi" kendin gözden geçir: nefes nerede alınıyor, hangi kelime yanlış vurgulanabilir, hangi cümle iki kez okunmak zorunda kalınıyor.

## 3. Video türüne göre yapılar

| Tür | Tipik süre | Yapı | Not |
|---|---|---|---|
| Reklam filmi (sosyal) | 15 sn (+ 6 sn kısa sürüm) | Kanca (0–3) → sorun/an (3–8) → ürün çözümü (8–12) → CTA + son kart (12–15) | 6 sn sürüm: kanca + ürün + logo; tek fikir |
| Reklam filmi (30 sn) | 30 sn | Kanca → kurulum → dönüm → kanıt → CTA | TV'ye gidecekse RTÜK kuralları (`hukuk-etik.md`) |
| Ürün videosu | 15–45 sn | Ürünün en iyi anı (kanca) → 2–3 kullanım anı → tek kanıt → CTA | Ürün birebir görünmeli; AI ürünü bozabilir (`uretim-yolu.md`) |
| Tanıtım / marka filmi | 45–90 sn (+ 15 sn kesit) | Kim olduğumuz → neden yapıyoruz → nasıl (ustalık, insanlar) → davet | Uzun sürümden sosyal medya için kısa kesitler planla |
| Reels / TikTok / Shorts reklamı | 9–30 sn | Kanca → değer → CTA; doğal, "reklam gibi durmayan" dil | Dikey, altyazılı, güvenli alanlı |
| Explainer (anlatıcı) | 45–90 sn | Sorun → neden önemli → çözüm adım adım → sonuç → CTA | Kinetik tipografi ve infografik için cinecode / Remotion |
| Maskot / karakter videosu | 15–30 sn bölümler | Karakterin tanınır bir alışkanlığı → durum → espri / çözüm → marka | Karakter kartı (görünüş, ses, söz kalıbı) bir kez yazılır ve her bölümde aynen kullanılır |

### Maskot ve karakter kartı

Maskotlu işlerde süreklilik her şeydir. İlk videodan önce bir karakter kartı yaz ve `musteriler/<musteri-adi>/` altında sakla:

```
KARAKTER KARTI: <Ad>
Görünüş:     <boy, renk, kıyafet, ayırt edici ayrıntı; referans görsel dosyası>
Kişilik:     <3 sıfat + bir alışkanlık>
Ses:         <yaş, cinsiyet, ton, enerji; ses örneği dosyası (izinli ya da üretilmiş)>
Söz kalıbı:  <tekrar eden bir cümle varsa>
Yapmaz:      <markaya zarar verecek davranışlar>
Stil:        <2D çizgi / 3D / kil animasyon vb.; her istemde aynı ifade>
```

Maskot gerçek bir kişiye, ünlüye ya da başka markanın karakterine benzememeli (`hukuk-etik.md`).

## 4. Storyboard

Storyboard, senaryonun plan plan görsel tarifidir. Sohbette metin olarak verilir; görsel kare gerekiyorsa üretim yolunda ayrıca planlanır ve ücretliyse onaylanır.

```
PLAN 3  |  0:08–0:12  |  4 sn
Ölçek:    Orta plan (bel üstü)
Kamera:   Yavaş takip (yalnızca bir hareket)
Görüntü:  Elif fincanı elinde, toplantı odasının kapısından girer; masadakiler başını kaldırır.
          Elif kadrajın solunda, kapı sağda.
Ses:      DIŞ SES: "Ofisine bir makine, sabahına bir mola."  Ortam: hafif ofis uğultusu.
Yazı:     yok
Kaynak:   Elif karakter görseli (img-elif.png), ofis mekan görseli (img-ofis.png)
Not:      Fincan hep sağ elde (süreklilik).
```

İyi storyboard kuralları:
- **Bir planda tek kamera hareketi.** Aynı planda hem yaklaşma hem dönme AI'da da çekimde de karmaşa yaratır.
- **Yan yana planlar aynı ölçekte olmasın** (yakın → orta → geniş değişsin); yoksa kesme atlama gibi görünür.
- **Sağ/sol ve sabit bir nesneye göre yer** yaz; karakterlerin yer değiştirmesini önler.
- **Her planın sonunda ne göründüğünü** yaz; sonraki plan oradan başlar.

## 5. Plan listesi (çekim / üretim listesi)

Plan listesi, üretimi yapan kişinin ya da becerinin iş listesidir. Gerçek çekimde kameramana, AI üretiminde `karevoya-seedance-tr`'ye, kodla üretimde `cinecode`'a gider.

```
PLAN LİSTESİ: <Proje>   Oran: 9:16   Toplam: 15 sn

| No | Süre | Ölçek / kamera     | İçerik (kısa)                 | Konuşan / replik          | Yol             | Kaynaklar            | Durum   |
|----|------|--------------------|-------------------------------|---------------------------|-----------------|----------------------|---------|
| 1  | 3 sn | Yakın / sabit      | Boş fincan, saat 8:55         | Dış ses                   | karevoya-seedance-tr | img-fincan.png       | Bekliyor|
| 2  | 5 sn | Orta / sabit       | Kapsül, kahve akıyor          | ELİF: "Otuz saniye, yeter."| karevoya-seedance-tr| img-elif, ses-elif   | Bekliyor|
| 3  | 4 sn | Orta / takip       | Toplantıya giriş              | Dış ses                   | karevoya-seedance-tr | img-elif, img-ofis   | Bekliyor|
| 4  | 3 sn | Son kart           | Ürün + logo + CTA + ibare     | Dış ses                   | cinecode        | logo.svg, urun.png   | Bekliyor|

Dış ses kaydı: <insan seslendirmen / üretilmiş ses>   Müzik: <kaynak + lisans>   Altyazı: cinecode / Remotion ile
```

"Yol" sütunu karma üretimi görünür kılar; "Durum" sütunu revizyonda yalnızca değişen planların yeniden üretilmesini sağlar (bu doğrudan para tasarrufudur).
