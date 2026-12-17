# -*- coding: utf-8 -*-
"""
Karevoya - animatik kurucu (17 Aralık 2026; karevoya-yapim becerisi).

Bir sahneyi video kredisi harcamadan önce izlemek için: kareler + gerçek sesler + müzik,
plan süreleriyle art arda. Kredi harcamaz, kaynak dosyalara dokunmaz.

  python animatik_kur.py "<sahne klasörü>/animatik.json"
  python animatik_kur.py "<...>/animatik.json" --cikti "<...>/ANIMATIK v2.mp4"

animatik.json (yollar json dosyasının klasörüne göre):
{
  "sahne": "2. Bölüm - Sahne 02",
  "oran": "16:9",            (16:9 | 9:16 | 1:1; yazılmazsa 16:9)
  "karsilastirma": "anime plan 3–4 sn",   (isteğe bağlı; rapora yazılır)
  "muzik": [{"dosya": "MÜZİK/M01.mp3", "bas": 0, "db": -16}],
  "planlar": [
    {"no": "P01", "sure": 4.0, "gorsel": "Görseller/A01.png",
     "eylem": "Ela merdivenden zıplayarak iner",
     "efekt": "ayak sesleri",
     "replikler": [{"dosya": "SESLER/001_ELA.mp3", "bas": 0.3, "metin": "Geldim, geldim!"}]}
  ]
}
- gorsel png/jpg ya da mp4 olabilir (mp4 plan süresine kırpılır, kısaysa son karede bekler).
  Yoksa ya da boşsa gri kart çizilir (eylem yazısıyla).
- replik "dosya" yazılmazsa ses yok sayılır: süre kelime sayısından tahmin edilir, rapora "tahmini" yazılır.
- replik "bas": plan başından saniye. Yazılmazsa replikler arka arkaya, 0,3 sn arayla dizilir.
- "sure" yazılmazsa repliklerin bitişi + 0,8 sn alınır (en az 2 sn).

Çıktı: <sahne klasörü>/ANIMATIK.mp4 ve ANIMATIK_RAPOR.md (zamanlama tablosu + donukluk ölçüleri).
"""
import sys as _s
for _a in (_s.stdout, _s.stderr):
    try:
        _a.reconfigure(encoding="utf-8")
    except Exception:
        pass

import argparse, json, os, shutil, subprocess, sys

FPS = 24
ORANLAR = {"16:9": (854, 480), "9:16": (480, 854), "1:1": (640, 640)}
W, H = ORANLAR["16:9"]
FONT = "C\\:/Windows/Fonts/arial.ttf"
FONT_B = "C\\:/Windows/Fonts/arialbd.ttf"


def ffbul(ad):
    yol = shutil.which(ad)
    if yol:
        return yol
    shot = os.path.join(os.path.expanduser("~"), "AppData", "Local", "Programs", "Shotcut", ad + ".exe")
    if os.path.exists(shot):
        return shot
    sys.exit(f"{ad} bulunamadı")


FF, FP = ffbul("ffmpeg"), ffbul("ffprobe")


def calis(cmd):
    p = subprocess.run(cmd, capture_output=True)
    if p.returncode != 0:
        sys.exit("ffmpeg hatası:\n" + p.stderr.decode("utf-8", "replace")[-1500:])


def sure_ol(yol):
    p = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", yol],
                       capture_output=True, text=True)
    return float(p.stdout.strip())


def yaz(s):
    sys.stdout.buffer.write((s + "\n").encode("utf-8"))


def metin_dosyasi(is_klasoru, ad, metin):
    yol = os.path.join(is_klasoru, ad)
    with open(yol, "w", encoding="utf-8", newline="\n") as f:
        f.write(metin)
    return yol.replace("\\", "/").replace(":", "\\:")


