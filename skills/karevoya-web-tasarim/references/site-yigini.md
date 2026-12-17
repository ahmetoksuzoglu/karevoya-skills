# Site yığını, video hero tarifi ve lisanslar

*Lisans ve bakım bilgileri 17 Aralık 2026'da GitHub'dan okundu. Yeni bir projede kullanmadan önce LICENSE dosyasına tekrar bakın.*

## Varsayılan yığın (broşür / stüdyo sitesi, 5-20 sayfa, TR/EN, yönetim paneli yok)

| Parça | İşi | Lisans | Karar |
|---|---|---|---|
| **Astro** | Statik site, yerleşik çok dil (`i18n`), varsayılan olarak hiç JavaScript yüklemez; JS yalnız gereken "ada"da | MIT | Varsayılan |
| **GSAP + ScrollTrigger** (SplitText dahil) | Giriş ve kaydırma koreografisi | GreenSock'un kendi ücretsiz lisansı: ticari işte de ücretsiz; OSI lisansı değil, GSAP'ın kendisi yeniden satılamaz | Varsayılan |
| **Lenis** | Yumuşak kaydırma | MIT | Varsayılan; telefonda kapatmayı düşün (doğal kaydırma çoğu kullanıcıya daha iyi gelir) |
| three.js | Tek bir 3B an (ör. monogram), yalnız masaüstü, durağan yedekle | MIT | İsteğe bağlı |
| Motion (motion.dev) | React ya da düz JS arayüz hareketi | MIT | Alternatif |
| Lottie (lottie-web) | Animatörün After Effects'ten küçük arayüz animasyonu | MIT | Küçük işlerde; bakımı yavaşladı |
| Lucide | Tek aileden ikonlar | ISC | Varsayılan ikon seti |
| Radix primitives | Erişilebilir menü, pencere | MIT | Gerekirse |
| shadcn/ui, Magic UI, motion-primitives | Hazır bileşen ve efekt | MIT | **Tamamen yeniden stillenerek**; varsayılan görünümleri kalıp izidir |
| Tailwind CSS | Token taşıyıcı | MIT | Serbest |
| Next.js | Uygulama özelliği gereken müşteri işi (giriş, panel) | MIT | Yalnız gerekiyorsa; broşür site için ağır |

**Uzak durulacaklar / dikkat:**

| Parça | Neden |
|---|---|
| Theatre.js | Ağustos 2024'ten beri güncellenmiyor |
| React Bits | **MIT + Commons Clause**: bir uygulamanın içinde kullanmak serbest, bileşenlerin kendisini satmak/dağıtmak yasak. Müşteri işinde kullanmadan önce şartları oku; çoğu efekt GSAP ile kendimiz yazılabilir |
| Spline (editör ve barındırma) | Kapalı ve ücretli hizmet; çekirdek bağımlılık yapma |
| Rive editörü | Ticari ürün (çalışma zamanı MIT) |
| Figma MCP | Ücretsiz planda ayda 6 çağrı; açık yol Penpot (MPL-2.0). Karevoya için doğrudan kodda, ekran görüntüsü eleştirisiyle ilerlemek daha basit |

**Ücretli yerine kendimiz:** Hazır "premium" şablon, ücretli animasyon paketi ya da kayan yazı eklentisi yerine GSAP + birkaç satır kod. Ücretli kontrast/erişilebilirlik hizmeti yerine axe-core + Lighthouse (ikisi de ücretsiz, yerelde). Ücretli ekran görüntüsü hizmeti yerine Playwright.

## Lenis + GSAP eşleme

```js
import Lenis from 'lenis';
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);

const mm = gsap.matchMedia();
mm.add('(min-width: 768px) and (prefers-reduced-motion: no-preference)', () => {
  const lenis = new Lenis();
  lenis.on('scroll', ScrollTrigger.update);
  const tik = (t) => lenis.raf(t * 1000);
  gsap.ticker.add(tik);
  gsap.ticker.lagSmoothing(0);
  // ... tek kurgulanmış hareket anı burada
  return () => { gsap.ticker.remove(tik); lenis.destroy(); };
});
```

