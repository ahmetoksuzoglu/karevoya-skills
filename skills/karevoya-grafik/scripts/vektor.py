# -*- coding: utf-8 -*-
"""PNG/JPG -> SVG (vtracer), istenirse marka renklerine oturtarak; sonra temel temizlik.

Kullanım:
  python vektor.py logo.png --cikti logo.svg
  python vektor.py logo.png --cikti logo.svg --renkler "#111111,#A1341B,#FFFFFF"
  python vektor.py logo.png --cikti logo.svg --tokens brand/tokens.json --zemin-sil --onizleme
  python vektor.py imza.png --cikti imza.svg --siyah-beyaz

Seçenekler:
  --renkler      virgülle hex listesi: çıktıdaki her renk en yakın marka rengine oturur
  --tokens       tokens.json'daki 'renk' grubunu palet olarak kullan
  --siyah-beyaz  tek renk iz (imza, damga, çizgi logo)
  --detay        az | orta (varsayılan) | cok   (lekeleri ve renk ayrımını ayarlar)
  --zemin-sil    düz beyaz/saydam zemin yolunu at (tam tuvali kaplayan ilk yol)
  --onizleme     SVG'yi PNG'ye geri çizip asılla karşılaştırır (benzerlik yüzdesi)

Not: Otomatik çevirme taslaktır. Logo teslimi için çıktıyı göz ve elle (Inkscape /
Illustrator) düzelt; metal, gölge, degrade gibi efektler düz renge iner.
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _ortak import hata, hex_rgb, json_oku, token_degeri  # noqa: E402

DETAY = {
    "az": dict(filter_speckle=10, color_precision=5, layer_difference=32, corner_threshold=60,
               length_threshold=5.0, splice_threshold=45),
    "orta": dict(filter_speckle=4, color_precision=6, layer_difference=16, corner_threshold=60,
                 length_threshold=4.0, splice_threshold=45),
    "cok": dict(filter_speckle=2, color_precision=7, layer_difference=8, corner_threshold=45,
                length_threshold=3.5, splice_threshold=45),
}


def palet_topla(a):
    renkler = []
    if a.renkler:
        renkler += [r.strip() for r in a.renkler.split(",") if r.strip()]
    if a.tokens:
        t = json_oku(a.tokens)
        for v in (t.get("renk") or {}).values():
            v = token_degeri(v)
            if isinstance(v, str) and v.startswith("#"):
                renkler.append(v)
    temiz = []
    for r in renkler:
        hex_rgb(r)  # doğrula
        r = "#" + r.lstrip("#").upper()
        if r not in temiz:
            temiz.append(r)
    return temiz


def temizle(svg, zemin_sil, W, H):
    """Sayıları yuvarla, gereksiz boşluğu at, viewBox ekle, istenirse zemin yolunu sil."""
    yollar_once = svg.count("<path")
    svg = re.sub(r"(\d+\.\d{2})\d+", r"\1", svg)
    svg = re.sub(r">\s+<", "><", svg)
    if "viewBox" not in svg:
        svg = svg.replace("<svg ", f'<svg viewBox="0 0 {W} {H}" ', 1)
    if zemin_sil:
        def ilk_yol(m):
            d = m.group(0)
            renk = re.search(r'fill="(#[0-9A-Fa-f]{6})"', d)
            kutu = re.search(r'd="M0,0', d)
            if renk and kutu and sum(hex_rgb(renk.group(1))) > 720:
                return ""
            return d
        svg = re.sub(r"<path[^>]*/>", ilk_yol, svg, count=1)
    return svg, yollar_once, svg.count("<path")


def onizle(svg_yolu, png_yolu, girdi, W, H):
    """SVG'yi Chromium ile çiz, asılla benzerliği ölç."""
    import numpy as np
    from PIL import Image
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        p = b.new_page(viewport={"width": W, "height": H})
        p.goto(Path(svg_yolu).resolve().as_uri())
        p.screenshot(path=str(png_yolu), omit_background=False)
        b.close()
    asil = Image.open(girdi).convert("RGBA")
    beyaz = Image.new("RGBA", asil.size, (255, 255, 255, 255))
    beyaz.alpha_composite(asil)
    x = np.asarray(beyaz.convert("RGB"), dtype=float)
    y = np.asarray(Image.open(png_yolu).convert("RGB").resize(asil.size), dtype=float)
    return 100 - np.abs(x - y).mean() / 2.55


