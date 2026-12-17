# -*- coding: utf-8 -*-
"""HTML şablonundan PDF: dijital (ekran/e-posta/WhatsApp) ya da baskı provası.

DİJİTAL (vektör, yazı seçilebilir, RGB):
  python pdf_olustur.py --sablon menu.html --veri menu.json --tokens brand/tokens.json \
      --sayfa A5 --cikti teslim/menu-dijital.pdf

BASKI (300 dpi raster, 3 mm taşma payı, isteğe bağlı kesim işareti, CMYK):
  python pdf_olustur.py --sablon afis.html --veri afis.json --tokens brand/tokens.json \
      --sayfa A3 --baski --tasma 3 --kesim-isareti --cikti teslim/afis-baski.pdf [--icc matbaa.icc]

  Baskı modunda şablona şu CSS değişkenleri verilir: --tasma (ör. 3mm) ve --guvenli
  (taşma + 5 mm). Zemin rengi/fotoğrafı tuvalin kenarına kadar uzanmalı; yazı ve logo
  --guvenli içinde kalmalı. Tuval = kesim ölçüsü + 2 x taşma.

  SINIR: Bu PDF/X değildir ve yazılar resim olarak gömülür (vektör değil). CMYK dönüşümü
  --icc verilmezse Windows'un RSWOP profiliyle (ABD standardı) ya da basit formülle yapılır.
  Türkiye'deki matbaalar çoğunlukla ISO Coated v2 / FOGRA39 ya da FOGRA51 ister: profili
  matbaadan iste ve --icc ile ver, ya da RGB gönderip dönüşümü matbaaya bırak (--rgb).
  Gerçek PDF/X-4 için WeasyPrint gerekir (Windows'ta GTK/Pango ister, kurulu değil).

  --sayfa: A3, A4, A5, A6, DL, kartvizit, kare-menu, 50x70, 70x100 ya da 210x297 (mm)
           dijitalde piksel de olur: 1080x1350px
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _ortak import (MM_PX, gecici_klasor, hata, head_ekle, klasor_sil,  # noqa: E402
                    sayfa_coz, tarayici_ac)
from html_gorsel import TOPLA_JS, html_hazirla, sayfaya_yukle  # noqa: E402

DPI = 300
RSWOP = Path(r"C:\Windows\System32\spool\drivers\color\RSWOP.icm")


def kesim_isaretleri(img, tasma_px, pay_px, renk):
    """Kesim çizgilerinin hizasında, taşma payının dışında işaret çizer."""
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    W, H = img.size
    sol, ust = pay_px + tasma_px, pay_px + tasma_px
    sag, alt = W - pay_px - tasma_px, H - pay_px - tasma_px
    uzun = int(pay_px * 0.7)
    bosluk = tasma_px + int(DPI / 25.4 * 1)  # taşmadan 1 mm sonra başla
    kalin = max(1, int(DPI / 25.4 * 0.1))      # ~0.1 mm
    for x in (sol, sag):
        d.line([(x, ust - bosluk - uzun), (x, ust - bosluk)], fill=renk, width=kalin)
        d.line([(x, alt + bosluk), (x, alt + bosluk + uzun)], fill=renk, width=kalin)
    for y in (ust, alt):
        d.line([(sol - bosluk - uzun, y), (sol - bosluk, y)], fill=renk, width=kalin)
        d.line([(sag + bosluk, y), (sag + bosluk + uzun, y)], fill=renk, width=kalin)


def cmyk_cevir(img, icc):
    from PIL import ImageCms
    if icc:
        profil = Path(icc)
        if not profil.exists():
            hata(f"ICC profili bulunamadı: {icc}")
    elif RSWOP.exists():
        profil = RSWOP
    else:
        print("UYARI: CMYK profili yok; basit formülle çevriliyor. Renkler matbaada kayabilir.")
        return img.convert("CMYK"), "basit formül"
    srgb = ImageCms.createProfile("sRGB")
    donusum = ImageCms.buildTransform(srgb, str(profil), "RGB", "CMYK",
                                      renderingIntent=ImageCms.Intent.PERCEPTUAL)
    return ImageCms.applyTransform(img, donusum), profil.name


def main():
    ap = argparse.ArgumentParser(description="HTML şablonundan PDF (dijital ya da baskı provası)")
    ap.add_argument("--sablon", required=True)
    ap.add_argument("--veri")
    ap.add_argument("--tokens")
    ap.add_argument("--sayfa", required=True)
    ap.add_argument("--cikti", required=True)
    ap.add_argument("--baski", action="store_true", help="300 dpi baskı PDF'i (taşma payıyla)")
    ap.add_argument("--tasma", type=float, default=3.0, help="taşma payı mm (varsayılan 3)")
    ap.add_argument("--kesim-isareti", action="store_true")
    ap.add_argument("--icc", help="matbaanın CMYK profili (.icc/.icm)")
    ap.add_argument("--rgb", action="store_true", help="baskıda CMYK'ya çevirme, RGB bırak")
    a = ap.parse_args()

    from playwright.sync_api import sync_playwright
    cikti = Path(a.cikti)
    cikti.parent.mkdir(parents=True, exist_ok=True)

    piksel = a.sayfa.lower().endswith("px")
    if piksel:
        if a.baski:
            hata("Baskı için sayfayı mm ya da A4/A5 gibi ver; piksel ölçü baskıda anlamsız.")
        w_px, h_px = (int(v) for v in a.sayfa.lower()[:-2].split("x"))
        en_mm, boy_mm = w_px / MM_PX, h_px / MM_PX
    else:
        en_mm, boy_mm = sayfa_coz(a.sayfa)

    tasma = a.tasma if a.baski else 0.0
    tuval_en, tuval_boy = en_mm + 2 * tasma, boy_mm + 2 * tasma
    ekstra = (f":root{{--tasma:{tasma}mm;--guvenli:{tasma + 5}mm;"
              f"--w:{tuval_en}mm;--h:{tuval_boy}mm}}"
              f"@page{{size:{tuval_en}mm {tuval_boy}mm;margin:0}}"
              "html,body{-webkit-print-color-adjust:exact;print-color-adjust:exact}")
    belge, eksikler, uyarilar = html_hazirla(a.sablon, a.veri, a.tokens, ekstra)
    for u in uyarilar:
        print("UYARI:", u)
    if eksikler:
        print("SORUN: Doldurulmamış alanlar görünür yer tutucuyla basıldı: " + ", ".join(sorted(set(eksikler))))

    vp_w, vp_h = round(tuval_en * MM_PX), round(tuval_boy * MM_PX)
    sorunlar = 0
    gecici = gecici_klasor()
    try:
        with sync_playwright() as pw:
            tarayici = tarayici_ac(pw)
            olcek = DPI / 96 if a.baski else 1
            page = tarayici.new_page(viewport={"width": vp_w, "height": vp_h}, device_scale_factor=olcek)
            belge2 = head_ekle(belge, f"<script>document.documentElement.dataset.olcu='{a.sayfa}'</script>")
            sayfaya_yukle(page, belge2, gecici, cikti.stem)
            veri = page.evaluate(TOPLA_JS)

            # Görsel çözünürlüğü (baskıda >= 300 dpi, 250 altı sorun)
            for im in veri["imgs"]:
                if im["yuklendi"] and im["ekranda"][0] > 0:
                    inc = im["ekranda"][0] / 96
                    dpi = im["dogal"][0] / inc
                    if a.baski and dpi < 250:
                        print(f"SORUN: görsel çözünürlüğü düşük (~{dpi:.0f} dpi, en az 300): …{im['src']}")
                        sorunlar += 1
                    elif a.baski and dpi < 300:
                        print(f"UYARI: görsel ~{dpi:.0f} dpi (300 önerilir): …{im['src']}")
                elif not im["yuklendi"]:
                    print(f"SORUN: görsel yüklenemedi: …{im['src']}")
                    sorunlar += 1

            # Yazı kesim çizgisine çok yakın mı? (baskıda taşma + 3 mm içinde kalmasın)
            if a.baski:
                sinir = (tasma + 3) * MM_PX
                for k in veri["kutular"]:
                    x0, y0, x1, y1 = k["kutu"]
                    if x0 < sinir or y0 < sinir or x1 > vp_w - sinir or y1 > vp_h - sinir:
                        print(f"SORUN: '{k['metin']}' kesim çizgisine 3 mm'den yakın; kesimde gidebilir.")
                        sorunlar += 1

            if not a.baski:
                page.pdf(path=str(cikti), width=f"{tuval_en}mm", height=f"{tuval_boy}mm",
                         print_background=True, margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
                print(f"Yazıldı: {cikti}  (dijital PDF, {en_mm:.0f}x{boy_mm:.0f} mm, vektör yazı, RGB)")
            else:
                import io
                from PIL import Image
                png = page.screenshot(type="png", full_page=False)
                img = Image.open(io.BytesIO(png)).convert("RGB")
                hedef = (round(tuval_en / 25.4 * DPI), round(tuval_boy / 25.4 * DPI))
                if img.size != hedef:
                    img = img.resize(hedef, Image.LANCZOS)
                profil_adi = "RGB"
                if not a.rgb:
                    img, profil_adi = cmyk_cevir(img, a.icc)
                if a.kesim_isareti:
                    pay = round(10 / 25.4 * DPI)  # 10 mm beyaz kenar
                    tasma_px = round(tasma / 25.4 * DPI)
                    zemin = Image.new(img.mode, (img.width + 2 * pay, img.height + 2 * pay),
                                      (0, 0, 0, 0) if img.mode == "CMYK" else (255, 255, 255))
                    zemin.paste(img, (pay, pay))
                    renk = (255, 255, 255, 255) if img.mode == "CMYK" else (0, 0, 0)  # kayıt rengi
                    kesim_isaretleri(zemin, tasma_px, pay, renk)
                    img = zemin
                img.save(str(cikti), "PDF", resolution=DPI)
                print(f"Yazıldı: {cikti}  (baskı provası, kesim {en_mm:.0f}x{boy_mm:.0f} mm + {tasma} mm taşma, "
                      f"{DPI} dpi, {img.mode} / {profil_adi}{', kesim işaretli' if a.kesim_isareti else ''})")
                print("  Hatırlatma: PDF/X değil, yazılar raster. Matbaaya profil ve teslim şartını sor; "
                      "renk kritikse ıslak prova iste.")
            tarayici.close()
    finally:
        klasor_sil(gecici)

    if sorunlar:
        print(f"SONUÇ: {sorunlar} sorun var.")
        sys.exit(1)


if __name__ == "__main__":
    main()
