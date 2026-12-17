# -*- coding: utf-8 -*-
"""karevoya-grafik betiklerinin ortak parçaları (doğrudan çalıştırılmaz).

Hepsi şu Python ile çalışır:
    python
"""
import html
import json
import os
import re
import sys
from pathlib import Path

# Windows konsolunda Türkçe harfler bozulmasın
for _akis in (sys.stdout, sys.stderr):
    try:
        _akis.reconfigure(encoding="utf-8")
    except Exception:
        pass

# --- Hazır ölçüler (piksel). Teslimden önce platformun güncel ölçüsünü kontrol et. ---
HAZIR_OLCULER = {
    "instagram-dikey": (1080, 1350),
    "instagram-kare": (1080, 1080),
    "instagram-yatay": (1080, 566),
    "story": (1080, 1920),
    "reels-kapak": (1080, 1920),
    "tiktok": (1080, 1920),
    "youtube-kapak": (1280, 720),
    "youtube-banner": (2560, 1440),
    "youtube-profil": (800, 800),
    "facebook-gonderi": (1080, 1350),
    "facebook-kapak": (1640, 624),
    "linkedin-gonderi": (1200, 1200),
    "linkedin-kapak": (1584, 396),
    "x-gonderi": (1600, 900),
    "link-onizleme": (1200, 630),
    "whatsapp-durum": (1080, 1920),
}

# Baskı sayfaları (mm, en x boy, kesim ölçüsü; taşma payı ayrıca eklenir)
SAYFALAR_MM = {
    "A3": (297, 420),
    "A4": (210, 297),
    "A5": (148, 210),
    "A6": (105, 148),
    "DL": (99, 210),
    "kartvizit": (85, 55),
    "kare-menu": (210, 210),
    "50x70": (500, 700),
    "70x100": (700, 1000),
}

MM_PX = 96 / 25.4  # CSS pikseli / mm


def hata(mesaj, kod=2):
    print(f"HATA: {mesaj}", file=sys.stderr)
    sys.exit(kod)


def olcu_coz(metin):
    """'1080x1350' ya da 'instagram-dikey' -> (1080, 1350)."""
    metin = metin.strip().lower()
    if metin in HAZIR_OLCULER:
        return HAZIR_OLCULER[metin]
    m = re.fullmatch(r"(\d+)\s*[x×]\s*(\d+)", metin)
    if not m:
        hata(f"Ölçü anlaşılamadı: '{metin}'. Örnek: 1080x1350 ya da "
             f"{', '.join(list(HAZIR_OLCULER)[:5])} ...")
    return int(m.group(1)), int(m.group(2))


def sayfa_coz(metin):
    """'A4' ya da '210x297' (mm) -> (en_mm, boy_mm)."""
    t = metin.strip()
    for ad, olc in SAYFALAR_MM.items():
        if ad.lower() == t.lower():
            return olc
    m = re.fullmatch(r"(\d+(?:\.\d+)?)\s*[x×]\s*(\d+(?:\.\d+)?)\s*(mm)?", t.lower())
    if not m:
        hata(f"Sayfa ölçüsü anlaşılamadı: '{metin}'. Örnek: A4, A5, 210x297")
    return float(m.group(1)), float(m.group(2))


# --- Tokenlar ---

def json_oku(yol):
    try:
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        hata(f"Dosya bulunamadı: {yol}")
    except json.JSONDecodeError as e:
        hata(f"{yol} bozuk JSON (satır {e.lineno}): {e.msg}")


def token_degeri(deger):
    """{'hex': '#..'} biçimini de kabul et."""
    if isinstance(deger, dict) and "hex" in deger:
        return deger["hex"]
    return deger


def tokenlari_duzlestir(tokens):
    """tokens.json -> {'--renk-ana': '#8B2E16', ...}. '_' ile başlayan ve liste
    değerli alanlar (CMYK, kontrast çiftleri) CSS'e yazılmaz."""
    cikti = {}

    def gez(on_ek, d):
        for k, v in d.items():
            if k.startswith("_") or k in ("kontrast_ciftleri", "marka", "surum"):
                continue
            if k.endswith("_cmyk"):
                continue
            ad = f"{on_ek}-{k}" if on_ek else k
            v = token_degeri(v)
            if isinstance(v, dict):
                gez(ad, v)
            elif isinstance(v, (str, int, float)):
                cikti["--" + ad.replace("_", "-")] = str(v)
    gez("", tokens)
    return cikti


def token_yolu(tokens, yol):
    """'renk.ana' -> '#8B2E16'. Doğrudan '#fff' verilirse aynen döner."""
    if isinstance(yol, str) and yol.startswith("#"):
        return yol
    d = tokens
    for parca in yol.split("."):
        if not isinstance(d, dict) or parca not in d:
            hata(f"tokens.json içinde '{yol}' yok.")
        d = d[parca]
    return token_degeri(d)


