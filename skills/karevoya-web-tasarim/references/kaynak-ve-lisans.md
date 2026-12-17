# Kaynak ve lisans

Bu becerinin yöntem ve kural kısımları aşağıdaki açık kaynaklardan **uyarlanmıştır**. Metin Türkçeye ve küçük bir Türk kreatif ajansının ihtiyacına göre yeniden yazıldı; birebir çeviri değildir. Kaynaklar 17 Aralık 2026'da okundu (bkz. `Desktop\Karevoya\reports\GitHub video üretim araçları.md`, 7. bölüm).

| Kaynak | Alınan | Lisans |
|---|---|---|
| anthropics/skills — `frontend-design` (https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Kalıbı reddetmiş müşteri bakışı, konunun dünyası, iki geçişli süreç (token planı → kontrol → kur → ekran görüntüsü eleştirisi), tek hareket anı, "cesaret tek yerde", yapay zekâ izleri listesi | Apache-2.0 (klasördeki LICENSE.txt) |
| pbakaus/impeccable (https://github.com/pbakaus/impeccable) | critique / audit / polish / bolder / quieter kipleri, P0-P3 bulgu sıralaması, en alt kalite çizgisi (craft-floor), reddedilmiş görünümü cilalamama kuralı | Apache-2.0 |
| vercel-labs/web-interface-guidelines (https://github.com/vercel-labs/web-interface-guidelines) | Teslim öncesi kod listesi: hareket, video, karanlık tema, i18n, yazım, görsel, yasak kalıplar. "Title Case" kuralı Türkçeye uymadığı için alınmadı | MIT |
| web.dev — video performance | Video hero'da LCP'nin poster olduğu, posterin öne yüklenmesi | Bilgi (kod alınmadı) |
| Lenis README | GSAP ScrollTrigger eşleme kalıbı | MIT |

Apache-2.0 kaynaklardan uyarlanan bölümler değiştirilmiştir (Türkçe yeniden yazım, Karevoya marka istisnası, Türkçe tipografi ve `lang` kuralları, yerel denetim betiği eklendi). Apache-2.0 lisans metni: https://www.apache.org/licenses/LICENSE-2.0

## Betik ve üçüncü taraf dosyalar

- `scripts/site_denetim.py`: bu beceri için yazıldı.
- `scripts/vendor/axe-core/axe.min.js`: axe-core 4.14.1, Deque Systems, **MPL-2.0** (dosya düzeyinde zayıf copyleft). npm paketinden değiştirilmeden alındı; LICENSE ve LICENSE-3RD-PARTY.txt yanında. Yalnız denetim aracı olarak kullanılır, müşteri sitesine konmaz. Güncellemek için: `npm pack axe-core`, paketteki `axe.min.js`'i kopyala.
- Playwright (Apache-2.0) ve Lighthouse (Apache-2.0) kurulu araç olarak çağrılır; beceriye kopyalanmadı.
