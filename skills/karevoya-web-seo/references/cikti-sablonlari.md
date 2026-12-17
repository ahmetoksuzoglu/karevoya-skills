# Çıktı Şablonları

Her çıktı aynı iskeletle başlar ve biter:
- **Başta:** Bir satırlık özet (ne yapıldı, en önemli 1-3 öneri) ve varsa teşhis/varsayımlar.
- **Sonda:** "Kontrol edilmesi gerekenler" (`[GEREKLİ: ...]` işaretleri, doğrulanmamış varsayımlar, araçta bakılacak sayılar) ve gerekiyorsa "Ajans notu" (müşteriye gitmeyecek iç notlar).

Sohbet ortamında şablonları doğrudan mesaj olarak ver. Dosya erişimi varsa `musteriler/<musteri-adi>/web/YYYY-AA-GG-<is-adi>.md` olarak kaydetmeyi öner.

## İçindekiler
1. Sayfa metni
2. CRO denetim raporu
3. SEO denetim kontrol listesi
4. Anahtar kelime / içerik planı
5. Schema teslimi
6. Tasarım kalite kontrol raporu
7. Yapay zekâ görünürlük tablosu

---

## 1. Sayfa metni

```markdown
# [Müşteri] – [Sayfa adı] metni
Teşhis: [A boş/jenerik | B gerçek ses var | C nokta düzeltme] – [bir satır kanıt]
Sayfa hedefi: [tek eylem] · Trafik kaynağı: [Google / reklam / Instagram ...] · Hitap: [siz/sen]

## SEO
- URL: /[ascii-slug]
- Meta başlık: [metin] (__ karakter, ≤60)
- Meta açıklama: [metin] (__ karakter, ≤155)
- Ana konu: [ifade] · Yakın varyantlar: [...]

## Ekranın üstü
- H1: [başlık]
- Alt başlık: [1-2 cümle]
- Ana CTA: [buton metni] → [hedef: form / tel: / WhatsApp]
- Kanıt satırı: [gerçek puan/logo] veya [GEREKLİ: ...]

## Bölüm 1 – [H2]
[gövde]

## Bölüm 2 – [H2]
[gövde]

(... sayfa türüne göre bölümler: sorun, çözüm/faydalar, nasıl çalışır, kanıt, SSS, son CTA)

## Son CTA
- Başlık: [...]
- Metin: [...]
- Buton: [...] · Risk azaltıcı: [ör. "Ücretsiz keşif, bağlayıcı değil"]

## Alternatifler
- Başlık A: [...] – Gerekçe: [...]
- Başlık B: [...] – Gerekçe: [...]
- CTA A/B: [...]

## Notlar (seçimlerin gerekçesi, kısa)
- [...]

## Kontrol edilmesi gerekenler
- [GEREKLİ: ...]
```

Nokta düzeltmede (Durum C) bu şablonu kullanma; sadece değişen satırları "Eski → Yeni – gerekçe" biçiminde ver.

---

## 2. CRO denetim raporu

```markdown
# [Müşteri] – [Sayfa] dönüşüm denetimi
Sayfa: [URL] · Hedef: [eylem] · Trafik: [kaynak] · Tarih: [GG Ay YYYY]
Kanıt düzeyi: [GA4/ısı haritası verisine dayalı | ekran görüntüsüne dayalı uzman görüşü]

## Özet
En önemli 3 bulgu: 1) ... 2) ... 3) ...

## Bulgular (öncelik sırasıyla)
### 1. [Kısa başlık] – Etki: Yüksek · Emek: Düşük
- **Sorun:** [ne görülüyor]
- **Neden önemli:** [ziyaretçiye/dönüşüme etkisi]
- **Öneri:** [somut değişiklik; gerekiyorsa hazır metin]

### 2. ...

## Hemen yapılabilecekler
- [...]

## Yüksek etkili değişiklikler
- [...]

## Test fikirleri
| Hipotez | Değişiklik | Ölçüt | Süre |
|---|---|---|---|

## Metin alternatifleri
- Başlık: A [...] / B [...] / C [...] – gerekçeler
- CTA: A [...] / B [...]

## Kontrol edilmesi gerekenler
- [...]
```

