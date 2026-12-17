# Kalıp tasarım izleri ve en alt kalite çizgisi

Bu liste, bir sitenin "şablondan çıkmış" ya da "yapay zekâ yapmış" gibi görünmesine yol açan işaretleri toplar. Planı (1. geçiş) ve ekran görüntülerini (2. geçiş) bu listeyle tara. Marka brifi açıkça bir maddeyi istiyorsa brif kazanır; bunu plana "marka zorunluluğu" diye yaz (Karevoya için bkz. SKILL.md, marka istisnası).

## A. Renk ve yüzey

- Krem zemin + serif başlık + kiremit/terracotta vurgu (`#D97757` civarı)
- Neredeyse siyah zemin (`#0B0B0B`, `#111`) + tek asit yeşili ya da cıvıl turuncu vurgu
- Mordan maviye gradyan, gradyan metin
- Süs olarak cam efekti (buzlu kart), bulanıklık, parlayan soyut 3B şekiller
- Renkli zemin üstünde gri metin (yardımcı metin zeminin tonundan türetilmeli)
- Bir kutunun bir kenarına renkli şerit
- Açık ya da koyu temayı sektöre göre seçmek ("teknoloji = koyu"); sitenin kullanıldığı ortama göre seçilir

## B. Yazı

- Her şeyde Inter (ya da sistem fontu) — bilinçli seçim yok
- Impact, Arial Black gibi sistem gösteri fontları
- Başlık üstünde küçük, geniş aralıklı BÜYÜK HARF etiket ("eyebrow") — en kesin yasak
- Başlıkta tek kelimeyi renkle vurgulamak
- "A · B · C" ya da "KELİME — parça" başlık süsleri
- Etiketlerde gereksiz monospace yazı
- Bağlantıların sonuna otomatik "→"
- Sırası olmayan içerikte 01 / 02 / 03 numaraları
- Uzun metin satırı (65-75 karakteri aşan), tam ekran genişliğinde paragraf

## C. Düzen

- Büyük rakam + küçük etiket + istatistik + gradyan vurgu "hero"su
- Aynı boyutta ikon + başlık + kısa metin kart ızgarası, sayfada tekrar tekrar
- İç içe kartlar (kart içinde kart)
- Her şeyin ortaya hizalanması
- Gazete gibi ince çizgilerle bölünmüş "broadsheet" görünüm (marka istemedikçe)
- shadcn/ui, Magic UI gibi kütüphanelerin varsayılan görünümü (yeniden stillenmemiş)
- Otomatik dönen slider

## D. Hareket

- Her bölümün aşağıdan süzülerek gelmesi (fade + slide up) — tek başına "yapay zekâ işi" izlenimi verir
- Birden fazla "gösteri anı"; cesaret tek yerde harcanır
- `transition: all`, yerleşim özelliklerini (width, top, margin) canlandırmak
- Durdurulamayan, 5 saniyeden uzun ya da sonsuz döngülü hareket

## E. İçerik ve ikon

- İkon yerine emoji ya da Unicode sembol
- Karışık ikon aileleri (tek aile, tek çizgi kalınlığı: ör. Lucide)
- Stok fotoğraf (el sıkışan takım elbiseliler, laptoplu masa)
- "Geleceği birlikte inşa ediyoruz" gibi her markaya uyan başlık (metin kuralları: `karevoya-web-seo`)
- Lorem ipsum, örnek telefon, demo logo

## En alt kalite çizgisi (her teslimde)

- [ ] Gövde metni kontrastı ≥ 4,5:1, büyük metin ≥ 3:1
- [ ] Gövde satır uzunluğu 65-75 karakter; gövde 16 px'ten küçük değil
- [ ] Gösteri başlığı en fazla ~6rem; harf aralığı -0.04em'den sıkı değil
- [ ] En fazla iki yazı ailesi, Türkçe karakterleri eksiksiz (latin-ext alt kümesi), kendi sunucumuzdan
- [ ] Tek kurgulanmış hareket anı; hızlı başlayıp yavaşlayan (ease-out) eğri
- [ ] Hareketi azalt tercihine uyuluyor
- [ ] Klavye odak çerçevesi görünür; tarayıcı yüzeyleri temalı (seçim rengi, imleç, kaydırma çubuğu, `color-scheme`)
- [ ] Telefonda yatay taşma yok, dokunma hedefleri ~44 px
- [ ] Gerçek görsel; görsellerde Türkçe alt metin
- [ ] Bitince bir süs çıkarıldı
