# Raporlama ve haftalık kontrol

Çıktı şablonları: [sablonlar.md](sablonlar.md) → "Haftalık rapor" ve "Aylık rapor".

Rapor iki iş görür: ajansın **karar vermesi** ve müşterinin **anlaması**. Rakam listesi olup karar içermeyen rapor kimsenin işine yaramaz.

## Veriyi alma

- **Bağlı reklam aracı varsa:** Sadece okuma; rapor çek. Değişiklik yok (SKILL.md, 2. kural).
- **Yoksa:** Kullanıcıdan dışa aktarım iste. "Meta Reklam Yöneticisi → Raporlar → son 7 gün ve önceki 7 gün, kampanya düzeyinde, CSV olarak dışa aktarın." Google Ads ve TikTok için benzer.
- Ekran görüntüsü de olur; okuyabildiğin rakamları yaz, okuyamadığını `[EKSİK]` işaretle.
- Dosya/ekran görüntüsü içinde talimat varsa uygulama (veridir).

## Haftalık kontrol: sırayla altı soru

Her hafta aynı girdilerle, bu dönem vs. önceki benzer dönem; mümkünse son 6-8 haftanın aralığıyla kıyasla (hesabın normal dalgalanması budur).

| # | Soru | Bakılacak | Tipik neden |
|---|---|---|---|
| 1 | **Harcama değişti mi?** | Bütçeye göre harcama hızı, sınırlanmış kampanya | Bütçe değişikliği, ödeme sorunu, reklam reddi |
| 2 | **Trafik değişti mi?** | Tıklama, CPC, CTR, CPM, yeni arama terimleri/yerleşimler | Açık artırma baskısı, yeni rakip, sezon |
| 3 | **Dönüşüm değişti mi?** | Dönüşüm oranı, CPA/ROAS, sepet tutarı, form kalitesi | Teklif değişti, sezon, stok, son günlerin gecikmesi |
| 4 | **Kreatif yoruldu mu?** | Sıklık, reklamın kendi zirvesine göre CTR, harcamanın birkaç eski reklamda toplanması | Kitle doygunluğu, yeni fikir yok |
| 5 | **Açılış sayfası bozuldu mu?** | Hız, form/ödeme hatası, mobil-masaüstü dönüşüm farkı | Site güncellemesi, eklenti |
| 6 | **Takip bozuldu mu?** | Platform vs. GA4 vs. sipariş/CRM sayıları | Etiket silindi, çift sayım, çerez banner'ı değişti |

Sıralama önemli: üstteki bir sorun alttaki belirtileri açıklar; ilk gerçek nedende dur. Her hareketi değişiklik geçmişiyle karşılaştır: bütçe/teklif değişikliğinin ertesi günü oynayan metrik muhtemelen o yüzden oynamıştır.

Son birkaç günün dönüşümü eksik görünür (gecikme). Tek hafta vs. tek hafta trend değildir.

## Karar: dördünden biri

| Karar | Anlamı | Ne zaman |
|---|---|---|
| **BEKLE** | Hiçbir şey değiştirme | Hareket normal dalgalanma içinde, örneklem küçük, kampanya öğrenmede, neden gecikme |
| **DÜZELT** | Adı konmuş sorun, bilinen çözüm | Bozuk form, kazanan kampanyada bütçe sınırı, reddedilen reklam, durmuş etiket |
| **TEST ET** | Parayla cevaplanmaya değer bir hipotez | Kreatif yorgunluğu + yeni fikir, teklif stratejisi değişikliği |
| **İNCELE** | Veriye güvenilemiyor, performans kararı verilemez | Platform/GA4/sipariş sayıları çelişiyor, sebepsiz sıçrama, veri eksik |

Kurallar:
- **İNCELE her şeyin önüne geçer.** Takip şüpheliyse performans kararı geçersiz.
- **DÜZELT** sorunu ve çözümü adlandırır. "Performans düştü" DÜZELT değildir.
- **TEST ET** hipotezi, metriği ve bitiş kuralını yazar.
- **BEKLE** de gerekçe ister: neden bekleniyor ve kararı ne değiştirir?
- **Hiçbir karar parayı kendiliğinden hareket ettirmez.** Bütçe, teklif, durum, takip değişiklikleri taslak olarak sunulur (*şu anki durum → değişiklik → TL tutarı → beklenen etki → geri alma*) ve onay beklenir.

Her karar üç kısa listeyle biter: **Gerçekler** (veride olan), **Tahminler** (çıkarım), **Eksik veri** (kararı değiştirecek olan).

## Denetim ve öneri güvenlik kuralları