---

## 3. SEO denetim kontrol listesi

Durum: ✅ Geçti · ❌ Sorun · ⚠️ Kısmen · ❓ Bilinmiyor (erişim/veri yok)

```markdown
# [Müşteri] – SEO denetimi
Site: [alan adı] · Tarih: [...] · Search Console erişimi: [var/yok] · Kapsam: [tüm site / sayfalar]

## Özet
Genel durum: [2-3 cümle] · En kritik 3-5 sorun · Hızlı kazanımlar

## Teknik
| Kontrol | Durum | Kanıt | Öneri | Etki | Kim |
|---|---|---|---|---|---|
| robots.txt önemli sayfaları engellemiyor | | | | | |
| XML site haritası var, Search Console'a gönderilmiş | | | | | |
| Önemli sayfalar dizinde (Search Console → Sayfalar) | | | | | |
| Yanlış noindex / canonical yok | | | | | |
| Yönlendirme zinciri/döngüsü, soft 404 yok | | | | | |
| HTTPS, karışık içerik yok, http→https 301 | | | | | |
| www / www'suz ve sondaki / tutarlı | | | | | |
| Mobil uyum (yatay kaydırma, dokunma hedefleri) | | | | | |
| Core Web Vitals (LCP, INP, CLS – ölçülen değer) | | | | | |
| URL'ler ASCII, küçük harf, tireli | | | | | |
| `<html lang="tr">`; çok dilliyse hreflang doğru | | | | | |
| Bing Webmaster (ve isteğe bağlı Yandex) kurulu | | | | | |

## Sayfa içi
| Kontrol | Durum | Kanıt | Öneri | Etki | Kim |
|---|---|---|---|---|---|
| Benzersiz meta başlıklar (≤60, ana konu başta) | | | | | |
| Benzersiz meta açıklamalar (≤155) | | | | | |
| Her sayfada tek H1, mantıklı H2/H3 | | | | | |
| Başlık–H1–URL aynı konuyu anlatıyor | | | | | |
| Görsellerde Türkçe alt metin, sıkıştırılmış dosyalar | | | | | |
| İç bağlantılar açıklayıcı, yetim sayfa yok | | | | | |
| Aynı konuyu hedefleyen yarışan sayfa yok | | | | | |
| Schema (Zengin Sonuç Testi ile kontrol) | | | | | |

## İçerik
| Kontrol | Durum | Kanıt | Öneri | Etki | Kim |
|---|---|---|---|---|---|
| Her hizmet/kategori için yeterli içerikli ayrı sayfa | | | | | |
| İnce/kopya içerik yok (üretici açıklaması, şehir adı değiştirilmiş sayfa) | | | | | |
| Deneyim ve uzmanlık işaretleri (gerçek foto, yazar, vaka) | | | | | |
| Güncellik (eskimiş bilgi, tarih) | | | | | |
| İletişim, hakkımızda, KVKK metinleri erişilebilir | | | | | |

## Yerel (yerel işletmeyse)
| Kontrol | Durum | Kanıt | Öneri | Etki | Kim |
|---|---|---|---|---|---|
| Google İşletme Profili doğrulanmış, tek kayıt | | | | | |
| Ad gerçek marka adı (anahtar kelime eklenmemiş) | | | | | |
| Doğru ana ve ek kategoriler | | | | | |
| Saatler (özel günler dahil), telefon, site linki güncel | | | | | |
| NAP sitede, profilde ve dizinlerde tutarlı | | | | | |
| Gerçek fotoğraflar (dış cephe, iç mekân, ekip) | | | | | |
| Yorumlara düzenli ve uygun yanıt | | | | | |
| Her şube için ayrı sayfa + LocalBusiness schema | | | | | |

## Öncelikli eylem planı
1. Kritik (dizine eklenmeyi engelleyen): ...
2. Yüksek etkili: ...
3. Hızlı kazanımlar: ...
4. Uzun vadeli: ...

## Kontrol edilmesi gerekenler
- [...]
```

---

## 4. Anahtar kelime / içerik planı

