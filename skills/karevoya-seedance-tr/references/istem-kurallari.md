# Seedance 2.5 istem kuralları (resmi kaynaklardan, gerekçeleriyle)

Kaynak: BytePlus Seedance 2.5 istem kılavuzu (19 Kasım 2026), Seedance 2.0 istem kılavuzu, resmi `sd25-pe` becerisi (0.1.1). Kural yanında neden önemli olduğu yazıyor; neden'i bilmek, kalıba uymayan bir durumda doğru karar vermeyi sağlar.

## Referanslar
| Kural | Neden |
|---|---|
| `@Image1`, `@Image2`, `@Audio1` — numara yükleme sırasıdır | Model başka adları (ör. "Görsel 1") dosyayla eşleştirmiyor |
| Karakterleri ekrana ilk giriş sırasıyla yükle | Belgede bilinen hata: ilk görünen karakter başka referansla değişiyor |
| Her dosyaya tek, açık görev ver; hangi kısmının kullanılacağını yaz ("yalnızca yüz, saç, kıyafet; arka planı değil") | Aksi halde görseldeki arka plan ya da başka kişi videoya taşınıyor |
| Her kişi bir kez tanımlanır, sonra hep aynı adla çağrılır | Ad değişirse model iki kişi sanıyor (ikiz hatası) |
| Görselin üstüne isim yazma; eşleme istemde olsun | Görseldeki yazıyı videoya basabiliyor |
| Az dosya daha iyi: 1–8 kişi, ses/video 1–5 adet, her biri 5–10 sn | Fazlası öncelik karışıklığı, kişi eksilmesi/çoğalması |
| 5'ten fazla kişide çok görünümlü sayfayı ayrı resimlere böl | Tek resimde çok görünüm kalabalıkta karışıyor |
| Referans resim çıktı çözünürlüğünden büyük olmasın | Büyük yapay zeka resmi çimen/yaprakta "parmak izi" dokusu yapıyor |
| İlk kare: `Use @ImageN as the first frame.` tek cümle, aynen | Yumuşatılırsa ilk kare yalnızca "esin" olur, kadraj kayar |
| Kullanılmayan yüklü dosya varsa 【Unused Assets】 altında say | Yoksa model onu da kullanmaya çalışıyor |

## Akış ve zaman
| Kural | Neden |
|---|---|
| Aşama (Stage) yapısı; her aşamada tek ana değişim ve **bitiş durumu** | Nesnenin kimde olduğu, kişinin nerede olduğu korunur |
| Zaman damgası yalnızca zamanlama gerçekten önemliyse; aralıklar bitişik (0–3, 3–7) | Boşluk ya da aşırı yoğunluk sahne atlamasına/gereksiz kesmeye yol açar |
| Seedance 2.0 zaman damgasını anlamaz, yalnızca "Shot N" anlar | 2.0 kullanılırsa Shot yapısına geç |
| Çok hızlı tekrarlanan hareketi saniyeyle yönetme | Model uygulayamıyor |
| Süre, oran, çözünürlük isteme yazılmaz | Ayarla çelişirse model şaşırıyor |
| Yer, sabit nesneye göre (kapı, masa, depo, tezgah) + sağ/sol | Yalnızca "kadrajın solu" ters dönmeyi önlemiyor |
| Nesne el değiştirirse eski sahibinde olmadığını yaz | Nesne iki elde birden ya da kayboluyor |
| Karmaşık işi tek istemde değil, iki basit işe bölerek yap | Belgede örnekli: tek istemde birleştirince bozuluyor |
| Zor bir hareketi yazıyla değil referans videoyla göster | Yazıyla anlatılan özel efektler rastgele çıkıyor |

## Görüntü
| Kural | Neden |
|---|---|
| Stili açıkça yaz ("2D Japanese anime style", "3D animation", "realistic commercial") | Yazılmazsa gerçekçiye kayıyor |
| Bir planda tek kamera hareketi | İtme + kaydırma + dönme bir arada titreme yapıyor |
| Kamera terimleri doğrudan yazılabilir (wide, medium, close-up, push in, pan, low angle, fixed camera) | Model iyi anlıyor |
| Hareketi vücut parçası + hız + ölçüyle yaz | "Sağ elini yavaşça kaldırıyor" net; "hareketleniyor" değil |
| Duyguyu bedenle anlat; "çılgınca, aşırı şaşkın" gibi kelime yok | Abartılı duygu kelimeleri gözleri parlatıyor |
| Görüntüde olumsuz talimat yerine olumlu tarif | Olumsuz talimat yalnızca altyazı, ses, logo, filigran için işe yarıyor |
| Çelişki olmasın (aynı nesneye iki yer, aynı kişiye iki özellik) | Model ikisinin arasında gidip geliyor |
| Videoda kesin doğru çıkması gereken yazıyı resim olarak ver | Model harfleri karıştırıyor |

## Ses ve diyalog
| Kural | Neden |
|---|---|
| Diyalog `{...}`, efekt `<...>`, müzik `(...)`, altyazı `【...】` | Modelin ayırt ettiği işaretler |
| Her replikte dil: `says in natural Turkish` | Çince/İngilizce dışındaki dillerde zorunlu; Türkçe resmi dil değil |
| Konuşmacıya göre ayrı ayrı yaz: dil + söyleyiş + konuşan + {replik} | Başta tek bir "herkes Türkçe" demek yetmiyor |
| Ses tarifi: "uses the bright, high, cheerful six-year-old girl voice of @Audio1" | Belge: ses benzerliği belirgin artıyor |
| Replik tonu ses örneğinin tonuna yakın olsun | Çok farklı ton sesi kaydırıyor |
| Biçim: `Ela says in natural Turkish, excited: {...}` — konuşan, dil, söyleyiş, replik; sözden sonra kelime tekrarı yok | Kelime tekrarı ve kelimeye ton yükleme altyazı çıkarıyor |
| Dinleyen için "listens with mouth naturally closed" | Yanlış kişinin dudağı oynuyor |
| Replikte dil karıştırma (özel adlar hariç) | Telaffuz bozuluyor |
| Yanlış okunan kelimeyi okunduğu gibi yaz | Belgenin önerdiği çözüm |
| Müzik yasağını başta ve sonda yaz, kelimeleri say (music, BGM, score, instrumental, melody) | Tek "no music" yetmeyebiliyor |
| Seste su, dalga, yankı kelimesi yok | Köpük, yankı, ıslık bozulması yapıyor |
| Altyazı istenmiyorsa "No subtitles appear on screen." | Yine de yüzde yüz önlenemiyor; referans videoda altyazı varsa mutlaka çıkar |

## Uzun klip mi, parça mı (resmi öneri)
- Tek mekandaki konuşma, duygusal ilerleme, tek yolda yürüyüş: **uzun tek parça** (15–30 sn).
- Olay dönemeci, kovalamaca, dövüş, montaj: **ayrı parçalar**, kurguda birleştirme.
- Gerçek üretimde ikisi birlikte kullanılır.
