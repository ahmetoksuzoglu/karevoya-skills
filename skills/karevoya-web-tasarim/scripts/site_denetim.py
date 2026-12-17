#!/usr/bin/env python3
"""site_denetim.py — teslim öncesi yerel site denetimi (karevoya-web-tasarim becerisi).

Ne yapar:
  * Bir klasörü (ör. Astro'nun dist/ çıktısı) localhost'ta sunar ya da verilen localhost adresini açar.
  * Sayfaları bulur (bağlantıları ve hreflang'ı izleyerek) ya da --sayfa ile verilenleri alır.
  * Her sayfa için 375 px (telefon) ve 1440 px (masaüstü) tam sayfa ekran görüntüsü alır.
  * axe-core erişilebilirlik denetimini çalıştırır (kontrast dahil).
  * Kendi kontrolleri: lang, başlık sırası, alt metni olmayan görsel, otomatik oynayan video,
    telefonda video indirilmesi, azaltılmış hareket tercihi, sayfa ağırlığı, LCP öğesi, CLS,
    yatay taşma, yakınlaştırmayı kapatan viewport, tıklanan div, konsol hataları, kırık dosyalar.
  * İsterseniz Lighthouse (npx) çalıştırır.
  * Türkçe rapor yazar: P0–P3 sıralı bulgular + ekran görüntüsü yolları (rapor.md, bulgular.json).

Kullanım (Windows):
  python site_denetim.py <klasör|http://localhost:...> [seçenekler]

Seçenekler:
  --sayfa YOL          Denetlenecek sayfa (birden çok kez). Verilmezse "/" ile başlar ve bağlantıları izler.
  --en-fazla N         Bağlantı izlenirken en fazla kaç sayfa (varsayılan 30).
  --cikti KLASÖR       Rapor klasörü (varsayılan: ./site-denetim/<tarih-saat>).
  --marka AD           translate="no" kontrolü için marka adı (birden çok kez; ör. KAREVOYA).
  --lighthouse         Her sayfa için mobil Lighthouse çalıştırır (npx ile; ilk seferde npm önbelleğine iner).
  --tarayici chrome    Playwright Chromium yerine kurulu Google Chrome'u kullan (H.264 video için).

Çıkış kodu: P0 bulgusu varsa 2, P1 varsa 1, yoksa 0.
"""
from __future__ import annotations

import argparse
import datetime as dt
import functools
import http.server
import json
import os
import re
import shutil
import socketserver
import subprocess
import sys
import threading
import urllib.parse
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

BURASI = Path(__file__).resolve().parent
AXE = BURASI / "vendor" / "axe-core" / "axe.min.js"

GORUNUMLER = [
    {"ad": "375", "etiket": "telefon 375 px", "viewport": {"width": 375, "height": 812},
     "is_mobile": True, "has_touch": True, "device_scale_factor": 2},
    {"ad": "1440", "etiket": "masaüstü 1440 px", "viewport": {"width": 1440, "height": 900},
     "is_mobile": False, "has_touch": False, "device_scale_factor": 1},
]

ONCELIK_ACIKLAMA = {
    "P0": "Teslim edilemez: sayfa bozuk ya da bir grup kullanıcı için kullanılamaz.",
    "P1": "Teslimden önce düzeltilmeli.",
    "P2": "Bu turda düzeltilmesi iyi olur.",
    "P3": "İnce ayar / zevk ve özen.",
}

# axe kural adlarının sade Türkçe karşılıkları (bilinmeyenlerde axe'nin İngilizce açıklaması kullanılır)
AXE_TR = {
    "color-contrast": "Metin ile zemin arasında kontrast yetersiz (normal metin en az 4,5:1, büyük metin 3:1).",
    "color-contrast-enhanced": "Kontrast AAA düzeyinin altında (7:1).",
    "image-alt": "Görselin alt metni yok; ekran okuyucu ne olduğunu söyleyemez.",
    "html-has-lang": "Sayfanın dili (<html lang>) belirtilmemiş.",
    "html-lang-valid": "<html lang> değeri geçerli bir dil kodu değil.",
    "valid-lang": "lang özniteliği geçersiz bir dil kodu içeriyor.",
    "heading-order": "Başlık düzeyleri atlanmış (ör. H1'den sonra doğrudan H3).",
    "page-has-heading-one": "Sayfada H1 başlığı yok.",
    "meta-viewport": "Viewport ayarı yakınlaştırmayı engelliyor (user-scalable=no / maximum-scale).",
    "meta-viewport-large": "Viewport ayarı yeterli yakınlaştırmaya izin vermiyor.",
    "link-name": "Bağlantının okunabilir bir adı yok.",
    "button-name": "Düğmenin okunabilir bir adı yok.",
    "label": "Form alanının etiketi yok.",
    "document-title": "Sayfanın <title> başlığı yok.",
    "landmark-one-main": "Sayfada <main> bölgesi yok.",
    "region": "İçeriğin bir kısmı bir bölge (header/main/nav/footer) içinde değil.",
    "video-caption": "Videonun altyazısı yok (konuşmalı videolarda gerekli).",
    "duplicate-id": "Aynı id birden fazla öğede kullanılmış.",
    "list": "Liste yapısı hatalı.",
    "listitem": "<li> bir liste içinde değil.",
    "aria-hidden-focus": "Gizlenmiş (aria-hidden) bir öğe klavye ile odaklanabiliyor.",
    "scrollable-region-focusable": "Kaydırılabilir alan klavye ile erişilemiyor.",
    "target-size": "Dokunma hedefi çok küçük (en az 24×24 px; önerilen 44×44 px).",
    "frame-title": "iframe'in başlığı yok.",
    "empty-heading": "Başlık öğesi boş.",
    "landmark-unique": "Aynı türde bölgeler birbirinden ayırt edilemiyor.",
}

AXE_ETKI_ONCELIK = {"critical": "P0", "serious": "P1", "moderate": "P2", "minor": "P3"}

# Kendi kontrolümüz axe'nin aynı kuralıyla çakışırsa (axe çalıştıysa) bizimkini düşürürüz.
CAKISMA = {
    "alt-yok": {"image-alt"},
    "lang-yok": {"html-has-lang"},
    "h1-yok": {"page-has-heading-one"},
    "baslik-atlama": {"heading-order"},
    "viewport-yakinlastirma": {"meta-viewport", "meta-viewport-large"},
    "title-yok": {"document-title"},
}

