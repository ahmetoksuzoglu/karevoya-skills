# -*- coding: utf-8 -*-
"""
surum_matrisi.py — Reklam sürüm (varyant) tablosu çıkarır.

Girdi: küçük bir CSV ya da JSON (kanca, gövde, CTA, platform, oran, dil, süre seçenekleri).
Çıktı: <ad>.md (okunur tablo + test planı) ve <ad>.csv (Remotion / ffmpeg montajı için satır satır).

Kural: her test turunda TEK değişken değişir, gerisi sabit kalır (kontrol = her alanın ilk değeri).
Sıra: kanca > CTA > format (oran) > süre > sunucu > ses.
Kazanan belli olunca: --tur 2 --kazanan kanca=K3   (sonraki değişken teste girer)
Teslim için (test değil): --teslim  -> kazanan kreatifin platform x oran x dil sürümleri.

CSV biçimi (başlık satırı: alan,deger[,kod]):
  alan,deger,kod
  proje,Kahve Ocak,KHV
  kanca,Sabah kahven seni yoruyor mu?,K1
  kanca,"3 saniyede hazır, gerçekten.",K2
  govde,Sorun-Kışkırt-Çöz (15 sn),G1
  cta,Bugün dene,C1
  platform,Instagram Reels
  oran,9:16
  oran,1:1
  dil,tr
  sure,15
JSON biçimi: {"proje": "Kahve Ocak", "kod": "KHV", "kanca": ["...", {"kod": "K2", "metin": "..."}], ...}

Örnek:
  python surum_matrisi.py brif_varyant.csv --cikti cikti/ --ad kahve_test
"""
import argparse
import csv
import itertools
import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ALANLAR = ["kanca", "govde", "cta", "platform", "oran", "dil", "sure", "sunucu", "ses"]
TEST_SIRASI = ["kanca", "cta", "oran", "sure", "sunucu", "ses"]
TESLIM_ALANLARI = ["platform", "oran", "dil"]
ONEK = {"kanca": "K", "govde": "G", "cta": "C", "sunucu": "S", "ses": "M"}
BASLIK = {"kanca": "Kanca", "govde": "Gövde", "cta": "CTA", "platform": "Platform", "oran": "Oran",
          "dil": "Dil", "sure": "Süre (sn)", "sunucu": "Sunucu", "ses": "Ses/Müzik"}
BOYUT = {"9:16": (1080, 1920), "4:5": (1080, 1350), "1:1": (1080, 1080), "16:9": (1920, 1080)}


def oku(yol):
    veri = {"proje": "Reklam", "kod": "RK"}
    secenekler = {a: [] for a in ALANLAR}
    if yol.lower().endswith(".json"):
        with open(yol, encoding="utf-8-sig") as f:
            j = json.load(f)
        veri["proje"] = j.get("proje", veri["proje"])
        veri["kod"] = j.get("kod", veri["kod"])
        for a in ALANLAR:
            v = j.get(a, [])
            for x in (v if isinstance(v, list) else [v]):
                if isinstance(x, dict):
                    secenekler[a].append({"metin": str(x.get("metin", x.get("deger", ""))), "kod": x.get("kod")})
                else:
                    secenekler[a].append({"metin": str(x), "kod": None})
    else:
        with open(yol, encoding="utf-8-sig", newline="") as f:
            for satir in csv.DictReader(f):
                alan = (satir.get("alan") or "").strip().lower().replace("ö", "o").replace("ü", "u")
                alan = {"hook": "kanca", "body": "govde", "gövde": "govde", "süre": "sure", "format": "oran",
                        "aspect": "oran", "language": "dil", "sure_sn": "sure"}.get(alan, alan)
                deger = (satir.get("deger") or satir.get("değer") or "").strip()
                kod = (satir.get("kod") or "").strip() or None
                if alan == "proje":
                    veri["proje"] = deger or veri["proje"]
                    veri["kod"] = kod or veri["kod"]
                elif alan in secenekler and deger:
                    secenekler[alan].append({"metin": deger, "kod": kod})
                elif alan:
                    print(f"Uyarı: bilinmeyen alan atlandı: {alan}")
    for a, liste in secenekler.items():
        for i, s in enumerate(liste, 1):
            if not s["kod"]:
                s["kod"] = f"{ONEK[a]}{i}" if a in ONEK else s["metin"]
    if not secenekler["kanca"]:
        sys.exit("En az bir kanca gerekli.")
    varsayilan = {"govde": "Gövde", "cta": "CTA", "platform": "Instagram Reels", "oran": "9:16", "dil": "tr",
                  "sure": "15"}
    for a, v in varsayilan.items():
        if not secenekler[a]:
            secenekler[a] = [{"metin": v, "kod": f"{ONEK[a]}1" if a in ONEK else v}]
    return veri, secenekler


