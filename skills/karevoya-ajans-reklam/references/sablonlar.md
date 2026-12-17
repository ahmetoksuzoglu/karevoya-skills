# Çıktı şablonları

Her şablonu doldururken: rakamlar ya kullanıcı verisi ya da "tahmin" etiketli; eksikler `[EKSİK: ...]`, kanıt gerekenler `[GEREKLİ: ...]`. Dosya erişimi varsa `musteriler/<musteri-adi>/reklam/YYYY-AA-GG-<is-adi>.md` olarak kaydetmeyi öner; yoksa sohbette kopyalanabilir blok olarak ver.

---

## 1. Kampanya planı

```markdown
# Kampanya Planı: [Marka] – [Kampanya adı]
Hazırlayan: [Ajans] · Tarih: [GG.AA.YYYY] · Onay veren: [marka profilindeki kişi]

## 1. Amaç
- İş hedefi: [ör. Aralık'ta online nevresim satışını artırmak]
- Kampanya hedefi (platformda seçilecek): [Satış / Potansiyel müşteri / Mesaj / Trafik / Bilinirlik]
- Başarı ölçüsü: [ör. Satış başı reklam maliyeti ≤ X TL] (hedef CPA/ROAS kaynağı: [müşteri / başabaş hesabı])

## 2. Teklif ve mesaj
- Ürün/teklif: [ör. Pamuk saten takımlarda ücretsiz kargo + 6 taksit]
- Kampanya tarihleri: [başlangıç – bitiş]
- Ana mesaj (tek cümle):
- Test edilecek açılar: [1) ... 2) ... 3) ...]

## 3. Hedef kitle
- Kim: [yaş, şehir, ilgi, dert]
- Platformdaki kurgu: [ör. Meta: Türkiye, 25-54, geniş; kimlik kelimeleri kreatifte]
- Yeniden pazarlama: [site ziyaretçisi 30 gün, sepet 7 gün]
- Hariç tutulanlar: [son 14 günde satın alanlar, mevcut müşteri listesi (KVKK kontrolüyle)]

## 4. Kanallar
| Kanal | Kampanya türü | Neden |
|---|---|---|
| | | |

## 5. Bütçe dağılımı (TL, KDV [dahil/hariç])
| Kalem | Pay | Günlük | Toplam |
|---|---|---|---|
| | | | |
| **Toplam** | %100 | | |

## 6. Tahmin (kaba, kaynaksız varsayımlarla — sonuç garantisi değildir)
| | Temkinli | Orta | İyimser |
|---|---|---|---|
| Bütçe | | | |
| CPC varsayımı (kaynak: ...) | | | |
| Tıklama | | | |
| Dönüşüm oranı varsayımı (kaynak: ...) | | | |
| Dönüşüm | | | |
| Dönüşüm başı maliyet | | | |
İlk 2-4 haftanın gerçek verisiyle güncellenecektir.

## 7. Takvim
| Tarih | İş | Sorumlu |
|---|---|---|
| | Kreatif ve metin onayı | |
| | Takip testi (piksel/etiket) | |
| | Yayın (ajans uygular) | |
| | Öğrenme dönemi sonu, ilk değerlendirme | |
| | Kreatif yenileme | |
| | Kampanya bitişi ve rapor | |

## 8. KPI ve raporlama
- Ana KPI: [CPA / ROAS / CPL]
- Yardımcı: [CTR, CPM, sıklık, sepete ekleme]
- Rapor: [haftalık, her pazartesi] · Gerçek sayı kaynağı: [sipariş paneli / CRM]

## 9. Ön koşullar ve riskler
- [ ] Dönüşüm takibi doğrulandı
- [ ] Açılış sayfası mobil uyumlu ve hızlı
- [ ] Yasal kontrol listesi tamam
- Riskler: [sezon pahalılığı, stok, kargo kesim tarihi]

## 10. Onay bekleyen kararlar
- [ ] Toplam bütçe: ____ TL ([dahil/hariç] KDV), [tarih aralığı]
- [ ] Kreatifler ve metinler
```

---

## 2. Reklam metni paketi