```markdown
# [Müşteri] – Anahtar kelime ve içerik planı
Kaynaklar: [Search Console / Keyword Planner / müşteri soruları / Google önerileri]
Hacim verisi: [Araç: ... | YOK – hacimler Google Keyword Planner veya Search Console'da kontrol edilmeli]

## Konu kümeleri
### Küme 1: [Ana konu] → Ana sayfa: [URL]
| Sayfa/yazı başlığı | Ana konu + varyantlar | Niyet | Sayfa türü | Hacim | Öncelik | Bağlanacağı satış sayfası | Yayın ayı |
|---|---|---|---|---|---|---|---|
| [Ana sayfa] | [...] | Ticari | Hizmet | [araçtan / kontrol edilecek] | Yüksek | – | [Ay] |
| [Destek yazısı] | [...] | Bilgi | Blog | [...] | Orta | [URL] | [Ay] |

### Küme 2: ...

## Sezonluk içerikler
| Dönem | Konu | Yayın tarihi (4-8 hafta önce) |
|---|---|---|

## Güncellenecek mevcut içerikler
| URL | Sorun | Yapılacak |
|---|---|---|

## Notlar
- Öncelik, niyete ve iş değerine göre yapılmıştır; hacim verisi olmadan bir tahmindir.
```

Hacim sütununa sadece bağlı bir araçtan veya kullanıcının verdiği veriden gelen rakam yazılır.

---

## 5. Schema teslimi

```markdown
# [Müşteri] – [Sayfa] schema
Sayfa: [URL] · Tür(ler): [LocalBusiness/Product/...] · Amaç: [Google zengin sonucu / anlamlandırma]
Google desteği: [destekleniyor / zengin sonuç yok ama anlamlandırma için]

## Kod
(JSON-LD bloğu – örnekler: schema-ornekleri.md)

## Doldurulacak/doğrulanacak alanlar
- [GEREKLİ: gerçek koordinat] ...

## Yerleştirme
- [Eklenti / altyapı paneli / şablon] – canlı siteye eklemek onay gerektirir.

## Test listesi
(schema-ornekleri.md sonundaki kontrol listesi)
```

---

## 6. Tasarım kalite kontrol raporu

```markdown
# [Müşteri] – Tasarım kalite kontrolü
İncelenen: [URL / tasarım dosyası / ekran görüntüleri] · Cihaz: [masaüstü / mobil] · Tarih: [...]

## Özet
Genel izlenim: [2-3 cümle] · Öncelikli 3-5 düzeltme

## Sonuçlar
| Bölüm | Madde | Durum (Geçti/Kaldı/Bilinmiyor) | Not |
|---|---|---|---|
| Jenerik görünüm | Stok fotoğraf | | |
| Tipografi | Türkçe karakter desteği | | |
| Tipografi | lang="tr" | | |
| ... | ... | | |
(tam liste: tasarim-kalite-kontrol.md)

## Öncelikli düzeltmeler
### 1. [Başlık]
- **Sorun:** ...
- **Neden önemli:** ...
- **Öneri:** [somut: font adı, renk kodu, fotoğraf türü, boşluk değeri]
```

---

## 7. Yapay zekâ görünürlük tablosu

```markdown
# [Müşteri] – Yapay zekâ aramalarında görünürlük
Tarih: [...] · Her soru her platformda [n] kez denendi

| Soru | Platform | Deneme | Marka anıldı | Site alıntılandı (sayfa) | Önerildi | Rakipler | Diğer kaynaklar |
|---|---|---|---|---|---|---|---|
| [Türkçe soru] | ChatGPT | 5 | 2/5 | 1/5 (/fiyatlar) | 0/5 | [...] | [...] |

## Bulgular
- Yanlış/eksik anlatılan bilgiler → düzeltilecek sayfa: ...
- Görünmediğimiz sorular → hedef kaynaklar: ...

## Yapılacaklar (öncelik sırasıyla)
1. ...
```

Denetimi araçla çalıştıramıyorsan tabloyu boş ver ve kullanıcının nasıl dolduracağını anlat; sonuç uydurma.