INIT_JS = r"""
(() => {
  window.__denetim = {lcp: null, cls: 0};
  try {
    new PerformanceObserver(l => { const e = l.getEntries(); if (e.length) window.__denetim.lcp = e[e.length - 1]; })
      .observe({type: 'largest-contentful-paint', buffered: true});
    new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__denetim.cls += e.value; })
      .observe({type: 'layout-shift', buffered: true});
  } catch (e) {}
})();
"""

TOPLA_JS = r"""
(marka) => {
  const sonuc = {};
  const html = document.documentElement;
  const tarif = (el) => {
    if (!el) return null;
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    if (el.classList && el.classList.length) s += '.' + [...el.classList].slice(0, 3).join('.');
    return s;
  };
  sonuc.lang = html.getAttribute('lang');
  sonuc.title = document.title || '';
  const vp = document.querySelector('meta[name="viewport"]');
  sonuc.viewport = vp ? vp.getAttribute('content') : null;
  sonuc.themeColor = !!document.querySelector('meta[name="theme-color"]');
  sonuc.colorScheme = getComputedStyle(html).colorScheme;
  // Zemin parlaklığı
  const zeminRengi = (el) => {
    while (el) { const c = getComputedStyle(el).backgroundColor; if (c && !/rgba\(0, 0, 0, 0\)|transparent/.test(c)) return c; el = el.parentElement; }
    return 'rgb(255, 255, 255)';
  };
  const rgb = (zeminRengi(document.body) || '').match(/\d+(\.\d+)?/g) || [255, 255, 255];
  const [r, g, b] = rgb.map(Number);
  sonuc.zemin = `rgb(${r}, ${g}, ${b})`;
  sonuc.koyuZemin = (0.2126 * r + 0.7152 * g + 0.0722 * b) < 60;
  // Metnin dili: Türkçeye özgü harf oranı
  const metin = (document.body ? document.body.innerText : '').slice(0, 20000);
  const harf = (metin.match(/\p{L}/gu) || []).length || 1;
  const trHarf = (metin.match(/[ğĞışŞİçÇöÖüÜ]/g) || []).length;
  sonuc.turkceOrani = trHarf / harf;
  // Başlıklar
  const basliklar = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => h.offsetParent !== null || h.getClientRects().length);
  sonuc.basliklar = basliklar.map(h => ({d: +h.tagName[1], metin: h.innerText.trim().slice(0, 60)}));
  // Görseller
  sonuc.altsizGorsel = [...document.querySelectorAll('img:not([alt])')]
    .filter(i => i.getAttribute('role') !== 'presentation' && i.getAttribute('aria-hidden') !== 'true')
    .map(i => i.currentSrc || i.src).slice(0, 20);
  sonuc.olcusuzGorsel = [...document.querySelectorAll('img')]
    .filter(i => !(i.getAttribute('width') && i.getAttribute('height')) && !i.closest('picture[data-olcusuz-ok]'))
    .map(i => i.currentSrc || i.src).slice(0, 20);
  // Videolar
  const dugmeMetni = [...document.querySelectorAll('button,[role="button"]')]
    .map(b => ((b.innerText || '') + ' ' + (b.getAttribute('aria-label') || '')).toLowerCase()).join(' | ');
  sonuc.durdurDugmesiVar = /durdur|duraklat|atla|geç|pause|stop|skip/.test(dugmeMetni);
  sonuc.videolar = [...document.querySelectorAll('video')].map(v => ({
    tarif: tarif(v), src: v.currentSrc || v.getAttribute('src') || (v.querySelector('source') || {}).src || '',
    autoplay: v.autoplay || v.hasAttribute('autoplay'), oynuyor: !v.paused && !v.ended && v.currentTime > 0,
    muted: v.muted || v.hasAttribute('muted'), loop: v.loop, controls: v.controls,
    playsinline: v.hasAttribute('playsinline'), poster: v.getAttribute('poster') || '',
    preload: v.getAttribute('preload'), sure: isFinite(v.duration) ? v.duration : null,
    gizli: v.hidden || getComputedStyle(v).display === 'none'
  }));
  // Tıklanabilir ama klavyeyle ulaşılamayan öğeler
  sonuc.tiklananDiv = [...document.querySelectorAll('[onclick]')]
    .filter(e => !/^(A|BUTTON|INPUT|SELECT|TEXTAREA|SUMMARY|LABEL)$/.test(e.tagName) && !e.getAttribute('role') && !e.hasAttribute('tabindex'))
    .map(tarif).slice(0, 10);
  // Yatay taşma
  sonuc.tasma = html.scrollWidth > window.innerWidth + 1 ? html.scrollWidth - window.innerWidth : 0;
  if (sonuc.tasma) {
    sonuc.tasanlar = [...document.querySelectorAll('body *')].filter(e => {
      const r = e.getBoundingClientRect(); return r.right > window.innerWidth + 1 && r.width > 0;
    }).slice(0, 5).map(tarif);
  }
  // CSS taraması
  const css = {reducedMotion: false, transitionAll: [], yerlesimAnimasyonu: [], gradyanMetin: [], erisilemeyen: 0};
  const yerlesim = /^(width|height|top|left|right|bottom|margin.*|padding.*|font-size)$/;
  const tara = (kurallar) => {
    for (const k of kurallar) {
      try {
        if (k.media && /prefers-reduced-motion/.test(k.media.mediaText || k.conditionText || '')) css.reducedMotion = true;
        if (k.conditionText && /prefers-reduced-motion/.test(k.conditionText)) css.reducedMotion = true;
        if (k.type === 7 /* keyframes */) {
          for (const kf of k.cssRules) for (let i = 0; i < kf.style.length; i++) {
            if (yerlesim.test(kf.style[i])) { css.yerlesimAnimasyonu.push(k.name + ': ' + kf.style[i]); break; }
          }
        }
        if (k.style) {
          const t = k.style.transitionProperty || '';
          if (/(^|,\s*)all\b/.test(t) && (k.style.transitionDuration || '') !== '0s') css.transitionAll.push(k.selectorText);
          const clip = k.style.backgroundClip || k.style.webkitBackgroundClip || '';
          if (clip === 'text' && /gradient/.test(k.style.backgroundImage || k.style.background || '')) css.gradyanMetin.push(k.selectorText);
        }
        if (k.cssRules) tara(k.cssRules);
      } catch (e) {}
    }
  };
  for (const s of document.styleSheets) { try { tara(s.cssRules); } catch (e) { css.erisilemeyen++; } }
  css.yerlesimAnimasyonu = [...new Set(css.yerlesimAnimasyonu)].slice(0, 10);
  sonuc.css = css;
  sonuc.animasyonVar = document.getAnimations().length > 0 || css.yerlesimAnimasyonu.length > 0;
  // Marka adı translate="no" mu?
  sonuc.markaCevirisiz = [];
  if (marka && marka.length) {
    const yuruyucu = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = yuruyucu.nextNode())) {
      for (const m of marka) {
        if (n.nodeValue.toUpperCase().includes(m.toUpperCase()) && !n.parentElement.closest('[translate="no"]')) {
          sonuc.markaCevirisiz.push(tarif(n.parentElement));
        }
      }
    }
    sonuc.markaCevirisiz = [...new Set(sonuc.markaCevirisiz)].slice(0, 10);
  }
  // LCP ve CLS
  const d = window.__denetim || {};
  if (d.lcp) {
    const e = d.lcp.element;
    sonuc.lcp = {
      zaman: Math.round(d.lcp.startTime), url: d.lcp.url || '', boyut: d.lcp.size, oge: tarif(e),
      etiket: e ? e.tagName : null,
      lazy: !!(e && e.getAttribute && e.getAttribute('loading') === 'lazy'),
      fetchpriority: e && e.getAttribute ? (e.getAttribute('fetchpriority') || '') : '',
    };
    if (d.lcp.url) {
      const abs = new URL(d.lcp.url, location.href).href;
      sonuc.lcp.onYuklendi = [...document.querySelectorAll('link[rel="preload"][as="image"]')]
        .some(l => new URL(l.getAttribute('href'), location.href).href === abs || (l.getAttribute('imagesrcset') || '').includes(new URL(abs).pathname));
    }
  }
  sonuc.cls = Math.round((d.cls || 0) * 1000) / 1000;
  // Bağlantılar (sayfa keşfi için)
  const linkler = [...document.querySelectorAll('a[href], link[rel="alternate"][hreflang]')].map(a => a.href);
  sonuc.linkler = [...new Set(linkler)];
  return sonuc;
}
"""

