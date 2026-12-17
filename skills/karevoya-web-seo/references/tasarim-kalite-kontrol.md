# Tasarım Kalite Kontrol Listesi

Amaç: Sayfaların "hazır şablon" ya da "yapay zekâ yapmış" gibi değil, markaya ait ve özenli görünmesi. Jenerik görünüm güveni düşürür; güven düşünce dönüşüm düşer. Bu liste tasarım teslim edilmeden önce veya var olan bir site denetlenirken kullanılır.

Nasıl kullanılır: Her maddeyi **Geçti / Kaldı / Bilinmiyor** diye işaretle. "Kaldı" olanlar için sorun → neden önemli → öneri yaz. Ekran görüntüsü veya canlı sayfa olmadan görsel maddeleri "Bilinmiyor" bırak; tahmin etme.

## 1. Jenerik görünüm işaretleri (en sık "yapay zekâ yapmış" izlenimi verenler)

- [ ] Hazır stok fotoğraf yok veya çok az: el sıkışan takım elbiseliler, kulaklıklı gülümseyen çağrı merkezi çalışanı, beyaz masada laptop. Yerine gerçek ekip, mekân, ürün, iş fotoğrafı.
- [ ] Yapay zekâ ile üretilmiş görsel varsa: el/parmak, yazı, logo, yüz bozulmaları yok; gerçek ürünü yanıltıcı biçimde göstermiyor (ürün görseli gerçek ürünle aynı olmalı).
- [ ] "Üç eşit kart + üç ikon + üç kısa cümle" bölümü sayfada tekrar tekrar kullanılmamış.
- [ ] Her şey ortaya hizalı değil; okuma metni sola hizalı.
- [ ] Varsayılan mor-mavi geçişler, parlayan "cam" kartlar, anlamsız soyut 3B şekiller marka kimliği yerine kullanılmamış.
- [ ] Madde işareti yerine emoji yığını yok.
- [ ] Başlıklar "Geleceği Birlikte İnşa Ediyoruz", "Yenilikçi Çözümler" gibi her markaya uyan cümleler değil (metin kuralları: sayfa-metni.md).
- [ ] Şablondan kalan yer tutucu yok: "Lorem ipsum", "Başlık buraya", örnek telefon (0555 555 55 55), boş sosyal medya ikonları, şablonun demo logosu.
- [ ] İkonlar tek bir aileden, aynı çizgi kalınlığı ve stilde.
- [ ] Sayfanın en az bir yerinde markaya özgü bir görsel fikir var (özel illüstrasyon, ürün detayı, marka dokusu, renk kullanımı).

## 2. Marka tutarlılığı

- [ ] Renkler marka profilindeki renklerle aynı (HEX kodları); 1 ana renk, 1-2 yardımcı, nötrler.
- [ ] Logo doğru sürüm, yeterli boşlukla, bozulmamış oranla; koyu zeminde açık sürüm.
- [ ] Favicon marka logosu (tarayıcı sekmesinde varsayılan ikon değil).
- [ ] Ton görsel dille uyumlu (lüks marka için kalabalık indirim bantları yok gibi).
- [ ] Marka profilindeki "kaçınılan kelimeler" sayfa metninde yok.

## 3. Tipografi

