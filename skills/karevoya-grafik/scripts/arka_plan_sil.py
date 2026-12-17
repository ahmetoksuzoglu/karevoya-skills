# -*- coding: utf-8 -*-
"""Arka plan silme (yerel, bedava, ticari işe uygun modellerle).

Kullanım:
  python arka_plan_sil.py urun.jpg --cikti urun-kesik.png
  python arka_plan_sil.py fotograflar/ --cikti kesikler/            (klasördeki hepsi)
  python arka_plan_sil.py urun.jpg --cikti urun-beyaz.png --zemin "#FFFFFF" --kirp --pay 40

Seçenekler:
  --model    birefnet-general-lite (varsayılan, MIT, CPU'da makul)
             birefnet-general (MIT, daha iyi kenar, daha yavaş ve ~1 GB)
             u2net (Apache-2.0, hızlı, kaba kenar)
             isnet-general-use (Apache-2.0)
             BRIA RMBG (bria-rmbg) YASAK: ticari olmayan lisans (CC BY-NC).
  --zemin    saydam yerine düz renk zemin (ör. "#FFFFFF")
  --kirp     nesnenin çevresindeki boşluğu kes
  --pay      --kirp ile bırakılacak kenar payı (px, varsayılan 20)
  --kenar-yumusat  alpha matting (saç, tüy gibi ince kenarlarda; yavaş)

İlk kullanımda model bir kez indirilir (rembg'nin kendi deposundan, ~/.rembg ya da
U2NET_HOME altına). Sonra internetsiz çalışır.
Sonucu mutlaka gözle kontrol et: ürünün kendisinden parça gitmiş mi, kenarda hale var mı.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _ortak import hata, hex_rgb  # noqa: E402

IZINLI = {
    "birefnet-general-lite": "MIT",
    "birefnet-general": "MIT",
    "u2net": "Apache-2.0",
    "u2netp": "Apache-2.0",
    "isnet-general-use": "Apache-2.0",
}
YASAK = {"bria-rmbg": "CC BY-NC 4.0 (ticari olmayan)"}
UZANTI = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff")


def isle(girdi, cikti, oturum, a):
    from PIL import Image
    from rembg import remove
    img = Image.open(girdi)
    img.load()
    sonuc = remove(img, session=oturum, alpha_matting=a.kenar_yumusat,
                   post_process_mask=True).convert("RGBA")
    if a.kirp:
        kutu = sonuc.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
        if kutu:
            p = a.pay
            kutu = (max(0, kutu[0] - p), max(0, kutu[1] - p),
                    min(sonuc.width, kutu[2] + p), min(sonuc.height, kutu[3] + p))
            sonuc = sonuc.crop(kutu)
    if a.zemin:
        zemin = Image.new("RGBA", sonuc.size, hex_rgb(a.zemin) + (255,))
        zemin.alpha_composite(sonuc)
        sonuc = zemin.convert("RGB")
        if str(cikti).lower().endswith((".jpg", ".jpeg")):
            sonuc.save(cikti, quality=95)
        else:
            sonuc.save(cikti)
    else:
        if not str(cikti).lower().endswith(".png"):
            cikti = Path(cikti).with_suffix(".png")
            print("  Not: saydamlık için çıktı PNG yapıldı.")
        sonuc.save(cikti)
    alfa = sonuc.getchannel("A") if sonuc.mode == "RGBA" else None
    if alfa is not None:
        import numpy as np
        oran = float((np.asarray(alfa) > 8).mean())
    else:
        oran = None
    ek = f", nesne alanı %{oran * 100:.0f}" if oran is not None else ""
    print(f"Yazıldı: {cikti}  ({sonuc.width}x{sonuc.height}{ek})")
    if oran is not None and (oran < 0.02 or oran > 0.98):
        print("  UYARI: neredeyse her şey silindi ya da hiçbir şey silinmedi; başka model dene "
              "(--model birefnet-general) ya da görseli kontrol et.")


def main():
    ap = argparse.ArgumentParser(description="Arka plan silme (rembg, ticari işe uygun modeller)")
    ap.add_argument("girdi", help="görsel ya da klasör")
    ap.add_argument("--cikti", required=True, help="çıktı dosyası ya da klasörü")
    ap.add_argument("--model", default="birefnet-general-lite")
    ap.add_argument("--zemin")
    ap.add_argument("--kirp", action="store_true")
    ap.add_argument("--pay", type=int, default=20)
    ap.add_argument("--kenar-yumusat", action="store_true")
    a = ap.parse_args()

    m = a.model.lower()
    if m in YASAK or "bria" in m:
        hata(f"'{a.model}' kullanılamaz: lisansı {YASAK.get(m, 'ticari olmayan')}. "
             f"Müşteri işinde yalnız şunlar: {', '.join(IZINLI)}")
    if m not in IZINLI:
        hata(f"'{a.model}' izinli listede değil (lisansı kontrol edilmedi). İzinliler: {', '.join(IZINLI)}")

    girdi = Path(a.girdi)
    if girdi.is_dir():
        dosyalar = sorted(p for p in girdi.iterdir() if p.suffix.lower() in UZANTI)
        if not dosyalar:
            hata(f"Klasörde görsel yok: {girdi}")
        hedef = Path(a.cikti)
        hedef.mkdir(parents=True, exist_ok=True)
        isler = [(p, hedef / (p.stem + ("-kesik.png" if not a.zemin else "-zeminli.png"))) for p in dosyalar]
    else:
        if not girdi.exists():
            hata(f"Dosya bulunamadı: {girdi}")
        Path(a.cikti).parent.mkdir(parents=True, exist_ok=True)
        isler = [(girdi, Path(a.cikti))]

    print(f"Model: {m} (lisans {IZINLI[m]}). İlk kullanımda model indirilir, biraz sürer.")
    from rembg import new_session
    oturum = new_session(m, providers=["CPUExecutionProvider"])
    for g, c in isler:
        if c.resolve() == g.resolve():
            hata(f"Çıktı girdinin üstüne yazılamaz: {g}")
        isle(g, c, oturum, a)


if __name__ == "__main__":
    main()