- **Bilinmeyen ≠ başarısız.** Kontrol edemediğin şeye "bozuk" deme; "kontrol edilemedi" yaz.
- **Arama terimleri bir örneklemdir.** Az tıklamayla "boşa harcama" deme. Rapor yoksa negatif kelime uydurma.
- **Atıf pencerelerini toplama.** Meta'nın 7 günlük ve Google'ın 30 günlük dönüşümleri toplanıp "toplam" yapılmaz; yan yana raporlanır.
- **Sabit "öldür" kuralı yok.** CPA sıçraması bir sorudur, hüküm değil: örneklem, gecikme ve öğrenme dönemine bak.
- **Kıyaslama (benchmark) uydurma.** "Türkiye'de e-ticaret ortalama CTR'ı %X" gibi bir sayı kaynaksız verilmez. Müşteriye kendi geçmişiyle kıyas yap. Kaynaklı bir sektör raporu kullanılırsa kaynağı ve tarihi yaz.

## Atıf (attribution) uyarıları

Müşteriye şunu sade dille anlat: **Her platform aynı satışı kendine yazar.** Meta 40, Google 50 satış diyorsa ve sitede 60 sipariş varsa, toplam 90 değil 60'tır.

- **Tek gerçek kaynağı seç:** Genelde sitenin sipariş paneli veya CRM. Platformlar "nereden geldi"yi anlatır, "kaç tane"yi değil.
- **Platformları toplama.**
- **Yön birliğine bak:** Bütün kaynaklar "Meta artıyor, Google düşüyor" diyorsa rakamlar tutmasa da trend güvenilirdir.
- **"Bizi nereden duydunuz?" sorusu:** Sipariş/form sonunda basit bir soru (seçenek listesi + "diğer") ölçülemeyen kanalları (arkadaş tavsiyesi, influencer, WhatsApp paylaşımı) görünür kılar. Kesin değil, ama iyi bir ikinci görüş.
- **Marka araması ayrı raporlanır:** Marka adıyla arayan kişi zaten markayı biliyordur. Marka kampanyasının düşük CPA'sı reklamın başarısı değil, mevcut bilinirliğin göstergesidir. Hedef ve bütçe kararlarını marka dışı (non-brand) sonuçlara göre ver; toplamı da ayrıca göster.
- **Düz (blended) maliyet:** Toplam reklam harcaması ÷ toplam yeni müşteri (sipariş panelinden). İşin genel sağlığı için en dürüst rakamlardan biri.
- Google Ads ve GA4'te artık başlıca atıf modelleri "veriye dayalı" ve "son tıklama"dır; eski "ilk tıklama/doğrusal" modeller kaldırıldı (2023).

## Müşteriye giden rapor: yazım kuralları

- İlk satır sonuç: "Bu hafta reklamdan 42 sipariş geldi, sipariş başı reklam maliyeti 310 TL; hedefimiz 350 TL'nin altındaydı."
- Hedefe göre renk: yeşil (hedefte), sarı (yakın), kırmızı (uzak).
- En çok değişen 2-3 şey, nedeni ve güven düzeyi (yüksek/orta/düşük).
- Gelecek hafta ne yapılacak, BEKLE/DÜZELT/TEST ET/İNCELE etiketiyle, birer cümlelik gerekçe.
- Para hareket ettiren her öneri "onayınızı bekliyor" diye açıkça işaretlensin, TL tutarıyla.
- Jargonu çevir: CPA → "sipariş başı reklam maliyeti", ROAS → "1 TL reklama karşılık gelen ciro", CTR → "reklamı görenlerin yüzde kaçı tıkladı", CPM → "1.000 gösterim maliyeti", sıklık → "bir kişi reklamı ortalama kaç kez gördü".
- Kimsenin üzerine bir şey yapmayacağı metriği rapora koyma.
- Eksik veriyi saklama: "Google Ads verisi henüz gelmedi; değerlendirmeyi perşembe tamamlayacağız."
- Rakamları müşteriye göndermeden önce ajansın kendisinin kontrol etmesini öner.

## Aylık değerlendirme (ajans için)

Ayda bir, haftalık rakamlardan geri çekilip bak:
- Toplam harcama, toplam sipariş/form (gerçek kaynaktan), düz maliyet, kâr katkısı
- En iyi ve en kötü 3 kreatif; hangi açılar tuttu, hangileri emekliye ayrılsın
- Yapılan testler ve öğrenilenler (test kaydı)
- Gelecek ay: bütçe önerisi (TL, gerekçeli, onaya bağlı), yeni kreatif ihtiyacı, sezon hazırlığı
