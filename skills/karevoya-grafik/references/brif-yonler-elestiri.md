# Brif, 3 yön, eleştiri testleri

## 1. Brif (tek sayfa)

```markdown
# Brif — <marka> / <iş adı>   (tarih)
- Mesaj (tek cümle): ...
- İzleyici: kim, nerede görecek (telefon akışı, dükkân camı, masa üstü)
- Format ve ölçü: (ör. Instagram 1080×1350 + story 1080×1920; A5 menü)
- Metin (müşteriden, harfi harfine): başlık / alt metin / çağrı / zorunlu bilgiler
- Görsel malzeme: müşterinin fotoğrafı var mı (asıl boyutta), logo dosyası (SVG/PDF tercih)
- Başarı testi: "3 saniyede ... anlaşılmalı"
- Yasak / dikkat: (kanıtsız iddia, rakip, sağlık beyanı, çocuk ...)
- Teslim tarihi ve onay veren kişi
- Müşteriden alınacaklar: (eksik olan her şey burada listelenir)
```

Soru sorma kuralları:
- Bir turda **en fazla 5 soru**; her sorunun yanında **önerilen cevap** olsun ki kullanıcı
  "evet" diyerek geçebilsin. Örnek:
  > 1. Ana ölçü Instagram dikey (1080×1350) olsun mu? *Önerim: evet, story sürümünü de aynı tasarımdan çıkarırım.*
- Marka profilinde ya da önceki işlerde cevabı olanı sorma.
- Kullanıcı yeterince bilgi verdiyse hiç sorma, başla; eksikleri en başta tek listede ver.
- Kullanıcı zevkini anlatamıyorsa A/B sor: iki küçük taslak, "hangisi daha yakın?".
- Referans verirse neyini sevdiğini sor ("Nike gibi" değil, "tek güçlü şekil bütün markayı taşıyor").
- **Metin uydurulmaz.** Fiyat, tarih, adres, kampanya şartı, rakam, müşteri yorumu, ödül:
  verilmediyse şablonda boş bırak, betik görünür `[GEREKLİ: alan]` basar.

## 2. Üç yön (tek mesajda yan yana)

Her yön:
- **Ad** (2–3 kelime) ve **tek cümle fikir**
- **Okuma sırası:** 1., 2., 3. ne görülür, hangi araçla (boyut, renk, konum, boşluk)
- **Renk ve yazı:** tokenlardan hangi roller, hangi font
- **Görsel malzeme:** müşteri fotoğrafı / basit vektör çizim / yalnız tipografi / yapay zekâ görseli (fiyatlı, onaylı)
- **Risk:** neyi zayıf (ör. "fotoğraf kalitesi düşükse çöker")
- Önerdiğini ★ ile işaretle.

Üç yön gerçekten farklı olsun: biri tipografi ağırlıklı, biri ürün/fotoğraf ağırlıklı, biri
grafik/illüstrasyon ağırlıklı gibi. Renk değiştirmek yeni yön değildir.
Mümkünse üçünü de `html_gorsel.py` ile küçük taslak olarak çiz ve tek görselde yan yana göster
(Claude Code'da). Sohbette yalnız metinle anlat.

Sınama: başlığı ve logoyu başka bir markanınkiyle değiştirsek yön yine işliyor mu? İşliyorsa
fazla geneldir.

## 3. Tasarım kuralları (kod yazmadan önce)
- Okuma sırasını HTML yorumuna yaz (örnek şablondaki gibi).
- **Her grafikte tek fikir.** İki mesaj varsa iki gönderi (ya da carousel) yap.
- Renk/font yalnız `var(--...)` ile; sabit değer yok.
- En fazla 2 font ailesi, en fazla 3 yazı boyutu kademesi.
- Tek dolu renkli düğme/çağrı.
- Yazı fotoğrafın üstündeyse: sakin bölgeye koy ya da arkasına bant/degrade ekle; betik ölçer.
- Logo marka dosyasından gelir, yeniden çizilmez; en az boşluğuna uyulur.
- Türkçe metin HER ZAMAN HTML'de. Görsel üreticiye (Higgsfield, Canva/Adobe üretici) yazı yazdırılmaz.

## 4. Eleştiri testleri (müşteriye göstermeden önce)

Otomatik (betikler):
| Test | Nasıl | Geçme |
|---|---|---|
| Kontrast | `html_gorsel.py --kontrol` (yazıyı gizler, arkasını ölçer) | Normal yazı 4,5:1, büyük yazı (≥24 px ya da ≥18,66 px kalın) 3:1 |
| Taşma / kesilme | aynı | Hiç yok |
| Üst üste binen yazı | aynı | Hiç yok |
| Türkçe harf / yedek font | aynı (gerçek kullanılan fontu okur) | Yedek font yok |
| Font ailesi sayısı | aynı | ≤ 2 |
| Doldurulmamış alan | aynı | `[GEREKLİ]` yok |
| Story güvenli alanı | aynı (9:16'da) | Uyarı yok ya da bilerek |
| Tokenlar | `kontrast_kontrol.py --tokens` | Bütün çiftler geçer |

Gözle (Claude görseli açıp bakar, sonra kullanıcıya da söyler):
1. **3 saniye testi:** görsele 3 saniye bak; mesaj ve marka anlaşıldı mı? Okuma sırası yazdığın gibi mi?
2. **Göz kısma testi:** `_kontrol/*-goz-kisma.png` (bulanık gri). En güçlü leke 1. sıradaki öğe mi? Her şey aynı griye mi karışıyor?
3. **200 px testi:** `_kontrol/*-200px.png`. Telefonda akışta bu boyutta görünür; başlık okunuyor mu?
4. **Çıkarma testi:** her öğe için "bunu silsem ne kaybolur?" Cevap "hiçbir şey" ise sil.
5. **Marka testi:** BRAND.md kurallarına ve karar günlüğüne aykırı bir şey var mı?
6. **Brif testi:** başarı testi cümlesi sağlanıyor mu? Zorunlu bilgiler eksiksiz mi?
7. **Uydurma testi:** müşterinin vermediği rakam, iddia, yorum var mı?

Bulguları önem sırasıyla yaz (yer, kanıt, öneri). Kullanıcı istemeden düzeltmeye başlama;
"şunları düzelteyim mi?" diye sor (otomatik kontrolde kalan maddeleri doğrudan düzelt).

## 5. Logo işleri (müşteri logosu yoksa ya da yenilenecekse)

Yeni logo pahalı ve hukuki bir iştir; önce müşteriyle kapsamı ve bütçeyi konuş.
- Taslak: tipografi ve basit şekillerle SVG olarak kodda çizilir (yapay zekâ görsel üretici
  logoda güvenilmez, telif ve benzerlik riski taşır).
- Müşterinin eski logosu yalnız PNG/JPG ise: `vektor.py` ile taslak SVG, sonra elle düzelt.
- **7 logo testi:** 16 px (favicon) okunur mu, tek renk çalışır mı, ters renk (koyu zemin),
  göz kısma, küçük baskı (kartvizit 12 mm), yerinde görünüm (tabela, ambalaj, profil dairesi),
  ad değiştirme (başka adla da aynı hissi veriyorsa ayırt edici değil).
- Teslim: SVG + PDF + PNG; renkli, siyah, beyaz; ikon (yalnız işaret).
- Tescil: TÜRKPATENT araştırması ve başvuru müşterinin/avukatın işidir; "tescilli" ya da
  "benzersiz" deme.
