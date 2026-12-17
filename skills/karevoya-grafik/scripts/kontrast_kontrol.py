# -*- coding: utf-8 -*-
"""WCAG kontrast kontrolü.

Üç kullanım:

1) tokens.json'daki yazı/zemin çiftleri:
   python kontrast_kontrol.py --tokens musteriler/x/brand/tokens.json

2) Tek çift:
   python kontrast_kontrol.py --cift "#FFFFFF" "#C8102E"

3) Resim üstündeki yazı (render edilmiş PNG'de bir bölge):
   python kontrast_kontrol.py --gorsel kapak.png --alan 80,900,920,200 --metin-rengi "#FFFFFF" [--buyuk]
   --alan = x,y,genişlik,yükseklik (piksel). Bölgedeki her pikseli yazı rengiyle
   karşılaştırır; en kötü %5'lik dilime göre karar verir (en karışık yer).

Not: html_gorsel.py --kontrol bunu her yazı için otomatik yapar (yazıyı gizleyip
arkasındaki zemini ölçer).

Çıkış kodu: 0 = hepsi geçti, 1 = en az biri kaldı, 2 = kullanım hatası.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _ortak import (esik, hata, hex_rgb, json_oku,  # noqa: E402
                    kontrast_orani, token_yolu, bagil_parlaklik)


def bolge_olc(img, kutular, metin_rgb, olcek=1.0, en_cok_ornek=6000):
    """img: PIL RGB(A) zemin görseli. kutular: [(x0,y0,x1,y1), ...] CSS pikseli.
    Döner: {'en_kotu', 'p5', 'ortanca', 'ornek'} ya da None."""
    import numpy as np
    dizi = np.asarray(img.convert("RGB"), dtype=np.float64) / 255.0
    H, W = dizi.shape[:2]
    parcalar = []
    for (x0, y0, x1, y1) in kutular:
        a0, b0 = max(0, int(x0 * olcek)), max(0, int(y0 * olcek))
        a1, b1 = min(W, int(round(x1 * olcek))), min(H, int(round(y1 * olcek)))
        if a1 <= a0 or b1 <= b0:
            continue
        parca = dizi[b0:b1, a0:a1].reshape(-1, 3)
        parcalar.append(parca)
    if not parcalar:
        return None
    p = np.concatenate(parcalar)
    if len(p) > en_cok_ornek:
        adim = len(p) // en_cok_ornek
        p = p[::adim]
    lin = np.where(p <= 0.04045, p / 12.92, ((p + 0.055) / 1.055) ** 2.4)
    L = lin @ np.array([0.2126, 0.7152, 0.0722])
    Lm = bagil_parlaklik(metin_rgb)
    yuksek = np.maximum(L, Lm)
    dusuk = np.minimum(L, Lm)
    oran = (yuksek + 0.05) / (dusuk + 0.05)
    return {
        "en_kotu": float(oran.min()),
        "p5": float(np.percentile(oran, 5)),
        "ortanca": float(np.median(oran)),
        "ornek": int(len(oran)),
    }


def sonuc_satiri(ad, oran, gerekli):
    durum = "GEÇTİ" if oran >= gerekli else "KALDI"
    return f"{durum:6} {oran:5.2f}:1 (gereken {gerekli:.1f}:1)  {ad}", oran >= gerekli


def main():
    ap = argparse.ArgumentParser(description="WCAG kontrast kontrolü (Türkçe çıktı)")
    ap.add_argument("--tokens", help="tokens.json (içinde 'kontrast_ciftleri' listesi)")
    ap.add_argument("--cift", nargs=2, metavar=("YAZI", "ZEMIN"), help="iki renk, ör. #FFF #C8102E")
    ap.add_argument("--gorsel", help="render edilmiş PNG/JPG")
    ap.add_argument("--alan", help="x,y,genişlik,yükseklik (piksel)")
    ap.add_argument("--metin-rengi", help="yazı rengi, ör. #FFFFFF")
    ap.add_argument("--buyuk", action="store_true", help="büyük yazı (>=24px ya da >=18.66px kalın): eşik 3:1")
    ap.add_argument("--seviye", choices=["AA", "AAA"], default="AA")
    a = ap.parse_args()

    if not (a.tokens or a.cift or a.gorsel):
        ap.print_help()
        sys.exit(2)

    hepsi_gecti = True

    if a.cift:
        y, z = hex_rgb(a.cift[0]), hex_rgb(a.cift[1])
        oran = kontrast_orani(y, z)
        print("Tek çift:")
        for tur, buyuk in (("normal yazı", False), ("büyük yazı", True)):
            satir, ok = sonuc_satiri(f"{a.cift[0]} yazı, {a.cift[1]} zemin, {tur}", oran, esik(buyuk, a.seviye))
            print("  " + satir)
        hepsi_gecti &= oran >= esik(a.buyuk, a.seviye)

    if a.tokens:
        t = json_oku(a.tokens)
        ciftler = t.get("kontrast_ciftleri", [])
        if not ciftler:
            hata("tokens.json içinde 'kontrast_ciftleri' listesi yok. Örnek: "
                 '[{"yazi": "renk.yazi", "zemin": "renk.zemin", "tur": "normal"}]')
        print(f"tokens.json çiftleri ({a.tokens}):")
        for c in ciftler:
            yazi_hex = token_yolu(t, c["yazi"])
            zemin_hex = token_yolu(t, c["zemin"])
            buyuk = c.get("tur", "normal") == "buyuk"
            oran = kontrast_orani(hex_rgb(yazi_hex), hex_rgb(zemin_hex))
            ad = f"{c['yazi']} ({yazi_hex}) / {c['zemin']} ({zemin_hex}) [{'büyük' if buyuk else 'normal'}]"
            satir, ok = sonuc_satiri(ad, oran, esik(buyuk, a.seviye))
            print("  " + satir)
            hepsi_gecti &= ok

    if a.gorsel:
        if not (a.alan and a.metin_rengi):
            hata("--gorsel ile birlikte --alan ve --metin-rengi gerekli.")
        from PIL import Image
        try:
            x, y, w, h = (int(float(v)) for v in a.alan.split(","))
        except ValueError:
            hata("--alan biçimi: x,y,genişlik,yükseklik (ör. 80,900,920,200)")
        img = Image.open(a.gorsel)
        s = bolge_olc(img, [(x, y, x + w, y + h)], hex_rgb(a.metin_rengi))
        if not s:
            hata("Alan görselin dışında.")
        gerekli = esik(a.buyuk, a.seviye)
        print(f"Resim üstü yazı ({a.gorsel}, alan {a.alan}, yazı {a.metin_rengi}):")
        satir, ok = sonuc_satiri("en karışık %5'lik dilim", s["p5"], gerekli)
        print("  " + satir)
        print(f"         en kötü piksel {s['en_kotu']:.2f}:1, ortanca {s['ortanca']:.2f}:1, {s['ornek']} örnek")
        if not ok:
            print("  Öneri: yazının arkasına koyu/açık bir bant ya da degrade koy, "
                  "yazıyı resmin sakin bölgesine taşı ya da yazı rengini değiştir.")
        hepsi_gecti &= ok

    print("\nSONUÇ: " + ("hepsi geçti." if hepsi_gecti else "en az bir çift KALDI, düzeltmeden gösterme."))
    sys.exit(0 if hepsi_gecti else 1)


if __name__ == "__main__":
    main()