```markdown
# Reklam Metni Paketi: [Marka] – [Kampanya]
Hitap: [sen/siz] · Ton: [profilden] · Karakter sayıları parantez içinde

## Açılar
1. [Açı adı]: [neden tıklasın]
2. ...

## Meta (Instagram/Facebook) — Feed / Reels
| # | Açı | Birincil metin (görünen ~125) | Başlık (27-40) | CTA düğmesi |
|---|---|---|---|---|
| 1 | | "..." (__) | "..." (__) | Alışveriş Yap |
| 2 | | | | |
| 3 | | | | |
(3-5 varyasyon)

## Google Arama (RSA)
Reklam grubu yapısı: ...
Negatif kelimeler (≥8, kampanya / grup düzeyi): ...
Site bağlantıları (≥4): Metin (≤25) | Açıklama 1 (≤35) | Açıklama 2 (≤35) | URL
Ek bilgiler (≥4, ≤25): ...
RSA 1 — [reklam grubu]
  Son URL: https://...
  Yol 1 (≤15): ...  Yol 2 (≤15): ...
  Başlıklar (15, ≤30):
    1. ... (__)
    ...
    15. ... (__)
  Açıklamalar (4, ≤90):
    1. ... (__)
    ...
  Sabitleme: yok

## Google PMax (gerekiyorsa)
Başlıklar (≤30, en az biri ≤15) · Uzun başlıklar (≤90) · Açıklamalar (≤90) · İşletme adı (≤25)

## TikTok
| # | Açı | Reklam metni (~100) | Videodaki ilk cümle (kanca) |
|---|---|---|---|
| 1 | | "..." (__) | "..." |

## Notlar ve kontroller
- Kanıt gereken iddialar: [GEREKLİ: ...]
- Yasal: [taksit/indirim/ücretsiz kuralları kontrol edildi mi]
- Sınırı aşan ve kısaltılanlar: ...
```

---

## 3. Kreatif brif (statik + video)

```markdown
# Kreatif Brif: [Marka] – [Kampanya]
Teslim: [tarih] · Onay veren: [kişi]

## Arka plan
- Kampanya hedefi ve teklif:
- Kime (tek cümle):
- Bu kişinin derdi / isteği (müşterinin kendi kelimeleriyle):
- Rakiplerin reklamlarında gördüğümüz (Meta Reklam Kütüphanesi):

## Konseptler (her biri farklı açı)
### Konsept A: [ad]
- Açı:
- Test hipotezi: [metrik, kontrol, kitle, beklenen yön]
- **Statik:** Görsel: [ne görünüyor] · Görsel üstü yazı (≤7 kelime): "..." · Yerleşim/oran: [4:5 Feed, 9:16 Hikâye]
- **Video (15-30 sn):**
  | Süre | Görüntü | Ekran yazısı | Ses/konuşma |
  |---|---|---|---|
  | 0-3 sn (kanca) | | | |
  | 3-8 sn (sorun) | | | |
  | 8-20 sn (çözüm) | | | |
  | 20-25 sn (kanıt+teklif) | | | |
  | 25-30 sn (çağrı) | | | |
- Metin eşleşmesi: [reklam metni paketindeki # numarası]

### Konsept B: ...

## Zorunlular
- Logo, renkler, yazı tipi: [marka profili]
- Yasal zorunlu bilgiler: [ör. toplam fiyat + taksit sayısı + taksit tutarı; kampanya tarihleri]
- Altyazı: evet · Güvenli alan (9:16): üst %14, alt %35, yanlar %6 boş
- Yapay zekâ karakter kullanılıyorsa belirtme etiketi

## Yapılmayacaklar
- [ör. stok fotoğraf yüz, belgesiz "en iyi" iddiası, rakip logosu]

## Teslim formatı
| Yerleşim | Oran | Çözünürlük | Adet |
|---|---|---|---|
| Instagram/Facebook Feed | 4:5 | 1440×1800 | |
| Reels/Hikâye/TikTok | 9:16 | 1440×2560 | |

Video üretimi: `karevoya-ajans-video` · Türkçe konuşmalı yapay zekâ videosu: `karevoya-seedance-tr`
```

---

## 4. A/B test planı

