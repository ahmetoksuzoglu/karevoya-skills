# Teslim öncesi kod kuralları

Kodu bu listeyle gözden geçir. Bulguları `dosya:satır — sorun — düzeltme` biçiminde kısa yaz. Maddelerin bir kısmını `site_denetim.py` otomatik yakalar (★ ile işaretli); gerisi okuyarak kontrol edilir.

## Hareket

- ★ `prefers-reduced-motion: reduce` açıkken animasyon ve otomatik video durur; yerine durağan görüntü.
- GSAP'ta `gsap.matchMedia()` ile: telefonda ve hareketi azaltta ağır hareketi hiç kurma.
- ★ Yalnız `transform` ve `opacity` canlandırılır; `transition: all` yok.
- ★ 5 saniyeden uzun otomatik hareket için görünür "Durdur" / "Atla" düğmesi.
- Sessiz, süs amaçlı döngüler hareketi azaltta durur.

## Video

- ★ `<video autoplay muted loop playsinline>`; GIF yerine video. Durağan alternatif (poster) her zaman var.
- ★ Video hero'da LCP posterdir: postere `<link rel="preload" as="image" fetchpriority="high">`, videoya `preload="none"`.
- Telefon ve masaüstü için ayrı poster (`<picture>` + `media`). Telefon posteri yeniden kompoze edilir; yatay kareyi ortadan kırpmak logoyu keser.
- ★ Telefonda video **hiç istenmez**: kaynak JavaScript ile yalnız `(min-width: 768px)` ve hareketi azalt kapalıyken eklenir. CSS ile gizlemek yetmez, dosya yine iner.
- Konuşmalı videoda altyazı (`<track kind="captions" srclang="tr">`).

## Karanlık tema

- ★ `:root { color-scheme: dark }` ve sayfa zeminiyle aynı `<meta name="theme-color">`.
- Seçim rengi (`::selection`), imleç (`caret-color`), kaydırma çubuğu ve odak çerçevesi temaya göre.

## Türkçe ve iki dil

- ★ Türkçe sayfada `<html lang="tr">`, İngilizcede `lang="en"`. Neden: `text-transform: uppercase` "i"yi Türkçede "İ" yapar; dil yanlışsa "KİŞİSEL" yerine "KISISEL" çıkar.
- Büyük harf gerekiyorsa metni CSS ile dönüştür, elle büyük harf yazma (ekran okuyucu harf harf okuyabilir).
- **Title Case kuralı Türkçeye uymaz.** Başlıklar cümle düzeninde: "Hikâye evrenleri", "Hikâye Evrenleri" değil. İngilizce sayfada markanın tercihine göre.
- Tarih ve sayı `Intl` ile: `new Intl.DateTimeFormat('tr-TR', {dateStyle:'long'})` → "17 Aralık 2026"; `new Intl.NumberFormat('tr-TR')` → "1.250,5".
- Dil seçimi `Accept-Language`'a göre önerilir, IP'ye göre zorlanmaz; seçim her zaman elle değiştirilebilir.
- ★ Marka ve yapım adları `translate="no"` (ör. `<span translate="no">KAREVOYA</span>`).
- hreflang, canonical ve URL kuralları → `karevoya-web-seo`.

## Yazım

- "..." değil "…"; düz tırnak değil “ ” (Türkçede « » da kullanılabilir, sitede tek biçim).
- Başlıklarda `text-wrap: balance`, paragraflarda `text-wrap: pretty`.
- `hyphens: auto` yalnız doğru `lang` ile işe yarar.

## Görsel ve yazı tipi

- ★ `<img>` her zaman `width` ve `height` ile (düzen kayması olmasın).
- ★ Ekranın altındaki görseller `loading="lazy"`; ana görsel asla lazy değil, `fetchpriority="high"`.
- WebP/AVIF, doğru boyut, `srcset`.
- Yazı tipi kendi sunucumuzdan, `font-display: swap`, ana fontta `preload`; latin-ext alt kümesi (Türkçe harfler).

## Erişilebilirlik ve yasak kalıplar

- ★ `user-scalable=no` ya da `maximum-scale=1` yok.
- `outline: none` ancak yerine görünür bir odak stili varsa.
- ★ `<div onclick>` yok; `<button>` ya da `<a>`.
- ★ Tek H1, başlık düzeyleri atlanmaz; ★ her anlamlı görselde Türkçe alt metin.
- `<header>`, `<main>`, `<nav>`, `<footer>` bölgeleri.