AZALTILMIS_JS = r"""
() => ({
  oynayanVideo: [...document.querySelectorAll('video')].filter(v => !v.paused && !v.ended && v.currentTime > 0).map(v => v.currentSrc || v.src),
  sonsuzAnimasyon: document.getAnimations().filter(a => a.playState === 'running' && a.effect && a.effect.getTiming && a.effect.getTiming().iterations === Infinity).length,
})
"""

AXE_JS = r"""
async () => {
  const r = await axe.run(document, {
    runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice']},
    resultTypes: ['violations', 'incomplete'],
  });
  const kisa = (liste) => liste.map(v => ({
    id: v.id, impact: v.impact, help: v.help, helpUrl: v.helpUrl,
    nodes: v.nodes.slice(0, 6).map(n => ({hedef: n.target.join(' '), ozet: (n.failureSummary || '').split('\n').slice(0, 3).join(' ')})),
    adet: v.nodes.length,
  }));
  return {surum: axe.version, ihlaller: kisa(r.violations), belirsiz: kisa(r.incomplete.filter(v => v.id === 'color-contrast'))};
}
"""


# ---------------------------------------------------------------- yerel sunucu
class _Sessiz(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".mp4": "video/mp4", ".webm": "video/webm", ".avif": "image/avif", ".webp": "image/webp",
        ".woff2": "font/woff2", ".woff": "font/woff", ".svg": "image/svg+xml", ".js": "text/javascript",
        ".mjs": "text/javascript", ".json": "application/json", ".css": "text/css",
    }

    def translate_path(self, path):
        p = super().translate_path(path)
        if not os.path.exists(p) and os.path.exists(p + ".html"):  # "temiz" adresler: /iletisim -> iletisim.html
            return p + ".html"
        return p

    def log_message(self, *a):
        pass


def klasoru_sun(klasor: Path):
    isleyici = functools.partial(_Sessiz, directory=str(klasor))
    sunucu = socketserver.ThreadingTCPServer(("127.0.0.1", 0), isleyici)
    sunucu.daemon_threads = True
    threading.Thread(target=sunucu.serve_forever, daemon=True).start()
    return sunucu, f"http://127.0.0.1:{sunucu.server_address[1]}"


# ---------------------------------------------------------------- yardımcılar
def sayfa_adi(url: str) -> str:
    yol = urllib.parse.urlparse(url).path.strip("/")
    if not yol:
        return "ana-sayfa"
    yol = re.sub(r"(index)?\.html?$", "", yol).strip("/") or "ana-sayfa"
    return re.sub(r"[^a-zA-Z0-9]+", "-", yol).strip("-").lower() or "sayfa"


def html_sayfasi_mi(url: str, koken: str) -> bool:
    p = urllib.parse.urlparse(url)
    if f"{p.scheme}://{p.netloc}" != koken or p.scheme not in ("http", "https"):
        return False
    son = p.path.rsplit("/", 1)[-1]
    return "." not in son or son.endswith((".html", ".htm"))


def normalize(url: str) -> str:
    p = urllib.parse.urlparse(url)
    return urllib.parse.urlunparse((p.scheme, p.netloc, p.path or "/", "", p.query, ""))


def kb(n: int) -> str:
    return f"{n / 1024:.0f} KB" if n < 1024 * 1024 else f"{n / 1024 / 1024:.1f} MB"


class Bulgular:
    def __init__(self):
        self.liste = []

    def ekle(self, oncelik, sayfa, gorunum, anahtar, ne, neden, oneri, ayrinti=None, kaynak="denetim"):
        self.liste.append(dict(oncelik=oncelik, sayfa=sayfa, gorunum=gorunum, anahtar=anahtar, ne=ne,
                               neden=neden, oneri=oneri, ayrinti=ayrinti or [], kaynak=kaynak))