def dosya_parcasi(s):
    s = s.replace(":", "x").replace("İ", "I").replace("ı", "i")
    tablo = str.maketrans("çğöşüÇĞÖŞÜ", "cgosuCGOSU")
    return re.sub(r"[^A-Za-z0-9x]+", "", s.translate(tablo))[:12] or "x"


def platform_kisa(ad):
    k = ad.lower()
    for anahtar, kisa in (("reels", "reels"), ("story", "story"), ("tiktok", "tiktok"), ("shorts", "shorts"),
                          ("youtube", "yt"), ("facebook", "fb"), ("instagram", "ig"), ("linkedin", "li"),
                          ("web", "web")):
        if anahtar in k:
            return kisa
    return dosya_parcasi(ad).lower()[:8]


def satir_yap(veri, secim, tur, sira, degisken):
    oran = secim["oran"]["metin"]
    g, y = BOYUT.get(oran, ("", ""))
    parcalar = [secim["kanca"]["kod"], secim["govde"]["kod"], secim["cta"]["kod"],
                platform_kisa(secim["platform"]["metin"]), dosya_parcasi(oran),
                dosya_parcasi(secim["dil"]["metin"]).lower(), dosya_parcasi(secim["sure"]["metin"]) + "sn"]
    kod = f"{veri['kod']}-{'T' + str(tur) if isinstance(tur, int) else tur}-V{sira:02d}"
    satir = {"kod": kod, "dosya": "_".join([kod.replace("-", "_")] + parcalar) + ".mp4", "tur": tur,
             "degisen": BASLIK.get(degisken, degisken)}
    for a in ALANLAR:
        if a in secim:
            satir[a + "_kod"] = secim[a]["kod"]
            satir[a] = secim[a]["metin"]
    satir["genislik"], satir["yukseklik"] = g, y
    return satir