def main():
    ap = argparse.ArgumentParser(description="Görseli SVG'ye çevirir (vtracer)")
    ap.add_argument("girdi")
    ap.add_argument("--cikti", required=True)
    ap.add_argument("--renkler")
    ap.add_argument("--tokens")
    ap.add_argument("--siyah-beyaz", action="store_true")
    ap.add_argument("--detay", choices=list(DETAY), default="orta")
    ap.add_argument("--zemin-sil", action="store_true")
    ap.add_argument("--onizleme", action="store_true")
    a = ap.parse_args()

    import vtracer
    from PIL import Image
    try:
        img = Image.open(a.girdi).convert("RGBA")
    except FileNotFoundError:
        hata(f"Dosya bulunamadı: {a.girdi}")
    W, H = img.size
    if max(W, H) < 500:
        print(f"UYARI: görsel küçük ({W}x{H}); çizgiler tırtıklı çıkabilir. Mümkünse büyük asıl dosyayı kullan.")

    palet = palet_topla(a)
    ayar = dict(DETAY[a.detay], hierarchical="stacked", mode="spline", path_precision=2)
    if a.siyah_beyaz:
        ayar["clustering"] = "binary"
        # saydam pikseller siyah sayılmasın: önce beyaz zemine oturt
        beyaz = Image.new("RGBA", img.size, (255, 255, 255, 255))
        beyaz.alpha_composite(img)
        img = beyaz
    if palet:
        ayar["palette"] = palet
    cfg = vtracer.Config(**ayar)
    svg = cfg.convert_pixels(img.tobytes(), W, H)
    ham_boyut = len(svg.encode("utf-8"))
    svg, once, sonra = temizle(svg, a.zemin_sil, W, H)

    cikti = Path(a.cikti)
    cikti.parent.mkdir(parents=True, exist_ok=True)
    cikti.write_text(svg, encoding="utf-8")
    renkler = sorted(set(re.findall(r'fill="(#[0-9A-Fa-f]{6})"', svg)))
    print(f"Yazıldı: {cikti}")
    print(f"  {sonra} yol ({once} yoldan), {len(renkler)} renk: {', '.join(renkler[:12])}"
          f"{' ...' if len(renkler) > 12 else ''}")
    if a.zemin_sil:
        print("  Zemin: " + ("düz zemin yolu silindi." if sonra < once else
                            "silinecek düz zemin bulunmadı (görselin zemini zaten saydam olabilir)."))
    print(f"  Boyut: {ham_boyut // 1024} KB -> {len(svg.encode('utf-8')) // 1024} KB")
    if palet:
        disarida = [r for r in renkler if r.upper() not in palet]
        print("  Palet: " + ("bütün renkler marka paletinde." if not disarida
                             else f"palet dışı renk kaldı: {', '.join(disarida)}"))
    if sonra > 400:
        print("  UYARI: çok fazla yol var; --detay az ya da --renkler ile sadeleştir.")
    if a.onizleme:
        png = cikti.with_name(cikti.stem + "-onizleme.png")
        benzerlik = onizle(cikti, png, a.girdi, W, H)
        print(f"  Önizleme: {png}  (asılla benzerlik %{benzerlik:.1f})")
        if benzerlik < 90:
            print("  UYARI: asıldan belirgin farklı; detayı artır ya da paleti gözden geçir.")


if __name__ == "__main__":
    main()