# ---------------------------------------------------------------- denetim
def kendi_kontroller(b: Bulgular, sayfa: str, gor: dict, v: dict, medya: list, boyut: int, kirik: list, konsol: list, marka):
    g = gor["etiket"]
    mobil = gor["ad"] == "375"
    # --- yalnız bir kez (masaüstünde) bakılanlar: belgeye ait, görünüme bağlı olmayanlar
    if not mobil:
        if not v.get("viewport"):
            b.ekle("P0", sayfa, "tümü", "viewport-yok", "Viewport etiketi yok.",
                   "Telefonda sayfa küçülmüş masaüstü gibi görünür.",
                   'head içine <meta name="viewport" content="width=device-width, initial-scale=1"> ekleyin.')
        elif re.search(r"user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?\b", v["viewport"]):
            b.ekle("P1", sayfa, "tümü", "viewport-yakinlastirma", "Yakınlaştırma kapatılmış (viewport).",
                   "Az gören ziyaretçi metni büyütemez.", "user-scalable=no ve maximum-scale değerlerini kaldırın.",
                   [v["viewport"]])
        if not v.get("lang"):
            b.ekle("P1", sayfa, "tümü", "lang-yok", "<html lang> yok.",
                   "Ekran okuyucu yanlış dilde okur; Türkçede CSS büyük harf dönüşümü 'i'yi 'İ' yerine 'I' yapar.",
                   'Türkçe sayfada <html lang="tr">, İngilizce sayfada <html lang="en"> yazın.')
        elif v.get("turkceOrani", 0) > 0.02 and not v["lang"].lower().startswith("tr"):
            b.ekle("P1", sayfa, "tümü", "lang-uyumsuz", f'Metin Türkçe görünüyor ama lang="{v["lang"]}".',
                   "Büyük harfte 'KİŞİSEL' yerine 'KISISEL' çıkar, heceleme ve ekran okuyucu yanlış çalışır.",
                   '<html lang="tr"> yapın (İngilizce sürüm ayrı sayfada lang="en" kalmalı).')
        elif v["lang"].lower().startswith("tr") and v.get("turkceOrani", 1) < 0.003 and len(v.get("basliklar", [])) > 0:
            b.ekle("P2", sayfa, "tümü", "lang-uyumsuz", 'lang="tr" ama metinde neredeyse hiç Türkçe harf yok.',
                   "İngilizce sayfa Türkçe olarak işaretlenmiş olabilir.", "İngilizce sayfalarda lang=\"en\" kullanın.")
        if not v.get("title"):
            b.ekle("P1", sayfa, "tümü", "title-yok", "Sayfa başlığı (<title>) yok.",
                   "Sekmede ve Google'da sayfanın adı görünmez.", "Her sayfaya kendine özgü bir <title> yazın.")
        hs = v.get("basliklar", [])
        h1 = [h for h in hs if h["d"] == 1]
        if not h1:
            b.ekle("P1", sayfa, "tümü", "h1-yok", "Sayfada H1 başlığı yok.",
                   "Sayfanın ana konusu ekran okuyucuya ve arama motoruna belirsiz kalır.", "Sayfaya tek bir H1 ekleyin.")
        elif len(h1) > 1:
            b.ekle("P2", sayfa, "tümü", "h1-cok", f"{len(h1)} adet H1 var.", "Sayfanın ana başlığı belirsizleşir.",
                   "Tek H1 bırakın, diğerlerini H2 yapın.", [h["metin"] for h in h1])
        onceki = 0
        for h in hs:
            if onceki and h["d"] > onceki + 1:
                b.ekle("P2", sayfa, "tümü", "baslik-atlama", f"Başlık düzeyi atlanmış: H{onceki} → H{h['d']}.",
                       "Ekran okuyucu kullanıcısı sayfanın yapısını yanlış anlar.",
                       "Başlıkları sırayla kullanın; görünüşü CSS ile ayarlayın.", [h["metin"]])
                break
            onceki = h["d"]
        if v.get("altsizGorsel"):
            b.ekle("P1", sayfa, "tümü", "alt-yok", f"{len(v['altsizGorsel'])} görselin alt metni yok.",
                   "Ekran okuyucu görseli tanıtamaz; görsel yüklenmezse yerinde hiçbir şey yazmaz.",
                   'Anlamlı görsele Türkçe alt metin yazın; süs görseline alt="" verin.', v["altsizGorsel"])
        if v.get("olcusuzGorsel"):
            b.ekle("P3", sayfa, "tümü", "olcusuz-gorsel", f"{len(v['olcusuzGorsel'])} görselde width/height yok.",
                   "Görsel yüklenince metin zıplayabilir (düzen kayması).", "<img> etiketlerine width ve height yazın.",
                   v["olcusuzGorsel"])
        if v.get("tiklananDiv"):
            b.ekle("P1", sayfa, "tümü", "tiklanan-div", "Tıklanan ama düğme olmayan öğe var.",
                   "Klavyeyle ve ekran okuyucuyla kullanılamaz.", "<div onclick> yerine <button> ya da <a> kullanın.",
                   v["tiklananDiv"])
        css = v.get("css", {})
        if v.get("animasyonVar") and not css.get("reducedMotion"):
            b.ekle("P2", sayfa, "tümü", "reduced-motion-css", "Hareket var ama CSS'te prefers-reduced-motion kuralı yok.",
                   "Hareketten rahatsız olan (baş dönmesi, dikkat sorunu) ziyaretçi için kapatma yok.",
                   "@media (prefers-reduced-motion: reduce) içinde animasyonları kapatın; GSAP'ta gsap.matchMedia() kullanın.")
        if css.get("transitionAll"):
            b.ekle("P3", sayfa, "tümü", "transition-all", "transition: all kullanılmış.",
                   "Beklenmeyen özellikler de canlanır, performans düşer.",
                   "Yalnızca transform ve opacity'yi canlandırın.", css["transitionAll"][:5])
        if css.get("yerlesimAnimasyonu"):
            b.ekle("P3", sayfa, "tümü", "yerlesim-animasyonu", "Animasyon yerleşim özelliklerini (left, width, margin…) değiştiriyor.",
                   "Telefonda takılma yapar.", "Bunun yerine transform: translate/scale kullanın.", css["yerlesimAnimasyonu"])
        if css.get("gradyanMetin"):
            b.ekle("P3", sayfa, "tümü", "gradyan-metin", "Gradyan metin kullanılmış.",
                   "Listedeki 'yapay zekâ izi'; okunurluğu ve kontrast ölçümünü bozar.",
                   "Düz renk kullanın; vurguyu tek bir yerde başka yolla yapın.", css["gradyanMetin"][:5])
        if v.get("koyuZemin") and "dark" not in (v.get("colorScheme") or ""):
            b.ekle("P3", sayfa, "tümü", "color-scheme", "Koyu zemin var ama color-scheme: dark yok.",
                   "Kaydırma çubuğu, form alanları ve seçim rengi açık temada kalır.",
                   ":root { color-scheme: dark } ekleyin.")
        if not v.get("themeColor"):
            b.ekle("P3", sayfa, "tümü", "theme-color", 'meta name="theme-color" yok.',
                   "Telefonda tarayıcı çubuğu sayfa zeminiyle uyuşmaz.",
                   f'<meta name="theme-color" content="{"#000000" if v.get("koyuZemin") else "#ffffff"}"> ekleyin.')
        if marka and v.get("markaCevirisiz"):
            b.ekle("P3", sayfa, "tümü", "marka-ceviri", 'Marka adı translate="no" ile korunmamış.',
                   "Otomatik çeviri marka adını çevirebilir ya da bozabilir.",
                   'Marka adını saran öğeye translate="no" ekleyin.', v["markaCevirisiz"])
        if konsol:
            b.ekle("P2", sayfa, "tümü", "konsol-hatasi", f"Tarayıcı konsolunda {len(konsol)} hata var.",
                   "Bir şey çalışmıyor olabilir (animasyon, form, menü).", "Hataları geliştirici araçlarında açıp düzeltin.",
                   konsol[:5])
    # --- her görünümde bakılanlar
    if kirik:
        b.ekle("P1", sayfa, g, "kirik-dosya", f"{len(kirik)} dosya yüklenemedi (404/500).",
               "Görsel, yazı tipi ya da kod eksik kalır.", "Dosya yollarını düzeltin.", kirik[:8])
    if mobil and v.get("tasma"):
        b.ekle("P1", sayfa, g, "yatay-tasma", f"Telefonda sayfa yana {v['tasma']} px taşıyor.",
               "Sayfa yana kayar, düzen bozuk görünür.", "Taşan öğeye max-width: 100% verin.", v.get("tasanlar", []))
    for vid in v.get("videolar", []):
        if vid["gizli"]:
            continue
        if vid["autoplay"] and not vid["muted"]:
            b.ekle("P1", sayfa, g, "video-sesli", "Otomatik oynayan video sessiz (muted) değil.",
                   "Tarayıcılar sesli otomatik oynatmayı engeller; video hiç başlamaz.", "muted ekleyin.", [vid["tarif"]])
        if vid["autoplay"] and not vid["playsinline"]:
            b.ekle("P2", sayfa, g, "video-playsinline", "Otomatik video playsinline değil.",
                   "iPhone'da video tam ekrana atlayabilir.", "playsinline ekleyin.", [vid["tarif"]])
        if not vid["poster"]:
            b.ekle("P2", sayfa, g, "video-poster", "Videonun poster görseli yok.",
                   "Video yüklenene kadar boş kutu görünür; LCP gecikir.",
                   "İlk kareden ya da en karakteristik kareden bir poster verin (telefon ve masaüstü için ayrı).",
                   [vid["tarif"]])
        uzun = vid["loop"] or (vid["sure"] or 0) > 5
        if (vid["autoplay"] or vid["oynuyor"]) and not vid["controls"] and uzun and not v.get("durdurDugmesiVar"):
            b.ekle("P2", sayfa, g, "video-durdur", "5 saniyeden uzun / döngülü otomatik video için durdurma düğmesi yok.",
                   "WCAG 2.2.2: 5 sn'den uzun hareket durdurulabilmeli.", "Görünür bir 'Durdur' / 'Atla' düğmesi ekleyin.",
                   [vid["tarif"]])
    if mobil and medya:
        b.ekle("P1", sayfa, g, "mobil-video", "Telefonda video dosyası indiriliyor.",
               "Mobil veri harcar ve sayfa geç açılır; gizlemek yetmez, video hiç istenmemeli.",
               "Videoyu yalnızca (min-width: 768px) ve azaltılmış hareket kapalıyken JavaScript ile ekleyin; telefonda poster gösterin.",
               [f"{u} ({kb(s)})" for u, s in medya[:5]])
    esik = (3 * 1024 * 1024, 1.5 * 1024 * 1024) if mobil else (8 * 1024 * 1024, 5 * 1024 * 1024)
    if boyut > esik[0]:
        b.ekle("P1", sayfa, g, "agirlik", f"Sayfa ağırlığı {kb(boyut)}.", "Telefonda yavaş açılır.",
               "Görselleri WebP/AVIF yapın, boyutlandırın; videoyu küçültün.")
    elif boyut > esik[1]:
        b.ekle("P2", sayfa, g, "agirlik", f"Sayfa ağırlığı {kb(boyut)}.", "Hedefin üstünde.",
               "En büyük dosyalara bakın (aşağıdaki tablo).")
    lcp = v.get("lcp")
    if lcp:
        if lcp.get("lazy"):
            b.ekle("P1", sayfa, g, "lcp-lazy", "Ekranın ana görseli (LCP) loading=\"lazy\".",
                   "Ana görsel geç yüklenir; Google hız puanı düşer.", "Ana görselden loading=\"lazy\" kaldırın.", [lcp["oge"]])
        elif lcp.get("url") and not lcp.get("onYuklendi") and lcp.get("fetchpriority") != "high":
            b.ekle("P2", sayfa, g, "lcp-oncelik", "Ana görsel (LCP) öncelikli yüklenmiyor.",
                   "Video hero'da LCP posterdir; öncelik verilmezse geç görünür.",
                   'Postere <link rel="preload" as="image" fetchpriority="high"> ya da <img fetchpriority="high"> verin.',
                   [lcp["oge"], lcp["url"]])
        if lcp.get("zaman", 0) > 2500:
            b.ekle("P3", sayfa, g, "lcp-yavas", f"Yerel ölçümde LCP {lcp['zaman']} ms çıktı (doğrulanmalı).",
                   "Yerel tek ölçüm oynak olabilir; tekrar ederse gerçek ağda daha da yavaş olur.",
                   "--lighthouse ile ya da PageSpeed Insights ile doğrulayın; ana görseli küçültün ve öne alın.")
    if v.get("cls", 0) > 0.1:
        b.ekle("P2", sayfa, g, "cls", f"Düzen kayması (CLS) {v['cls']}.", "İçerik yüklenirken zıplıyor.",
               "Görsellere ölçü verin, yazı tipine font-display: swap ve uygun yedek font verin.")


