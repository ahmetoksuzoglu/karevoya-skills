# -*- coding: utf-8 -*-
"""
Karevoya - yapım defteri (17 Aralık 2026; karevoya-yapim becerisi).

Her para/kredi harcayan iş DEFTER.csv'de bir satırdır (Excel'de açılır, ; ayraçlı, UTF-8 BOM).

  python defter.py ekle <yapım kökü> --sahne S02 --plan P04 --tur video --arac "Seedance 2.5 720p" \
      --tutar 70 --birim kr --sonuc tekrar --neden istem --is <iş kimliği> --not "kısa not"
  python defter.py ozet <yapım kökü>        -> DEFTER_OZET.md yazar ve ekrana basar
"""
import sys as _s
for _a in (_s.stdout, _s.stderr):
    try:
        _a.reconfigure(encoding="utf-8")
    except Exception:
        pass

import argparse, csv, datetime, os, sys
from collections import defaultdict

ALANLAR = ["tarih", "sahne", "plan", "tur", "arac", "tutar", "birim", "sonuc", "neden", "is", "not"]
SONUCLAR = ["tuttu", "tekrar", "kurguda", "atildi"]
NEDENLER = ["senaryo", "istem", "devamlilik", "model", "filtre", "teknik", "oyuncu", "hava-mekan", "yapimci-degisikligi"]
TURLER = ["video", "gorsel", "ses", "muzik", "efekt", "cekim-gunu", "ekip", "oyuncu", "mekan", "ekipman", "diger"]


def yaz(s):
    sys.stdout.buffer.write((s + "\n").encode("utf-8"))


def defter_yolu(kok):
    return os.path.join(kok, "DEFTER.csv")


def oku(kok):
    yol = defter_yolu(kok)
    if not os.path.exists(yol):
        return []
    with open(yol, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def ekle(a):
    if a.sonuc in ("tekrar", "atildi") and not a.neden:
        sys.exit("tekrar ve atildi için --neden zorunlu: " + ", ".join(NEDENLER))
    yol = defter_yolu(a.kok)
    yeni = not os.path.exists(yol)
    with open(yol, "a", encoding="utf-8-sig" if yeni else "utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ALANLAR, delimiter=";")
        if yeni:
            w.writeheader()
        w.writerow({"tarih": a.tarih or datetime.date.today().isoformat(), "sahne": a.sahne, "plan": a.plan,
                    "tur": a.tur, "arac": a.arac, "tutar": f"{a.tutar:g}", "birim": a.birim, "sonuc": a.sonuc,
                    "neden": a.neden or "", "is": a.is_ or "", "not": a.not_ or ""})
    yaz(f"deftere yazıldı: {a.sahne} {a.plan} {a.tutar:g} {a.birim} {a.sonuc}")


def ozet(a):
    satirlar = oku(a.kok)
    if not satirlar:
        sys.exit("defter boş ya da yok: " + defter_yolu(a.kok))
    toplam = defaultdict(float)
    boşa = defaultdict(float)
    neden = defaultdict(lambda: defaultdict(float))
    sahne = defaultdict(lambda: defaultdict(float))
    adet = defaultdict(int)
    for r in satirlar:
        t, b = float(r["tutar"].replace(",", ".") or 0), r["birim"]
        toplam[b] += t
        sahne[r["sahne"]][b] += t
        adet[r["sonuc"]] += 1
        if r["sonuc"] in ("tekrar", "atildi"):
            boşa[b] += t
            neden[b][r["neden"] or "?"] += t
    uretim = sum(adet.values())
    oran = (adet["tekrar"] + adet["atildi"]) / uretim if uretim else 0
    o = ["# Yapım defteri özeti", "", f"Güncellendi: {datetime.date.today().isoformat()} · {uretim} satır", "",
         "## Toplam"]
    for b in toplam:
        o.append(f"- **{toplam[b]:,.0f} {b}** harcandı; bunun **{boşa[b]:,.0f} {b}** (%{100 * boşa[b] / toplam[b]:.0f}) tekrar ya da atılan işe gitti")
    o += [f"- Sonuçlar: tuttu {adet['tuttu']}, kurguda kapanacak {adet['kurguda']}, tekrar {adet['tekrar']}, atıldı {adet['atildi']}",
          f"- Gerçek tekrar payı (bütçede kullanılır): **%{100 * oran:.0f}**" + ("" if uretim >= 10 else " (10 satırdan az; bütçede %25 kullan)"),
          "", "## Para neye gitti (tekrar + atılan, nedene göre)"]
    for b in neden:
        for n, t in sorted(neden[b].items(), key=lambda x: -x[1]):
            o.append(f"- {n}: {t:,.0f} {b}")
    o += ["", "## Sahne sahne", "", "| Sahne | Harcama |", "|---|---|"]
    for s, d in sahne.items():
        o.append(f"| {s} | " + ", ".join(f"{t:,.0f} {b}" for b, t in d.items()) + " |")
    metin = "\n".join(o) + "\n"
    with open(os.path.join(a.kok, "DEFTER_OZET.md"), "w", encoding="utf-8") as f:
        f.write(metin)
    yaz(metin)


def main():
    ap = argparse.ArgumentParser()
    alt = ap.add_subparsers(dest="komut", required=True)
    e = alt.add_parser("ekle")
    e.add_argument("kok")
    e.add_argument("--sahne", required=True)
    e.add_argument("--plan", default="")
    e.add_argument("--tur", required=True, choices=TURLER)
    e.add_argument("--arac", default="")
    e.add_argument("--tutar", required=True, type=float)
    e.add_argument("--birim", required=True, choices=["kr", "TL"])
    e.add_argument("--sonuc", required=True, choices=SONUCLAR)
    e.add_argument("--neden", choices=NEDENLER)
    e.add_argument("--is", dest="is_")
    e.add_argument("--not", dest="not_")
    e.add_argument("--tarih")
    z = alt.add_parser("ozet")
    z.add_argument("kok")
    a = ap.parse_args()
    ekle(a) if a.komut == "ekle" else ozet(a)


if __name__ == "__main__":
    main()