```markdown
# A/B Test Planı: [Marka] – [Test adı]

- Gözlem/veri: 
- Hipotez: Şunu yaparsak [değişiklik], [kitle] içinde [ana metrik] [artar/azalır], çünkü [gerekçe].
- Değişken (tek): [başlık / görsel / teklif / kitle]
- Kontrol (A): 
- Varyant (B): 
- Ana metrik: 
- Yardımcı metrikler: 
- Koruma metrikleri (kötüleşmemeli): [iade oranı, olumsuz yorum]
- Araç: [Meta A/B testi / Google Ads Deneyler / TikTok Split Test]
- Bütçe ve bölüşüm: [TL, %50/%50] — onay bekliyor
- Örneklem hedefi / süre: [varyant başına __, en az 7 gün]
- Bitiş kuralı: [örneklem dolunca veya __ tarihinde; erken durdurma yok]
- Karar kuralı: [B, A'ya göre ana metrikte anlamlı ve ≥ %__ iyiyse B'ye geçilir]
- Sonuç (test bitince): örneklem, fark, güven aralığı, karar, öğrenilen
```

---

## 5. Haftalık rapor (müşteriye gidecek, sade Türkçe)

```markdown
# [Marka] Reklam Raporu · [GG.AA] – [GG.AA.YYYY]

**Özet:** Bu hafta reklamlardan [__] [sipariş/form] geldi. [Sipariş] başına reklam maliyeti [__ TL] (hedef: [__ TL]) 🟢/🟡/🔴

| | Bu hafta | Geçen hafta | Değişim |
|---|---|---|---|
| Harcama (TL) | | | |
| [Sipariş/form] (kaynak: [sipariş paneli]) | | | |
| [Sipariş] başı maliyet (TL) | | | |
| 1 TL reklama karşılık ciro (ROAS) | | | |
| Reklamı görenlerin tıklama oranı | | | |

**Ne değişti, neden?**
1. [Değişim] — olası neden: [...] (güven: yüksek/orta/düşük)
2. ...

**Gelecek hafta**
- [BEKLE/DÜZELT/TEST ET/İNCELE]: [ne] — [neden, bir cümle]
- ⚠ Onayınızı bekleyen: [ör. Meta bütçesini günlük 500 TL'den 600 TL'ye çıkarmak (aylık yaklaşık +3.000 TL)]

**Not:** Platform rakamları sipariş panelinden farklı olabilir; resmi sayı olarak [sipariş paneli] esas alınmıştır. Son 2-3 günün verisi gecikmeli tamamlanır.
```

(Emoji renk işaretleri marka tonuna uymuyorsa "Yeşil/Sarı/Kırmızı" yaz.)

İç kullanım için ek (müşteriye gitmez): Gerçekler / Tahminler / Eksik veri listesi ve altı soruluk kontrolün notları ([raporlama.md](raporlama.md)).

---

## 6. Aylık rapor (müşteriye gidecek)

```markdown
# [Marka] Aylık Reklam Raporu · [Ay YYYY]

## Bir bakışta
- Toplam reklam harcaması: [__ TL] ([dahil/hariç] KDV)
- Reklamlardan gelen [sipariş/form]: [__] (kaynak: [...])
- [Sipariş] başı maliyet: [__ TL] · Hedef: [__ TL] · Durum: [Yeşil/Sarı/Kırmızı]
- Toplam yeni müşteri başına reklam maliyeti (tüm kanallar): [__ TL]

## Kanallara göre
| Kanal | Harcama | [Sipariş] (platformun bildirdiği) | Maliyet | Not |
|---|---|---|---|---|
Not: Platformlar aynı satışı birden fazla kez kendine yazabilir; bu sütunların toplamı gerçek sipariş sayısından fazla olabilir.

## En iyi çalışan reklamlar
1. [Görsel/metin özeti] — [metrik]
2. ...

## Öğrendiklerimiz
- [Test: ... → sonuç]
- [Hangi mesaj tuttu, hangisi tutmadı]

## Gelecek ay önerileri
| Öneri | Neden | Bütçe etkisi (TL) | Onay |
|---|---|---|---|
| | | | Bekliyor |

## Sezon notu
[ör. Kasım indirimleri ve yılbaşı: kreatif hazırlığı __ tarihine kadar]
```