- [ ] **Yazı tipi Türkçe karakterleri eksiksiz destekliyor:** ş, Ş, ğ, Ğ, ı, İ, ç, Ç, ö, Ö, ü, Ü. Birçok dekoratif/başlık fontunda bu harfler yoktur ve tarayıcı yedek fonta düşer; başlıkta harfler farklı görünür. Test cümlesi: "Işığın Üzerinde Çağrı Şöyle Göründü: İğde, Öykü, Ağaç."
- [ ] Web fontu Türkçe karakterleri içeren alt kümeyle yükleniyor (ör. Google Fonts'ta "latin-ext"); sadece "latin" alt kümesi yüklenirse Türkçe harfler eksik kalabilir.
- [ ] `<html lang="tr">` tanımlı. Neden: CSS `text-transform: uppercase` ile "i" harfi Türkçe'de "İ" olmalı; `lang="tr"` olmadan tarayıcı "I" yazar ("İSTANBUL" yerine "ISTANBUL", "KİŞİSEL" yerine "KISISEL"). Heceleme (`hyphens: auto`) de dil koduna bağlıdır.
- [ ] En fazla 2 yazı ailesi (başlık + metin).
- [ ] Belirgin hiyerarşi: H1, H2, H3 ve gövde metni boyut/ağırlık olarak açıkça ayrışıyor.
- [ ] Gövde metni mobilde en az 16 px; satır aralığı rahat (yaklaşık 1,4-1,6).
- [ ] Satır uzunluğu masaüstünde yaklaşık 60-80 karakter; tam ekran genişliğinde uzayan paragraflar yok.
- [ ] Uzun metin bloğu tamamen büyük harfle yazılmamış.

## 4. Düzen ve boşluk

- [ ] Tutarlı boşluk ölçeği (ör. 8'in katları); bölümler arası boşluklar eşit mantıkta.
- [ ] Görsel hiyerarşi: Her ekranda gözün ilk gideceği tek bir öğe var.
- [ ] Kaydırmadan görünen alanda başlık, alt başlık ve ana CTA var; büyük, anlamsız bir "kaydırıcı" (slider) bu alanı işgal etmiyor (otomatik dönen slider'lar genelde görmezden gelinir ve yavaşlatır).
- [ ] Hizalama ızgarası tutarlı; öğeler rastgele kaymamış.
- [ ] Önemli bilgi (telefon, adres, fiyat, kampanya) görselin içine gömülü değil, metin olarak var (hem erişilebilirlik hem SEO ve yapay zekâ okuması için).

## 5. Renk ve erişilebilirlik

- [ ] Metin/zemin kontrastı yeterli: normal metin için en az 4,5:1, büyük metin için 3:1 (WCAG AA). Ücretsiz kontrast denetleyicilerle ölç.
- [ ] Görselin üstündeki yazı okunuyor (gerekirse koyu katman).
- [ ] Bilgi sadece renkle verilmiyor (form hatası kırmızı çerçeve + açıklama metni).
- [ ] Butonlar buton gibi görünüyor; bağlantılar ayırt edilebiliyor.
- [ ] Görsellerin Türkçe alt metni var (dekoratif görseller boş alt metinle).
- [ ] Klavye ile gezinilebiliyor; odak çerçevesi görünür.

## 6. Mobil

- [ ] Gerçek bir telefonda kontrol edildi (sadece tarayıcı küçültme değil).
- [ ] Yatay kaydırma yok; hiçbir öğe ekrandan taşmıyor.
- [ ] Dokunma hedefleri yeterli büyük (yaklaşık 44×44 px) ve birbirine yapışık değil.
- [ ] Telefon numarası `tel:` bağlantılı, WhatsApp butonu çalışıyor.
- [ ] Mobilde ekranın tamamını kaplayan pop-up yok; çerez bandı içeriği tamamen örtmüyor.
- [ ] Menü açılıp kapanıyor, alt menüler erişilebilir.
- [ ] Formlarda doğru klavye açılıyor (telefon, e-posta).

## 7. Hız ve görseller

- [ ] Görseller sıkıştırılmış ve doğru boyutta (WebP/AVIF); 3-5 MB'lık kahraman görseli yok.
- [ ] Ekranın üstündeki ana görsel hızlı yükleniyor; alttakiler tembel yükleniyor.
- [ ] Otomatik oynayan büyük arka plan videosu mobilde yok veya hafif.
- [ ] PageSpeed Insights mobil sonucu kontrol edildi; değerler raporda gerçek ölçümle yazıldı.
- [ ] Düzen kayması yok (görseller yüklenince metin zıplamıyor).

## 8. Güven ve ayrıntı

- [ ] İletişim bilgileri (adres, telefon, e-posta) görünür ve tutarlı; e-ticarette yasal zorunlu bilgiler altbilgide (yasal-uyum-tr.md).
- [ ] Gerçek yorumlar isim/baş harf ve tarihle; sahte görünümlü "5 yıldız, harika!" yığını yok.
- [ ] Telif hakkı yılı güncel (© 2026); eski yıl bakımsız izlenimi verir.
- [ ] Özel 404 sayfası var ve kullanıcıyı ana sayfaya/aramaya yönlendiriyor.
- [ ] Form durumları tasarlanmış: boş, hata, gönderiliyor, başarılı ("Teşekkürler, 1 iş günü içinde sizi arayacağız.").
- [ ] Fiyat biçimi tek tip (ör. "1.250,00 TL" veya "₺1.250"); tarih "22 Kasım 2026"; telefon "+90 (212) 123 45 67".
- [ ] Çerez bandı ve KVKK metinleri tasarımın parçası, sonradan yapıştırılmış gibi durmuyor; "Reddet" ve "Kabul et" eşit görünürlükte (yasal-uyum-tr.md).
- [ ] Kırık bağlantı, eksik görsel, bozuk Türkçe karakter (Ã¼, Ä± gibi kodlama hataları) yok.

## Rapor

Şablon: cikti-sablonlari.md → "Tasarım kalite kontrol raporu". Önce "Kaldı" maddelerinden en çok güven/dönüşüm etkisi olan 3-5 tanesini öne çıkar; her biri için somut öneri (hangi fotoğraf türü, hangi font, hangi renk kodu) ver.