def plan_videosu(p, i, kok, is_klasoru, bas_zaman):
    cikti = os.path.join(is_klasoru, f"plan_{i:03d}.mp4")
    ust = f'{p["no"]}  ·  {p["sure"]:.1f} sn  ·  {zk(bas_zaman)}'
    alt_satirlar = []
    if p.get("eylem"):
        alt_satirlar.append(p["eylem"])
    for r in p["replikler"]:
        if r.get("metin"):
            alt_satirlar.append(f'"{r["metin"]}"')
    if p.get("efekt"):
        alt_satirlar.append(f'[efekt: {p["efekt"]}]')
    ust_dosya = metin_dosyasi(is_klasoru, f"ust_{i:03d}.txt", ust)
    alt_dosya = metin_dosyasi(is_klasoru, f"alt_{i:03d}.txt", "\n".join(alt_satirlar) or " ")
    satir = max(1, len(alt_satirlar))
    kutu = 16 + 24 * satir
    yazi = (f"drawbox=x=0:y=0:w=iw:h=34:color=black@0.55:t=fill,"
            f"drawtext=fontfile='{FONT_B}':textfile='{ust_dosya}':fontsize=18:fontcolor=white:x=12:y=8,"
            f"drawbox=x=0:y=ih-{kutu}:w=iw:h={kutu}:color=black@0.55:t=fill,"
            f"drawtext=fontfile='{FONT}':textfile='{alt_dosya}':fontsize=17:line_spacing=6:fontcolor=white:"
            f"x=12:y=h-{kutu - 9}")
    gorsel = os.path.join(kok, p["gorsel"]) if p.get("gorsel") else ""
    if gorsel and os.path.exists(gorsel) and os.path.splitext(gorsel)[1].lower() in (".mp4", ".mov", ".mkv", ".webm"):
        vf = (f"trim=0:{p['sure']:.3f},setpts=PTS-STARTPTS,fps={FPS},tpad=stop_mode=clone:stop_duration={p['sure']:.3f},"
              f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=black,"
              f"setsar=1,format=yuv420p,{yazi}")
        cmd = [FF, "-v", "error", "-y", "-i", gorsel, "-an", "-vf", vf, "-t", f'{p["sure"]:.3f}', "-r", str(FPS),
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p", cikti]
    elif gorsel and os.path.exists(gorsel):
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=black,"
              f"setsar=1,format=yuv420p,{yazi}")
        cmd = [FF, "-v", "error", "-y", "-loop", "1", "-t", f'{p["sure"]:.3f}', "-i", gorsel,
               "-vf", vf, "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
               "-pix_fmt", "yuv420p", cikti]
    else:
        if gorsel:
            p["_uyari"].append(f"görsel bulunamadı: {p['gorsel']}")
        cmd = [FF, "-v", "error", "-y", "-f", "lavfi", "-t", f'{p["sure"]:.3f}',
               "-i", f"color=c=0x3a3a3a:s={W}x{H}:r={FPS}",
               "-vf", f"format=yuv420p,{yazi}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", cikti]
    calis(cmd)
    return cikti