def axe_bulgulari(b: Bulgular, sayfa: str, gor: dict, axe: dict, gorulen: dict):
    for ihl in axe.get("ihlaller", []):
        anahtar = (sayfa, ihl["id"])
        if anahtar in gorulen:
            gorulen[anahtar]["gorunum"] = "tümü"  # aynı kural öbür görünümde de çıktı
            continue
        onc = AXE_ETKI_ONCELIK.get(ihl.get("impact") or "minor", "P3")
        if ihl["id"] in ("color-contrast",):
            onc = "P1"
        ne = AXE_TR.get(ihl["id"], ihl["help"])
        b.ekle(onc, sayfa, gor["etiket"], ihl["id"], f"{ne} ({ihl['adet']} öğe)", f"axe-core kuralı: {ihl['id']}",
               f"Ayrıntı: {ihl['helpUrl']}", [f"{n['hedef']} — {n['ozet']}" for n in ihl["nodes"]], kaynak="axe")
        gorulen[anahtar] = b.liste[-1]
    for bel in axe.get("belirsiz", []):
        anahtar = (sayfa, "contrast-belirsiz")
        if anahtar in gorulen:
            gorulen[anahtar]["gorunum"] = "tümü"
            continue
        b.ekle("P3", sayfa, gor["etiket"], "kontrast-elle",
               f"{bel['adet']} öğenin kontrastı otomatik ölçülemedi (video/görsel/gradyan üstünde metin).",
               "axe arka planı göremediği yerlerde karar veremez.",
               "Ekran görüntüsünde bu metinlere gözle bakın; gerekirse koyu katman ekleyin.",
               [n["hedef"] for n in bel["nodes"]], kaynak="axe")
        gorulen[anahtar] = b.liste[-1]