def main():
    p = argparse.ArgumentParser(description="Reklam sürüm tablosu (tek değişkenli test).")
    p.add_argument("girdi", help="CSV ya da JSON")
    p.add_argument("--cikti", default=".", help="Çıktı klasörü")
    p.add_argument("--ad", default=None, help="Çıktı adı (uzantısız)")
    p.add_argument("--tur", type=int, default=1, help="Test turu (1 = kanca testi)")
    p.add_argument("--degisken", choices=TEST_SIRASI, default=None, help="Bu turda değişecek alan (varsayılan: sıradaki)")
    p.add_argument("--kazanan", action="append", default=[], help="Önceki turun kazananı, ör. kanca=K3 (tekrarlanabilir)")
    p.add_argument("--teslim", action="store_true", help="Test değil teslim: kazanan kreatif x platform x oran x dil")
    p.add_argument("--hepsi", action="store_true", help="Tam çapraz tablo (önerilmez; yalnız bilgi için)")
    a = p.parse_args()

    veri, sec = oku(a.girdi)
    sabit = {k: v[0] for k, v in sec.items() if v}
    for kz in a.kazanan:
        alan, _, kod = kz.partition("=")
        alan = alan.strip().lower()
        bul = [s for s in sec.get(alan, []) if s["kod"].lower() == kod.strip().lower()]
        if not bul:
            sys.exit(f"Kazanan bulunamadı: {kz}")
        sabit[alan] = bul[0]
    kazanan_alanlar = {kz.partition("=")[0].strip().lower() for kz in a.kazanan}

    satirlar, aciklama = [], []
    if a.teslim or a.hepsi:
        alanlar = TESLIM_ALANLARI if a.teslim else [k for k in ALANLAR if len(sec[k]) > 1]
        kombin = list(itertools.product(*[sec[k] for k in alanlar])) if alanlar else [()]
        if a.hepsi and len(kombin) > 40:
            print(f"Uyarı: {len(kombin)} sürüm. Bu test değil; tek değişkenli turları kullanın.")
        for i, k in enumerate(kombin, 1):
            secim = dict(sabit)
            secim.update(dict(zip(alanlar, k)))
            satirlar.append(satir_yap(veri, secim, "TESLIM" if a.teslim else "HEPSI", i, "+".join(alanlar)))
        aciklama.append("Teslim tablosu: aynı kreatifin platform/oran/dil sürümleri. Test değildir."
                        if a.teslim else "Tam çapraz tablo: bilgi amaçlı, test için kullanmayın.")
        degisken = None
    else:
        adaylar = [d for d in TEST_SIRASI if len(sec[d]) > 1 and d not in kazanan_alanlar]
        degisken = a.degisken or (adaylar[0] if adaylar else None)
        if not degisken:
            sys.exit("Test edilecek değişken kalmadı (her alanda tek seçenek ya da hepsinin kazananı belli).")
        if len(sec[degisken]) < 2:
            sys.exit(f"'{degisken}' için en az 2 seçenek gerekli.")
        for i, s in enumerate(sec[degisken], 1):
            secim = dict(sabit)
            secim[degisken] = s
            satirlar.append(satir_yap(veri, secim, a.tur, i, degisken))
        if degisken == "kanca" and not 3 <= len(sec["kanca"]) <= 5:
            aciklama.append(f"Not: {len(sec['kanca'])} kanca var; önerilen 5 (en az 3).")
        sonraki = [d for d in adaylar if d != degisken]
        aciklama.append(f"Bu turda yalnız **{BASLIK[degisken]}** değişiyor; diğer her şey sabit.")
        if sonraki:
            aciklama.append("Sonraki turlar: " + " > ".join(BASLIK[d] for d in sonraki)
                            + f". Kazanan belli olunca: `--tur {a.tur + 1} --kazanan {degisken}=<kod>`")

    ek = "teslim" if a.teslim else ("hepsi" if a.hepsi else f"tur{a.tur}")
    ad = a.ad or f"{dosya_parcasi(veri['kod'])}_{ek}"
    os.makedirs(a.cikti, exist_ok=True)
    kolonlar = ["kod", "dosya", "tur", "degisen"]
    for al in ALANLAR:
        if any(al in s for s in satirlar):
            kolonlar += ([al + "_kod"] if al in ONEK else []) + [al]
    kolonlar += ["genislik", "yukseklik"]
    csv_yol = os.path.join(a.cikti, ad + ".csv")
    with open(csv_yol, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=kolonlar, extrasaction="ignore")
        w.writeheader()
        w.writerows(satirlar)

    md_yol = os.path.join(a.cikti, ad + ".md")
    gorunen = ["kanca", "govde", "cta", "platform", "oran", "dil", "sure"]
    with open(md_yol, "w", encoding="utf-8") as f:
        baslik = "Teslim sürümleri" if a.teslim else (f"Test turu {a.tur}" if not a.hepsi else "Tam tablo")
        f.write(f"# {veri['proje']} — {baslik}\n\n")
        for s in aciklama:
            f.write(f"- {s}\n")
        f.write("\n| Kod | " + " | ".join(BASLIK[g] for g in gorunen) + " | Dosya |\n")
        f.write("|---|" + "---|" * len(gorunen) + "---|\n")
        for s in satirlar:
            hucre = []
            for g in gorunen:
                deger = f"{s.get(g + '_kod', '')}: {s.get(g, '')}" if g in ONEK else str(s.get(g, ""))
                if degisken and g == degisken:
                    deger = f"**{deger}**"
                hucre.append(deger.replace("|", "/"))
            f.write(f"| {s['kod']} | " + " | ".join(hucre) + f" | `{s['dosya']}` |\n")
        if not (a.teslim or a.hepsi):
            f.write("\n## Nasıl okunur\n\n"
                    "- Her sürüm ayrı reklam setinde, **aynı hedefleme ve aynı bütçeyle** yayınlanır.\n"
                    "- Sürüm başına en az ~1.000 gösterim; 3–7 gün.\n"
                    "- **Kanca oranı** = 3 sn izlenme ÷ gösterim. **Tutma oranı** = tamamlanan izlenme ÷ 3 sn izlenme.\n"
                    "- **3. gün:** en kötü iki sürüm durdurulur. **7. gün:** kazanan büyütülür, "
                    "kazanandan yola çıkıp yeni kancalar yazılır.\n"
                    "- Sonuçları bu tabloya ekleyin: | Kod | Gösterim | Kanca oranı | Tutma oranı | Tıklama | Karar |\n")
    print(f"{len(satirlar)} sürüm yazıldı.\nMD : {md_yol}\nCSV: {csv_yol}")


if __name__ == "__main__":
    main()
