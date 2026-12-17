# A/B test

Çıktı şablonu: [sablonlar.md](sablonlar.md) → "A/B test planı". Açılış sayfası testleri (sayfa tasarımı, form) `karevoya-web-seo` becerisine aittir; bu dosya **reklam** testlerine odaklanır, ama ilkeler aynıdır.

## Dört ilke

1. **Hipotezle başla.** "Bakalım ne olacak" test değildir.
2. **Tek şey değiştir.** Aynı anda başlık, görsel ve kitle değişirse neyin işe yaradığını bilemezsin.
3. **Kuralı önceden koy.** Örneklem büyüklüğünü, süreyi ve kazananı neye göre seçeceğini başlamadan yaz. Erken bakıp "kazandı" diye durdurmak sahte kazanan üretir.
4. **Önemli olanı ölç.** Ana metrik işe bağlı olsun (satış başı maliyet); tıklama oranı yardımcı metrik olabilir.

## Hipotez kalıbı

```
Şunu gördüğümüz için: [gözlem / veri]
Şunu yaparsak: [değişiklik]
Şu olacağını düşünüyoruz: [beklenen sonuç, yön ve mümkünse büyüklük]
Kimde: [kitle]
Doğru olduğunu şundan anlarız: [ana metrik]
```

**Zayıf:** "Taksitli başlık daha iyi olabilir."
**Güçlü:** "Reklam yorumlarında en sık soru 'taksit var mı?' olduğu için, taksiti başlığa taşıyan reklamın, ücretsiz kargo başlıklı kontrol reklamına göre 25-44 yaş kitlede satış başı maliyeti düşüreceğini düşünüyoruz. Ana metrik: satın alma başına maliyet."

## Reklamda ne test edilir (etkisi büyükten küçüğe)

1. Konsept / açı (fayda mı, sosyal kanıt mı, teklif mi)
2. Kanca / başlık
3. Teklif (taksit vs. ücretsiz kargo vs. hediye)
4. Görsel stil (stüdyo fotoğrafı vs. telefonla çekilmiş, video vs. statik)
5. Gövde metni uzunluğu
6. CTA düğmesi

Küçük bütçede düğme rengi gibi küçük şeyleri test etme; fark görülecek kadar veri birikmez.

## Platformların kendi test araçları

Önce platformun yerleşik aracını kullan, çünkü kitleyi rastgele ve adil böler:

- **Meta:** Reklam Yöneticisi'ndeki A/B testi özelliği. Aynı reklam setinde iki reklamı yan yana koymak "gerçek" test değildir: Meta bütçeyi daha iyi görünene kaydırır, iki reklam farklı insanlara gösterilir. Bu yöntem fikir taramak için iyidir, kesin sonuç için değil.
- **Google Ads:** Deneyler (Experiments) bölümü: kampanya taslağı ve deney ile teklif stratejisi, açılış sayfası vb. test edilir. RSA içindeki başlıklar zaten Google tarafından karıştırılır; varlık (asset) raporu yön gösterir ama A/B testi değildir.
- **TikTok:** Ads Manager'daki Split Test özelliği.

## Örneklem ve süre

Kaba başvuru tablosu (her varyant için gereken ziyaretçi/tıklama; %95 güven, %80 güç, iki yönlü):

| Mevcut dönüşüm oranı | %10 iyileşme | %20 iyileşme | %50 iyileşme |
|---|---|---|---|
| %1 | ~160.000 | ~43.000 | ~7.700 |
| %3 | ~53.000 | ~14.000 | ~2.500 |
| %5 | ~31.000 | ~8.200 | ~1.500 |
| %10 | ~15.000 | ~3.800 | ~690 |

İyileşme göreceli: %3'ten %3,6'ya çıkmak %20 iyileşmedir. Kendi hesabın için ücretsiz örneklem hesaplayıcıları kullan (Evan Miller'ın hesaplayıcısı gibi).

**Bu tablo küçük bütçeler için ne demek:** Aylık birkaç bin TL bütçeyle %10'luk farkları kanıtlamak çoğu zaman mümkün değildir. Bu yüzden:
- Büyük farklar yaratacak cesur değişiklikleri test et (farklı konsept, farklı teklif).
- Satış yerine daha sık olan bir ara metrikte karar ver (tıklama oranı, sepete ekleme), ama bunun satışla aynı yönde gittiğini sonra kontrol et.
- Sonucu "kesin kazanan" değil "işaret" olarak raporla.

**Süre:** En az bir tam hafta (hafta içi/hafta sonu farkı) ve önceden belirlenen örneklem. Test sırasında bütçeyi, kitleyi, reklamları değiştirme.

## Sonucu okuma

1. Örnekleme ulaşıldı mı? Ulaşılmadıysa sonuç ön bulgudur.
2. Fark istatistiksel olarak anlamlı mı? Platformun gösterdiği "güven" skorunu ve aralığı raporla.
3. Fark iş açısından anlamlı mı? %2'lik bir iyileşme bütçeyi değiştirmeye değer mi?
4. Yardımcı metrikler aynı yönde mi? (Tıklama arttı ama satış düştüyse kanca yanıltıcı olabilir.)
5. Koruma metrikleri kötüleşti mi? (İade oranı, şikâyet, olumsuz yorum)
6. Segment farkı var mı? (Mobil/masaüstü, yaş.) Önceden planlanmamış segment bulguları yeni bir testle doğrulanmalı.

| Sonuç | Ne yapılır |
|---|---|
| Anlamlı kazanan | Etki büyüklüğünü ve koruma metriklerini kontrol et, sonra uygula (uygulama = ajansın kararı ve onayı) |
| Anlamlı kaybeden | Kontrolü koru, nedenini not et |
| Anlamlı fark yok | "Fark yok" da bir öğrenmedir. Testi anlamlı çıkana kadar uzatma; yeni bir hipotez kur |
| Karışık sinyal | Veri kalitesini ve takibi kontrol et |

## Test kaydı

Her testi kaydet; aynı şeyi altı ay sonra yeniden test etmemek için:

```
## Test: [ad]
- Tarih aralığı:
- Hipotez:
- Kontrol / varyant (görsel veya metin):
- Ana metrik ve sonuç (örneklem, fark, güven):
- Karar:
- Öğrenilen:
```

Dosya erişimi varsa: `musteriler/<musteri-adi>/reklam/test-kaydi.md`.

## Sürekli test alışkanlığı

Bir fikir: hesapta her zaman en az bir test çalışsın (kreatif, teklif veya kitle). Hipotezleri önceliklendirmek için basit puanlama: **Etki** (1-10) × **Güven** (1-10) × **Kolaylık** (1-10); en yüksek puanlı önce.