def zk(s):
    return f"{int(s // 60)}:{s % 60:04.1f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--cikti")
    a = ap.parse_args()
    kok = os.path.dirname(os.path.abspath(a.json))
    veri = json.load(open(a.json, encoding="utf-8"))
    global W, H
    if veri.get("oran", "16:9") not in ORANLAR:
        sys.exit(f"oran 16:9, 9:16 ya da 1:1 olmalı: {veri.get('oran')}")
    W, H = ORANLAR[veri.get("oran", "16:9")]
    cikti = a.cikti or os.path.join(kok, "ANIMATIK.mp4")
    is_klasoru = cikti + ".is"
    os.makedirs(is_klasoru, exist_ok=True)

    # 1. zamanlama
    t = 0.0
    planlar = veri["planlar"]
    for p in planlar:
        p["_uyari"] = []
        imlec = 0.3
        for r in p.get("replikler", []):
            if r.get("dosya"):
                yol = os.path.join(kok, r["dosya"])
                if not os.path.exists(yol):
                    sys.exit(f"ses dosyası yok: {r['dosya']}")
                r["_sure"] = sure_ol(yol)
                r["_yol"] = yol
            else:  # ses yok: süre kelime sayısından tahmin (saniyede ~2 kelime)
                r["_sure"] = round(len(str(r.get("metin", "")).split()) / 2.0 + 0.5, 1)
                r["_yol"] = None
                p["_tahmini"] = True
            if "bas" not in r:
                r["bas"] = imlec
            imlec = r["bas"] + r["_sure"] + 0.3
        p.setdefault("replikler", [])
        bitis = max([r["bas"] + r["_sure"] for r in p["replikler"]], default=0)
        if not p.get("sure"):
            p["sure"] = max(2.0, round(bitis + 0.8, 1))
        if bitis > p["sure"] + 0.05:
            p["_uyari"].append(f"replik sığmıyor: replikler {bitis:.1f} sn, plan {p['sure']:.1f} sn")
        p["_bas"] = t
        p["_konusma"] = sum(r["_sure"] for r in p["replikler"])
        t += p["sure"]
    toplam = t

    # 2. görüntü
    parcalar = [plan_videosu(p, i, kok, is_klasoru, p["_bas"]) for i, p in enumerate(planlar)]
    liste = os.path.join(is_klasoru, "liste.txt")
    with open(liste, "w", encoding="utf-8") as f:
        for y in parcalar:
            f.write(f"file '{y}'\n")
    goruntu = os.path.join(is_klasoru, "goruntu.mp4")
    calis([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", liste, "-c", "copy", goruntu])

    # 3. ses: replikler + müzik
    girdiler, suzgec, etiketler = [], [], []
    n = 0
    for p in planlar:
        for r in p["replikler"]:
            if not r["_yol"]:
                continue
            girdiler += ["-i", r["_yol"]]
            ms = int(round((p["_bas"] + r["bas"]) * 1000))
            suzgec.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{n}]")
            etiketler.append(f"[a{n}]")
            n += 1
    for m in veri.get("muzik", []):
        girdiler += ["-i", os.path.join(kok, m["dosya"])]
        ms = int(round(m.get("bas", 0) * 1000))
        suzgec.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={m.get('db', -16)}dB,"
                      f"adelay={ms}|{ms}[a{n}]")
        etiketler.append(f"[a{n}]")
        n += 1
    ses = os.path.join(is_klasoru, "ses.wav")
    if etiketler:
        suzgec.append("".join(etiketler) + f"amix=inputs={len(etiketler)}:normalize=0:dropout_transition=0,"
                      f"atrim=0:{toplam:.3f},apad=whole_dur={toplam:.3f}[out]")
        calis([FF, "-v", "error", "-y"] + girdiler + ["-filter_complex", ";".join(suzgec), "-map", "[out]", ses])
    else:
        calis([FF, "-v", "error", "-y", "-f", "lavfi", "-t", f"{toplam:.3f}", "-i", "anullsrc=r=48000:cl=stereo", ses])
    calis([FF, "-v", "error", "-y", "-i", goruntu, "-i", ses, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
           "-shortest", cikti])

    # 4. rapor
    sozsuz = [p for p in planlar if not p["replikler"]]
    # en uzun konuşmasız aralık
    araliklar, son = [], 0.0
    konusmalar = sorted((p["_bas"] + r["bas"], p["_bas"] + r["bas"] + r["_sure"]) for p in planlar for r in p["replikler"])
    for b, e in konusmalar:
        if b > son:
            araliklar.append((son, b))
        son = max(son, e)
    if toplam > son:
        araliklar.append((son, toplam))
    en_uzun = max(araliklar, key=lambda x: x[1] - x[0], default=(0, 0))
    replik_sayisi = sum(len(p["replikler"]) for p in planlar)
    ort_plan = toplam / len(planlar) if planlar else 0
    rapor = [f"# {veri.get('sahne', 'Sahne')} — animatik raporu", "",
             f"Dosya: `{os.path.basename(cikti)}` · toplam {zk(toplam)} · {len(planlar)} plan · {replik_sayisi} replik", "",
             "## Donukluk ölçüleri" + (f" (karşılaştırma: {veri['karsilastirma']})" if veri.get("karsilastirma") else ""), "",
             f"- Ortalama plan süresi: **{ort_plan:.1f} sn**",
             f"- Dakikada replik: **{replik_sayisi / (toplam / 60):.1f}**" if toplam else "- Dakikada replik: -",
             f"- Sözsüz plan: **{len(sozsuz)} / {len(planlar)}**" + (f" ({', '.join(p['no'] for p in sozsuz)})" if sozsuz else ""),
             f"- En uzun konuşmasız aralık: **{en_uzun[1] - en_uzun[0]:.1f} sn** ({zk(en_uzun[0])}–{zk(en_uzun[1])})",
             f"- Konuşma payı: **%{100 * sum(p['_konusma'] for p in planlar) / toplam:.0f}** (konuşmaların toplam süresi / sahne süresi)" if toplam else "",
             "", "## Plan plan", "",
             "| Plan | Başlangıç | Süre | Konuşma | Görsel | Not |", "|---|---|---|---|---|---|"]
    for p in planlar:
        rapor.append(f"| {p['no']} | {zk(p['_bas'])} | {p['sure']:.1f} | {p['_konusma']:.1f} | "
                     f"{'var' if p.get('gorsel') and not any('görsel bulunamadı' in u for u in p['_uyari']) else 'gri kart'} | "
                     f"{'; '.join(p['_uyari'] + (['konuşma süresi tahmini (ses yok)'] if p.get('_tahmini') else []))} |")
    rapor += ["", "Ölçüler yardımcıdır; karar yapımcının izlemesidir. Kredi ve para harcanmadı."]
    with open(os.path.join(kok, os.path.splitext(os.path.basename(cikti))[0] + "_RAPOR.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(rapor) + "\n")
    shutil.rmtree(is_klasoru, ignore_errors=True)
    yaz("\n".join(rapor))
    yaz(f"\nanimatik: {cikti}")


if __name__ == "__main__":
    main()