def lighthouse_calistir(url: str, cikti: Path, chrome_yolu: str) -> dict:
    npx = shutil.which("npx")
    if not npx:
        return {"hata": "Node/npx bulunamadı"}
    cikti.mkdir(parents=True, exist_ok=True)
    taban = cikti / sayfa_adi(url)
    ortam = dict(os.environ, CHROME_PATH=chrome_yolu)
    komut = [npx, "--yes", "lighthouse", url, "--quiet", "--output=json", "--output=html",
             f"--output-path={taban}", "--form-factor=mobile",
             "--only-categories=performance,accessibility,best-practices,seo",
             "--chrome-flags=--headless=new --no-sandbox --disable-gpu"]
    try:
        p = subprocess.run(komut, env=ortam, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    except subprocess.TimeoutExpired:
        return {"hata": "Lighthouse zaman aşımı"}
    js = Path(str(taban) + ".report.json")
    if not js.exists():
        return {"hata": (p.stderr or p.stdout or "çıktı yok").strip()[-400:]}
    veri = json.loads(js.read_text(encoding="utf-8"))
    puan = {k: (round(c["score"] * 100) if c.get("score") is not None else None) for k, c in veri["categories"].items()}
    a = veri.get("audits", {})
    olc = {k: a.get(k, {}).get("displayValue", "") for k in
           ("largest-contentful-paint", "cumulative-layout-shift", "total-blocking-time", "total-byte-weight")}
    kalanlar = []
    for kat in veri["categories"].values():
        for ref in kat.get("auditRefs", []):
            au = a.get(ref["id"], {})
            if ref.get("weight", 0) > 0 and au.get("score") is not None and au["score"] < 0.9:
                kalanlar.append(f"{kat['title']}: {au.get('title', ref['id'])}")
    return {"puan": puan, "olcum": olc, "html": str(taban) + ".report.html", "kalanlar": kalanlar[:12],
            "uyari": "Windows'ta geçici klasör silme hatası (EPERM) zararsızdır." if "EPERM" in (p.stderr or "") else ""}


def denetle(args):
    from playwright.sync_api import sync_playwright

    hedef = args.hedef
    sunucu = None
    if re.match(r"^https?://", hedef):
        p = urllib.parse.urlparse(hedef)
        if p.hostname not in ("localhost", "127.0.0.1", "::1") and not (p.hostname or "").endswith((".localhost", ".test")):
            print("Uyarı: bu betik yerel (localhost) siteler için yazıldı; canlı siteyi denetlemek yapımcının onayıyla yapılmalı.")
            if not args.canli:
                sys.exit("Durduruldu. Canlı adres için --canli ekleyin (yalnız okuma yapılır).")
        koken = f"{p.scheme}://{p.netloc}"
        baslangic = [hedef]
    else:
        klasor = Path(hedef).resolve()
        if not klasor.is_dir():
            sys.exit(f"Klasör bulunamadı: {klasor}")
        sunucu, koken = klasoru_sun(klasor)
        baslangic = [koken + "/"]
    if args.sayfa:
        baslangic = [urllib.parse.urljoin(koken + "/", s.lstrip("/")) if not s.startswith("http") else s for s in args.sayfa]
    tara = not args.sayfa

    zaman = dt.datetime.now().strftime("%Y%m%d-%H%M")
    cikti = Path(args.cikti).resolve() if args.cikti else Path.cwd() / "site-denetim" / zaman
    ekran = cikti / "ekran"
    ekran.mkdir(parents=True, exist_ok=True)

    b = Bulgular()
    sayfalar = []  # özet tablo
    axe_ok = AXE.exists()
    axe_surum = None
    axe_gorulen: dict = {}
    axe_kurallari: dict = {}

    with sync_playwright() as pw:
        tarayici = pw.chromium.launch(channel="chrome") if args.tarayici == "chrome" else pw.chromium.launch()
        chrome_yolu = pw.chromium.executable_path
        baglamlar = {}
        for gor in GORUNUMLER:
            baglamlar[gor["ad"]] = tarayici.new_context(
                viewport=gor["viewport"], is_mobile=gor["is_mobile"], has_touch=gor["has_touch"],
                device_scale_factor=gor["device_scale_factor"], locale="tr-TR")
            baglamlar[gor["ad"]].add_init_script(INIT_JS)
        azaltilmis = tarayici.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")

        kuyruk = list(dict.fromkeys(normalize(u) for u in baslangic))
        gezilen = set()
        while kuyruk and len(gezilen) < args.en_fazla:
            url = kuyruk.pop(0)
            if url in gezilen:
                continue
            gezilen.add(url)
            yol = urllib.parse.urlparse(url).path or "/"
            print(f"→ {yol}")
            satir = {"yol": yol, "url": url, "ekran": {}, "agirlik": {}, "lcp": {}}
            for gor in GORUNUMLER:
                sayfa = baglamlar[gor["ad"]].new_page()
                medya, kirik, konsol, boyutlar = [], [], [], {}

                def yanit(r, medya=medya, kirik=kirik, boyutlar=boyutlar):
                    try:
                        uzunluk = int(r.headers.get("content-length") or 0)
                    except ValueError:
                        uzunluk = 0
                    boyutlar[r.url] = max(boyutlar.get(r.url, 0), uzunluk)
                    if r.status >= 400:
                        kirik.append(f"{r.status} {r.url}")
                    if r.request.resource_type == "media" or re.search(r"\.(mp4|webm|mov|m3u8|m4v)(\?|$)", r.url):
                        medya.append((r.url, uzunluk))

                sayfa.on("response", yanit)
                sayfa.on("console", lambda m, konsol=konsol: konsol.append(m.text[:200]) if m.type == "error" else None)
                sayfa.on("pageerror", lambda e, konsol=konsol: konsol.append(str(e)[:200]))
                try:
                    cevap = sayfa.goto(url, wait_until="load", timeout=45000)
                    try:
                        sayfa.wait_for_load_state("networkidle", timeout=8000)
                    except Exception:
                        pass
                    sayfa.wait_for_timeout(1200)
                except Exception as e:
                    b.ekle("P0", yol, gor["etiket"], "acilmiyor", "Sayfa açılmadı.", str(e)[:200], "Adresi ve sunucuyu kontrol edin.")
                    sayfa.close()
                    continue
                if cevap and cevap.status >= 400:
                    b.ekle("P0", yol, gor["etiket"], "http-hata", f"Sayfa {cevap.status} döndürüyor.", "Sayfa açılmıyor.",
                           "Dosyanın var olduğundan ve bağlantının doğru olduğundan emin olun.")
                v = sayfa.evaluate(TOPLA_JS, args.marka or [])
                satir["lang"] = v.get("lang") or "—"
                # axe
                axe = {}
                if axe_ok:
                    try:
                        sayfa.add_script_tag(path=str(AXE))
                        axe = sayfa.evaluate(AXE_JS)
                        axe_surum = axe.get("surum")
                        axe_kurallari.setdefault(yol, set()).update(i["id"] for i in axe.get("ihlaller", []))
                        axe_bulgulari(b, yol, gor, axe, axe_gorulen)
                    except Exception as e:
                        b.ekle("P2", yol, gor["etiket"], "axe-calismadi", "axe-core çalışmadı.", str(e)[:200],
                               "Sayfanın içerik güvenlik politikasını (CSP) kontrol edin.")
                toplam = sum(boyutlar.values())
                kendi_kontroller(b, yol, gor, v, medya, toplam, kirik, konsol, args.marka)
                # ekran görüntüsü
                dil = (v.get("lang") or "dil-yok").split("-")[0].lower()
                ad = sayfa_adi(url)
                if ad == dil:
                    ad = "ana-sayfa"
                elif ad.startswith(dil + "-"):
                    ad = ad[len(dil) + 1:]
                dosya = ekran / f"{dil}-{ad}-{gor['ad']}.png"
                try:
                    sayfa.mouse.move(0, 0)
                    sayfa.screenshot(path=str(dosya), full_page=True, animations="disabled")
                    satir["ekran"][gor["ad"]] = str(dosya)
                except Exception as e:
                    satir["ekran"][gor["ad"]] = f"(alınamadı: {e})"
                buyukler = sorted(boyutlar.items(), key=lambda x: -x[1])[:3]
                satir["agirlik"][gor["ad"]] = (toplam, buyukler)
                satir["lcp"][gor["ad"]] = v.get("lcp")
                satir.setdefault("cls", {})[gor["ad"]] = v.get("cls")
                if tara and gor["ad"] == "1440":
                    for l in v.get("linkler", []):
                        l = normalize(l)
                        if html_sayfasi_mi(l, koken) and l not in gezilen and l not in kuyruk:
                            kuyruk.append(l)
                sayfa.close()
            # azaltılmış hareket
            sayfa = azaltilmis.new_page()
            try:
                sayfa.goto(url, wait_until="load", timeout=45000)
                sayfa.wait_for_timeout(1500)
                az = sayfa.evaluate(AZALTILMIS_JS)
                if az["oynayanVideo"]:
                    b.ekle("P1", yol, "azaltılmış hareket", "rm-video",
                           "Ziyaretçi 'hareketi azalt' dediği hâlde video oynuyor.",
                           "Baş dönmesi / dikkat sorunu olan ziyaretçiyi rahatsız eder.",
                           "matchMedia('(prefers-reduced-motion: reduce)') doğruysa videoyu başlatmayın, posteri gösterin.",
                           az["oynayanVideo"])
                if az["sonsuzAnimasyon"]:
                    b.ekle("P2", yol, "azaltılmış hareket", "rm-animasyon",
                           f"'Hareketi azalt' açıkken {az['sonsuzAnimasyon']} sonsuz animasyon dönüyor.",
                           "Bitmeyen hareket durdurulamaz.", "Bu animasyonları reduced-motion altında kapatın.")
                satir["azaltilmis"] = "uyuyor" if not (az["oynayanVideo"] or az["sonsuzAnimasyon"]) else "uymuyor"
            except Exception as e:
                satir["azaltilmis"] = f"bakılamadı ({e})"
            sayfa.close()
            sayfalar.append(satir)

        # axe çalıştıysa çakışan kendi bulgularımızı düşür
        if axe_ok:
            b.liste = [x for x in b.liste
                       if not (x["kaynak"] == "denetim" and CAKISMA.get(x["anahtar"], set()) & axe_kurallari.get(x["sayfa"], set()))]

        lh = {}
        if args.lighthouse:
            print("Lighthouse çalışıyor (her sayfa ~20-60 sn)…")
            for s in sayfalar:
                lh[s["yol"]] = lighthouse_calistir(s["url"], cikti / "lighthouse", chrome_yolu)
        tarayici.close()
    if sunucu:
        sunucu.shutdown()

    rapor = rapor_yaz(cikti, hedef, sayfalar, b.liste, axe_surum, lh, args)
    (cikti / "bulgular.json").write_text(json.dumps({"sayfalar": sayfalar, "bulgular": b.liste, "lighthouse": lh},
                                                    ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    say = sayim(b.liste)
    print(f"\nBitti. P0: {say['P0']}  P1: {say['P1']}  P2: {say['P2']}  P3: {say['P3']}")
    print(f"Rapor: {rapor}")
    return 2 if say["P0"] else 1 if say["P1"] else 0


def sayim(bulgular) -> dict:
    """Aynı bulgu birden çok sayfada/görünümde çıktıysa bir kez sayılır (rapordaki madde sayısı)."""
    return {k: len({(x["anahtar"], x["ne"]) for x in bulgular if x["oncelik"] == k}) for k in ("P0", "P1", "P2", "P3")}


def rapor_yaz(cikti: Path, hedef, sayfalar, bulgular, axe_surum, lh, args) -> Path:
    say = sayim(bulgular)
    S = []
    S.append(f"# Site denetim raporu\n")
    S.append(f"*Tarih: {dt.datetime.now().strftime('%d.%m.%Y %H:%M')} · Hedef: `{hedef}` · "
             f"{len(sayfalar)} sayfa · Görünümler: 375 px ve 1440 px · axe-core {axe_surum or 'çalışmadı'}*\n")
    if say["P0"]:
        karar = "**Teslim edilemez.** Önce P0 bulgularını düzeltin."
    elif say["P1"]:
        karar = "**Teslimden önce P1 bulguları düzeltilmeli.**"
    else:
        karar = "**Otomatik kapıdan geçti.** Sırada gözle eleştiri (zevk kapısı) var."
    S.append(f"## Özet\n\n{karar}\n")
    S.append("| Öncelik | Adet | Anlamı |\n|---|---|---|")
    for k in ("P0", "P1", "P2", "P3"):
        S.append(f"| {k} | {say[k]} | {ONCELIK_ACIKLAMA[k]} |")
    S.append("")
    S.append("## Sayfalar\n")
    S.append("| Sayfa | lang | Ağırlık (telefon / masaüstü) | LCP öğesi (masaüstü) | Hareketi azalt |\n|---|---|---|---|---|")
    for s in sayfalar:
        ag = " / ".join(kb(s["agirlik"].get(g, (0, []))[0]) for g in ("375", "1440"))
        l = s["lcp"].get("1440") or {}
        lcp = f"`{l.get('oge')}` {l.get('zaman')} ms" if l else "—"
        S.append(f"| `{s['yol']}` | {s.get('lang', '—')} | {ag} | {lcp} | {s.get('azaltilmis', '—')} |")
    S.append("\n*Ağırlık ve LCP yerel sunucuda ölçüldü; gerçek ağda süreler daha uzun olur. Kesin hız ölçümü için yayın öncesi PageSpeed Insights / Lighthouse kullanın.*\n")
    if lh:
        S.append("## Lighthouse (mobil)\n")
        S.append("| Sayfa | Performans | Erişilebilirlik | En iyi uygulamalar | SEO | LCP | CLS | Rapor |\n|---|---|---|---|---|---|---|---|")
        for yol, r in lh.items():
            if "hata" in r:
                S.append(f"| `{yol}` | çalışmadı: {r['hata'][:120].replace('|', '/')} | | | | | | |")
                continue
            p, o = r["puan"], r["olcum"]
            S.append(f"| `{yol}` | {p.get('performance')} | {p.get('accessibility')} | {p.get('best-practices')} | {p.get('seo')} | "
                     f"{o.get('largest-contentful-paint')} | {o.get('cumulative-layout-shift')} | `{r['html']}` |")
        for yol, r in lh.items():
            if r.get("kalanlar"):
                S.append(f"\nLighthouse'un düşük puan verdiği maddeler (`{yol}`, İngilizce başlıklar):\n")
                S.extend(f"- {k}" for k in r["kalanlar"])
        S.append("\n*Önerilen hedef: Performans ≥ 90, Erişilebilirlik 100, SEO 100, En iyi uygulamalar ≥ 95. Yerel ölçüm canlıdan farklıdır.*\n")
    S.append("## Bulgular (önem sırasıyla)\n")
    if not bulgular:
        S.append("Otomatik denetim bulgu çıkarmadı.\n")
    sira = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
    for k in ("P0", "P1", "P2", "P3"):
        grup = [x for x in bulgular if x["oncelik"] == k]
        if not grup:
            continue
        S.append(f"### {k} — {ONCELIK_ACIKLAMA[k]}\n")
        # aynı bulguyu birden çok sayfada birleştir
        birlesik = {}
        for x in grup:
            anahtar = (x["anahtar"], x["ne"])
            birlesik.setdefault(anahtar, {**x, "sayfalar": []})["sayfalar"].append(f"`{x['sayfa']}` ({x['gorunum']})")
        for i, x in enumerate(sorted(birlesik.values(), key=lambda y: (sira[y["oncelik"]], y["anahtar"])), 1):
            S.append(f"**{k}.{i} {x['ne']}**  ")
            S.append(f"Nerede: {', '.join(dict.fromkeys(x['sayfalar']))}  ")
            S.append(f"Neden önemli: {x['neden']}  ")
            S.append(f"Ne yapılmalı: {x['oneri']}")
            if x["ayrinti"]:
                S.append("")
                for a in x["ayrinti"][:6]:
                    S.append(f"- `{str(a)[:220]}`")
            S.append("")
    S.append("## Ekran görüntüleri\n")
    S.append("| Sayfa | Telefon (375 px) | Masaüstü (1440 px) |\n|---|---|---|")
    for s in sayfalar:
        S.append(f"| `{s['yol']}` | `{s['ekran'].get('375', '—')}` | `{s['ekran'].get('1440', '—')}` |")
    S.append("\n## Otomatik denetimin göremedikleri\n")
    S.append("- **Zevk ve özgünlük:** Kalıp görünüm, yapay zekâ izleri, markaya uygunluk. Ekran görüntülerine "
             "`references/kalip-tasarim-izleri.md` listesiyle gözle bakın (zevk kapısı).\n"
             "- **Video/görsel üstündeki metnin kontrastı:** axe ölçemez; ekran görüntüsünde kontrol edin.\n"
             "- **Klavye ile gezinme sırası ve odak görünürlüğü:** Tab tuşuyla bir kez elle gezin.\n"
             "- **Gerçek telefon:** Dokunma, kaydırma hissi, iPhone Safari'de video. Bir kez gerçek cihazda açın.\n"
             "- **Metin kalitesi, SEO ve yasal metinler:** `karevoya-web-seo` becerisi.\n")
    yol = cikti / "rapor.md"
    yol.write_text("\n".join(S), encoding="utf-8")
    return yol


def main():
    ap = argparse.ArgumentParser(description="Teslim öncesi yerel site denetimi (Türkçe rapor).")
    ap.add_argument("hedef", help="Site klasörü (ör. dist) ya da http://localhost:4321 gibi yerel adres")
    ap.add_argument("--sayfa", action="append", help="Denetlenecek yol (birden çok kez verilebilir)")
    ap.add_argument("--en-fazla", type=int, default=30)
    ap.add_argument("--cikti")
    ap.add_argument("--marka", action="append")
    ap.add_argument("--lighthouse", action="store_true")
    ap.add_argument("--tarayici", choices=["chromium", "chrome"], default="chromium")
    ap.add_argument("--canli", action="store_true", help="Yerel olmayan adrese (yalnız okuma) izin ver")
    args = ap.parse_args()
    if not AXE.exists():
        print(f"Uyarı: axe-core bulunamadı ({AXE}); erişilebilirlik denetimi yapılmayacak.")
    sys.exit(denetle(args))


if __name__ == "__main__":
    main()