## Video hero (logo girişi) tarifi

Hedef: ilk ekran anında görünsün (poster), video yalnız masaüstünde ve hareketi azalt kapalıyken oynasın, 5 saniyeyi geçmesin ya da atlanabilsin, oturumda bir kez oynasın.

1. **Dosyalar** (ffmpeg ile, kaynak dosyaya dokunmadan kopyadan):
   ```
   ffmpeg -i intro.mp4 -an -vf scale=1280:-2 -c:v libx264 -crf 28 -preset slow -movflags +faststart -pix_fmt yuv420p intro-720.mp4
   ffmpeg -i intro.mp4 -an -vf scale=1280:-2 -c:v libvpx-vp9 -crf 38 -b:v 0 intro-720.webm
   ffmpeg -ss 4.2 -i intro.mp4 -frames:v 1 -vf scale=1600:-2 -q:v 4 poster-masaustu.jpg
   ffmpeg -ss 4.2 -i intro.mp4 -frames:v 1 -vf "scale=720:-2,pad=720:1280:0:(oh-ih)/2:black" -q:v 4 poster-mobil.jpg
   ```
   Poster için **en karakteristik kare** seçilir (çoğu logo girişinde ilk kare siyahtır). Telefon posteri ortadan kırpılmaz, yeniden kompoze edilir; yoksa logo kesilir. Sitede ses gerekmiyorsa sesi at (`-an`): otomatik oynatma yalnız sessizken çalışır. Hedef boyut: birkaç yüz KB.
2. **HTML:**
   ```html
   <link rel="preload" as="image" href="/media/poster-mobil.jpg" media="(max-width: 767px)" fetchpriority="high">
   <link rel="preload" as="image" href="/media/poster-masaustu.jpg" media="(min-width: 768px)" fetchpriority="high">
   ...
   <section class="hero">
     <picture>
       <source media="(max-width: 767px)" srcset="/media/poster-mobil.jpg">
       <img src="/media/poster-masaustu.jpg" alt="" width="1600" height="900" fetchpriority="high">
     </picture>
     <video id="intro" muted playsinline preload="none" aria-hidden="true" hidden></video>
     <button id="atla" type="button" hidden>Girişi atla</button>
   </section>
   ```
3. **JS (telefonda video hiç istenmez):**
   ```js
   const masaustu = matchMedia('(min-width: 768px)').matches;
   const sakin = matchMedia('(prefers-reduced-motion: reduce)').matches;
   if (masaustu && !sakin && !sessionStorage.getItem('intro')) {
     const v = document.getElementById('intro'), b = document.getElementById('atla');
     v.innerHTML = '<source src="/media/intro-720.webm" type="video/webm"><source src="/media/intro-720.mp4" type="video/mp4">';
     v.hidden = b.hidden = false; v.load(); v.play().catch(() => {});
     b.onclick = () => { v.pause(); v.hidden = b.hidden = true; };
     v.onended = () => { b.hidden = true; sessionStorage.setItem('intro', '1'); };
   }
   ```
4. **Denetim:** `site_denetim.py` telefonda video indirilirse P1, poster öncelikli değilse P2, hareketi azaltta video oynarsa P1 verir.

Gerçek zamanlı 3B monogram yerine stüdyonun kendi animasyon hattından çıkan video döngüsü hem daha ucuz hem telefonda daha güvenlidir.

## Astro'da iki dil

`astro.config.mjs`:

```js
export default defineConfig({
  i18n: { locales: ['tr', 'en'], defaultLocale: 'tr', routing: { prefixDefaultLocale: false } },
});
```

Sayfalar: `src/pages/` (Türkçe) ve `src/pages/en/`. Yardımcılar: `getRelativeLocaleUrl()`, `Astro.currentLocale`. Her şablon `<html lang={Astro.currentLocale}>` yazar. hreflang ve URL çevirisi kararı → `karevoya-web-seo` (hreflang adresleri tam adres olmalı; Lighthouse göreli adresi "geçersiz hreflang" sayar).
