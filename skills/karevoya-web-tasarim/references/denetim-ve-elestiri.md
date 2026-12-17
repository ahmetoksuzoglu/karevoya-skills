# Denetim ve eleştiri

Teslimden önce iki kapı vardır:

1. **Kod kapısı (otomatik):** `site_denetim.py` + [kod-kurallari.md](kod-kurallari.md). İsteğe bağlı Lighthouse.
2. **Zevk kapısı (gözle):** Ekran görüntüleri + [kalip-tasarim-izleri.md](kalip-tasarim-izleri.md). Yapımcı görmeden önce.

## Öncelikler

| Öncelik | Anlamı | Örnek |
|---|---|---|
| **P0** | Teslim edilemez: sayfa bozuk ya da bir grup kullanıcı kullanamaz | Sayfa açılmıyor, viewport yok, axe "critical" (ör. alt metinsiz anlamlı görsel) |
| **P1** | Teslimden önce düzeltilmeli | Düşük kontrast, `lang` yok/yanlış, telefonda yana taşma, telefonda video iniyor, hareketi azaltta video oynuyor, `<div onclick>`, kırık dosya |
| **P2** | Bu turda düzeltilmesi iyi olur | Başlık düzeyi atlama, poster öncelikli değil, durdurma düğmesi yok, `prefers-reduced-motion` kuralı yok, ağır sayfa |
| **P3** | İnce ayar, zevk ve özen | `theme-color` yok, `transition: all`, gradyan metin, marka adı `translate="no"` değil |

Zevk bulguları da aynı ölçekle: yapımcının reddettiği bir öğenin geri gelmesi **P0**; kalıp listesinden belirgin bir iz (eyebrow, eşit kart ızgarası, her bölümde süzülme) **P1**; ritim, boşluk, hizalama **P2-P3**.

## Betik: site_denetim.py

Yer: `~/.claude/skills/karevoya-web-tasarim\scripts\site_denetim.py`
Python: `python` (Playwright + Chromium kurulu)

```powershell
# Astro çıktısını denetle (betik klasörü localhost'ta kendisi sunar)
& "python" "~/.claude/skills/karevoya-web-tasarim\scripts\site_denetim.py" .\dist --marka KAREVOYA --cikti .\_denetim

# Çalışan geliştirme sunucusunu, belirli sayfalarla, Lighthouse dahil
& "...\python.exe" "...\site_denetim.py" http://localhost:4321 --sayfa / --sayfa /en/ --lighthouse
```

Ne kontrol eder:

- 375 px (telefon, dokunmatik) ve 1440 px görünümde tam sayfa ekran görüntüsü; dosya adı `<dil>-<sayfa>-<genişlik>.png`
- axe-core 4.14 (WCAG 2.0/2.1/2.2 A-AA + en iyi uygulamalar; kontrast dahil). Video/görsel üstündeki metnin kontrastını axe ölçemez; "elle bak" diye P3 yazar.
- `lang` var mı, metin Türkçe ise `tr` mi; `<title>`; H1 ve başlık sırası; alt metinsiz ve ölçüsüz görseller
- Videolar: sessiz mi, `playsinline`, poster, 5 sn'den uzun/döngülü ise durdurma düğmesi; **telefonda video dosyası istenmiş mi**
- Hareketi azalt açıkken: video oynuyor mu, sonsuz animasyon dönüyor mu; CSS'te `prefers-reduced-motion` kuralı var mı
- Sayfa ağırlığı (indirilen bayt), LCP öğesi ve süresi, CLS, yatay taşma, viewport yakınlaştırma, `<div onclick>`, konsol hataları, 404'ler
- `color-scheme`, `theme-color`, `transition: all`, yerleşim animasyonu, gradyan metin, marka adı `translate="no"`

Çıkış kodu: P0 varsa 2, P1 varsa 1, yoksa 0. Yerel olmayan adres `--canli` olmadan reddedilir (canlı site ancak yapımcının onayıyla, yalnız okunarak).

Sınırlar:

- Ağırlık ve LCP **yerel** ölçümdür; gerçek ağda süre daha uzundur. Kesin hız için Lighthouse ya da yayın sonrası PageSpeed Insights.
- Playwright'ın Chromium'u bazı H.264 videoları oynatmayabilir; video için WebM kaynağı da verin ya da `--tarayici chrome` ile kurulu Chrome'u kullanın.
- Ekran görüntüsünde video, o anki karesiyle görünür; önce/sonra karşılaştırmasında video alanını yok sayın.
- Klavye gezinme sırası, gerçek telefon hissi, iPhone Safari ve zevk otomatik ölçülmez.

## Lighthouse ve Unlighthouse

- `--lighthouse` her sayfa için mobil Lighthouse çalıştırır: `npx --yes lighthouse` (ilk seferde npm önbelleğine iner, sonra internetsiz de çalışır), Playwright'ın Chromium'u `CHROME_PATH` ile kullanılır. Puanlar ve düşük puanlı maddeler rapora, HTML raporu `lighthouse/` klasörüne yazılır.
- Önerilen hedefler: Performans ≥ 90, Erişilebilirlik 100, SEO 100, En iyi uygulamalar ≥ 95.
- Bütün siteyi tek seferde taramak için Unlighthouse (MIT): `npx unlighthouse --site http://localhost:4321` (tarayıcıda rapor açar) ya da `npx unlighthouse-ci --site ... --budget 90`. **17 Ara 2026 denemesi:** bu bilgisayarda `unlighthouse-ci` indirildi ve Chromium'u buldu, ama 6 dakika boyunca çıktı vermeden takıldı. Bu yüzden varsayılan yol betiğin `--lighthouse` seçeneği; Unlighthouse ancak büyük sitede ve elle denenerek kullanılır.
- İkinci bir erişilebilirlik motoru gerekirse pa11y-ci (LGPL-3.0; araç olarak kullan, müşteri koduna koyma).

## Eleştiri şablonu (zevk kapısı)

```
SAYFA: <yol>   GÖRÜNÜM: 375 / 1440   DİL: TR / EN
İLK BAKIŞ: Gözün ilk gittiği yer: <...>. Doğru mu? <evet/hayır, neden>
KONUNUN DÜNYASI: Hero markanın en karakteristik şeyini gösteriyor mu? <...>
BULGULAR
  P0  <reddedilmiş öğe geri gelmiş mi?>
  P1  <kalıp izi: hangi madde, nerede>  → <yerine ne>
  P2  <ritim, boşluk, hiyerarşi>          → <...>
  P3  <ince ayar>                         → <...>
ÇIKARILACAK SÜS: <bir tane>
SONRAKİ ADIM: <tek adım>
```

Yapımcıya giden özet sade olur: "Telefonda menü yazısı okunmuyordu, büyüttüm. İlk ekrandaki üç kutuyu kaldırdım, yerine tek büyük yapım görseli koydum. Kalan: iki görselin açıklama metni sizden gelecek."
