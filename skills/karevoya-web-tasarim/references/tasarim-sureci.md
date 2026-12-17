# Tasarım süreci: iki geçiş

Kalıp görünüm koddan önce, ilk renk ve yerleşim kararında doğar. Bu yüzden süreç iki geçişlidir:

1. **1. geçiş (kod yok):** konunun dünyası → token planı → plana karşı kontrol → yapımcı onayı
2. **2. geçiş (kod):** ana sayfayı kur → ekran görüntüsü al → eleştir → düzelt → diğer sayfalar → denetim

## Konunun dünyası (6-8 madde)

Markanın kendi işinden somut şeyler. Soyut sıfat ("yenilikçi", "dinamik") yazılmaz.

Örnek (bir fırın için): un çuvalının dokusu, taş fırının ağzı, sabah 05.00, kraft kâğıt, ekmek bıçağının izi, "ekşi maya", tezgâhtaki tebeşir fiyat tahtası.

Soru: "Bu markanın dünyasında en karakteristik tek şey ne?" Hero onunla açılır.

## Token planı şablonu

```
SİTE: <ad>            TARİH: <gg.aa.yyyy>       DİLLER: TR, EN
TEK ANA İŞ: <ziyaretçinin yapması istenen tek şey>
YÖN (yapımcının cevabı): <0. adımdaki cevap>

RENKLER (4-6, her birinin işi)
  zemin      #......   <ne için>
  metin      #......   <zemin üstünde kontrast: x:1>
  ikincil    #......   <yardımcı metin; renkli zeminde griye değil zeminin tonuna çekilir>
  vurgu      #......   <yalnız nerede kullanılacak>
  (+1-2)     #......

YAZI
  başlık: <aile, ağırlık>  — Türkçe karakter testi: geçti / kaldı
  metin : <aile, ağırlık>  — gövde 16-18 px, satır 65-75 karakter
  lisans: <OFL / ticari / kendi barındırma>

ÖLÇÜLER
  boşluk ölçeği: 4 / 8 / 16 / 24 / 40 / 64 / 104
  ızgara: <ör. 12 sütun masaüstü, 4 sütun telefon>  hizalama: <sol / asimetrik ...>

HAREKET (tek kurgulanmış an)
  nerede: <ör. ilk açılışta logo girişi>
  süre: <≤ 5 sn ya da durdur düğmesi>
  hareketi azalt açıkken: <ör. yalnız poster>
  geri kalan her şey: hareketsiz ya da çok hafif

İLKELER (bu siteye özgü 3 cümle)
  1. ...
  2. ...
  3. ...

KALIP KONTROLÜ (3. adımda doldurulur)
  değiştirilen: <madde> → <yerine ne> (neden)
```

## ASCII yerleşim örneği

Yalnızca kutuların yerini ve öncelik sırasını gösterir; renk ve yazı tipi yok.

```
TELEFON 375                     MASAÜSTÜ 1440
+---------------------+         +--------------------------------------------+
| logo          menü  |         | logo                           menü  TR|EN |
+---------------------+         +--------------------------------------------+
|                     |         |                                            |
|   [karakteristik    |         |   [karakteristik görüntü, ekranın 2/3'ü]   |
|    görüntü]         |         |                          kısa cümle        |
|                     |         |                          [izle →]          |
| kısa cümle          |         +--------------------------------------------+
| [izle]              |         |  yapım 1 (büyük)       | yapım 2  | yapım 3|
+---------------------+         +--------------------------------------------+
| yapım 1             |
| yapım 2             |
+---------------------+
```

Bu örnek yalnız biçimi gösterir; bir tasarım önerisi değildir.

## Planı kontrol etme (3. adım)

Her soruya "evet" ise o kısmı değiştir:

1. Bu planı, adı değiştirilmiş başka bir sektördeki bir site de kullanabilir mi?
2. Renklerden biri [kalip-tasarim-izleri.md](kalip-tasarim-izleri.md) listesindeki bir kombinasyon mu?
3. Hero "büyük başlık + küçük etiket + istatistik/rozet" mi?
4. Aynı boyutta üç kart + ikon + kısa cümle bölümü birden fazla kez geçiyor mu?
5. Her bölüm aşağıdan süzülerek mi geliyor?
6. Yapımcının daha önce reddettiği bir öğe (renk, düzen, ızgara) geri gelmiş mi?
7. Cesaret birden fazla yere dağılmış mı?

Değişikliği tek satırla yaz. Sonra planı yapımcıya sade dille anlat: "Zemin gerçek siyah, tek renk mor ışık; ilk ekranda logo girişi 5 saniye oynar ve durur; altında yapımlar büyük görsellerle." Teknik ayrıntıyı "Ajans notu"na koy.

## Ekran görüntüsüyle eleştiri (2. geçiş)

1. `site_denetim.py` ile 375 ve 1440 px, TR ve EN görüntüleri al.
2. Önce yalnız görüntülere bak (kodu ve planı okumadan): Gözün ilk gittiği yer doğru mu? Kalıp listesinden bir şey görünüyor mu? Türkçe harfler doğru mu (İ, ı, ş, ğ)?
3. Sonra planla karşılaştır: plandan sapma var mı?
4. Bulguları P0-P3 yaz ([denetim-ve-elestiri.md](denetim-ve-elestiri.md)), düzelt, tekrar çalıştır.
5. Yapımcıya yalnız son hali göster.