def tema_css(tokens):
    satirlar = [f"  {k}: {v};" for k, v in tokenlari_duzlestir(tokens).items()]
    return ("/* tokens.json'dan üretildi; elle değiştirme, tokens.json'u değiştir. */\n"
            ":root {\n" + "\n".join(satirlar) + "\n}\n")


# --- Renk ve kontrast (WCAG 2.2) ---

def hex_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        hata(f"Renk anlaşılamadı: '#{h}'. Örnek: #1F2A44")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def css_renk_rgb(metin):
    """'rgb(1, 2, 3)' / 'rgba(1,2,3,0.5)' / '#abc' -> ((r,g,b), alfa)."""
    metin = metin.strip()
    if metin.startswith("#"):
        return hex_rgb(metin), 1.0
    m = re.match(r"rgba?\(([^)]+)\)", metin)
    if not m:
        return None, 0.0
    parca = [p.strip() for p in re.split(r"[,\s/]+", m.group(1)) if p.strip()]
    r, g, b = (int(float(x)) for x in parca[:3])
    a = float(parca[3]) if len(parca) > 3 else 1.0
    return (r, g, b), a


def bagil_parlaklik(rgb):
    def kanal(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (kanal(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def kontrast_orani(rgb1, rgb2):
    l1, l2 = bagil_parlaklik(rgb1), bagil_parlaklik(rgb2)
    a, b = max(l1, l2), min(l1, l2)
    return (a + 0.05) / (b + 0.05)


def esik(buyuk_yazi, seviye="AA"):
    """WCAG: normal yazı 4.5, büyük yazı 3.0 (AAA: 7 / 4.5)."""
    if seviye == "AAA":
        return 4.5 if buyuk_yazi else 7.0
    return 3.0 if buyuk_yazi else 4.5


def buyuk_yazi_mi(px, kalinlik):
    """WCAG büyük yazı: >= 24 px, ya da >= 18.66 px ve kalın (>=700)."""
    try:
        kalinlik = int(kalinlik)
    except (TypeError, ValueError):
        kalinlik = 400
    return px >= 24 or (px >= 18.66 and kalinlik >= 700)


# --- Şablon doldurma ---

GORSEL_UZANTI = (".png", ".jpg", ".jpeg", ".webp", ".svg", ".gif", ".avif")


def sablonu_doldur(metin, veri, veri_klasoru):
    """{{alan}} -> HTML'e kaçışlı değer, {{{alan}}} -> ham HTML.
    Eksik alan görünür yer tutucu olur ve listede döner (asla uydurulmaz)."""
    eksikler = []

    def deger_al(ad):
        ad = ad.strip()
        d = veri
        for parca in ad.split("."):
            if isinstance(d, dict) and parca in d:
                d = d[parca]
            else:
                return None, ad
        if isinstance(d, str) and d.lower().endswith(GORSEL_UZANTI) and veri_klasoru:
            p = Path(d)
            if not p.is_absolute():
                p = (Path(veri_klasoru) / p)
            if p.exists():
                d = p.resolve().as_uri()
        return d, ad

    def ham(m):
        d, ad = deger_al(m.group(1))
        if d is None or d == "":
            eksikler.append(ad)
            return f'<span class="yer-tutucu">[GEREKLİ: {html.escape(ad)}]</span>'
        return str(d)

    def kacisli(m):
        d, ad = deger_al(m.group(1))
        if d is None or d == "":
            eksikler.append(ad)
            return f'<span class="yer-tutucu">[GEREKLİ: {html.escape(ad)}]</span>'
        return html.escape(str(d))

    metin = re.sub(r"\{\{\{\s*([^}]+?)\s*\}\}\}", ham, metin)
    metin = re.sub(r"\{\{\s*([^}]+?)\s*\}\}", kacisli, metin)
    return metin, eksikler


def head_ekle(belge, parca):
    """<head> sonuna ekle (yoksa başa)."""
    if re.search(r"</head>", belge, re.I):
        return re.sub(r"</head>", parca + "\n</head>", belge, count=1, flags=re.I)
    return parca + belge


def base_ekle(belge, parca):
    """<head> açılışının hemen arkasına ekle (<base> göreli yollardan önce gelmeli)."""
    m = re.search(r"<head[^>]*>", belge, re.I)
    if m:
        return belge[:m.end()] + parca + belge[m.end():]
    return parca + belge


def lang_tr_var_mi(belge):
    return bool(re.search(r"<html[^>]*\blang\s*=\s*[\"']tr", belge, re.I))


def gecici_klasor():
    import tempfile
    return tempfile.mkdtemp(prefix="karevoya-grafik-")


def klasor_sil(yol):
    import shutil
    shutil.rmtree(yol, ignore_errors=True)


def tarayici_ac(pw):
    try:
        return pw.chromium.launch(args=["--allow-file-access-from-files",
                                        "--font-render-hinting=none"])
    except Exception as e:
        hata("Chromium açılamadı. Kurulum için: "
             "python -m playwright install chromium\n"
             f"Ayrıntı: {e}")

