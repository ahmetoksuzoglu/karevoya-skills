# -*- coding: utf-8 -*-
"""
dikey_kadraj.py — Yatay (16:9) videodan 9:16 / 4:5 / 1:1 sürüm çıkarır (ya da tersi).

Modlar:
  takip  : Kadraj konuyu izler (yüz varsa yüz, yoksa hareket + göze çarpan bölge).
           Yol yumuşatılır, titremez; her sahne kesmesinde sıfırlanır.
  sabit  : Her sahnede tek, sabit kadraj (sahnenin konusunun ortası). Sakin, güvenli.
  sigdir : Kırpmadan sığdırır; boşluklara videonun bulanık hali konur (logo/yazı kesilmesin diye).

Ses aynen korunur. Ücretli servis yok, internet gerekmez.
Yüz algılama için (isteğe bağlı) OpenCV YuNet modeli: --yuz-modeli <dosya.onnx>
ya da bu klasörde modeller/face_detection_yunet*.onnx. Model yoksa hareket/göze çarpan
bölgeyle çalışır (çizgi film ve ürün planlarında zaten daha iyi sonuç verir).

Örnek:
  python dikey_kadraj.py film.mp4 film_9x16.mp4 --oran 9:16 --mod takip
  python dikey_kadraj.py film.mp4 film_1x1.mp4 --oran 1:1 --mod sabit
  python dikey_kadraj.py logo.mp4 logo_9x16.mp4 --oran 9:16 --mod sigdir
Çıktının yanına <ad>.kontrol.jpg yazılır: her sahnenin ortasından bir kare ve seçilen kadraj.
"""
import argparse
import glob
import json
import os
import subprocess
import sys

import cv2
import numpy as np

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

STANDART = {"9:16": (1080, 1920), "4:5": (1080, 1350), "1:1": (1080, 1080), "16:9": (1920, 1080)}
ANALIZ_GENISLIK = 480
ANALIZ_HIZI = 6.0   # saniyede kaç kare incelenir


def bilgi(m):
    print(m, flush=True)


def ffprobe(yol):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate,nb_frames:format=duration", "-of", "json", yol],
                       capture_output=True, text=True)
    d = json.loads(r.stdout or "{}")
    s = d["streams"][0]
    return int(s["width"]), int(s["height"]), s["r_frame_rate"], float(d["format"].get("duration", 0))


def ses_var_mi(yol):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                        "-of", "csv=p=0", yol], capture_output=True, text=True)
    return bool(r.stdout.strip())


def cift(x):
    return int(x) // 2 * 2


# ---------------------------------------------------------------- sahneler
def sahneleri_bul(yol, kare_sayisi):
    try:
        from scenedetect import detect, ContentDetector
        liste = detect(yol, ContentDetector(threshold=27.0, min_scene_len=12))
        kesimler = sorted({int(getattr(s[0], "frame_num", None) if getattr(s[0], "frame_num", None) is not None else s[0].get_frames()) for s in liste} | {0})
    except Exception as e:
        bilgi(f"Not: sahne tespiti yapılamadı ({e}); tüm video tek sahne sayılıyor.")
        kesimler = [0]
    kesimler = [k for k in kesimler if k < kare_sayisi]
    return [(a, b) for a, b in zip(kesimler, kesimler[1:] + [kare_sayisi])]


# ---------------------------------------------------------------- algılayıcılar
class YuzBulucu:
    def __init__(self, model_yolu):
        self.tur, self.det = None, None
        aday = [model_yolu] if model_yolu else sorted(glob.glob(os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "modeller", "face_detection_yunet*.onnx")))
        for m in aday:
            if m and os.path.isfile(m):
                try:
                    self.det = cv2.FaceDetectorYN_create(m, "", (320, 320), 0.7, 0.3, 50)
                    self.tur = "yunet"
                    return
                except Exception as e:
                    bilgi(f"Not: yüz modeli açılamadı ({e}).")
        haar = os.path.join(getattr(cv2, "data", None).haarcascades if hasattr(cv2, "data") else "",
                            "haarcascade_frontalface_default.xml")
        if os.path.isfile(haar):
            self.det = cv2.CascadeClassifier(haar)
            self.tur = "haar"

    def bul(self, kare):
        """[(cx, cy, alan, guven)] — analiz karesi koordinatlarında."""
        if self.tur == "yunet":
            h, w = kare.shape[:2]
            self.det.setInputSize((w, h))
            _, yuzler = self.det.detect(kare)
            if yuzler is None:
                return []
            return [(f[0] + f[2] / 2, f[1] + f[3] / 2, f[2] * f[3], float(f[-1])) for f in yuzler]
        if self.tur == "haar":
            gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
            yuzler = self.det.detectMultiScale(gri, 1.1, 5, minSize=(24, 24))
            return [(x + w / 2, y + h / 2, w * h, 0.8) for (x, y, w, h) in yuzler]
        return []


def belirginlik(gri_kucuk):
    """Spektral artık yöntemiyle göze çarpan bölge haritası (0-1)."""
    f = np.fft.fft2(gri_kucuk.astype(np.float32))
    log_genlik = np.log(np.abs(f) + 1e-6)
    faz = np.angle(f)
    artik = log_genlik - cv2.blur(log_genlik, (3, 3))
    s = np.abs(np.fft.ifft2(np.exp(artik + 1j * faz))) ** 2
    s = cv2.GaussianBlur(s.astype(np.float32), (0, 0), 2.5)
    return (s - s.min()) / (s.max() - s.min() + 1e-6)


def agirlik_merkezi(harita):
    # hafif orta eğilimi: belirsiz karelerde kadraj kenardaki ayrıntıya kaçmasın
    hh, ww = harita.shape
    yy, xx = np.indices(harita.shape)
    harita = harita * np.exp(-0.5 * (((xx - ww / 2) / (0.35 * ww)) ** 2 + ((yy - hh / 2) / (0.45 * hh)) ** 2))
    esik = np.quantile(harita, 0.90)
    m = np.where(harita >= esik, harita, 0) ** 2
    t = m.sum()
    if t <= 1e-9:
        return None
    ys, xs = np.indices(m.shape)
    return float((xs * m).sum() / t), float((ys * m).sum() / t)


# ---------------------------------------------------------------- analiz
def analiz(yol, kare_sayisi, fps, yuz):
    cap = cv2.VideoCapture(yol)
    adim = max(1, int(round(fps / ANALIZ_HIZI)))
    ornekler, onceki, i = [], None, 0
    yuz_sayisi = 0
    while True:
        if i % adim:
            if not cap.grab():
                break
            i += 1
            continue
        ok, kare = cap.read()
        if not ok:
            break
        h, w = kare.shape[:2]
        olcek = ANALIZ_GENISLIK / float(w)
        kucuk = cv2.resize(kare, (ANALIZ_GENISLIK, int(h * olcek)), interpolation=cv2.INTER_AREA)
        hedef, guven = None, 0.0
        yuzler = yuz.bul(kucuk) if yuz.tur else []
        if yuzler:
            yuz_sayisi += 1
            en = max(yuzler, key=lambda f: f[2] * f[3])
            hedef, guven = (en[0], en[1] - 0.0), 1.0
        else:
            gri = cv2.cvtColor(kucuk, cv2.COLOR_BGR2GRAY)
            gk = cv2.resize(gri, (96, int(96 * gri.shape[0] / gri.shape[1])), interpolation=cv2.INTER_AREA)
            harita = belirginlik(gk)
            if onceki is not None and onceki.shape == gk.shape:
                hareket = cv2.GaussianBlur(cv2.absdiff(gk, onceki).astype(np.float32), (0, 0), 2)
                if hareket.max() > 12:
                    harita = 0.4 * harita + 0.6 * hareket / hareket.max()
            onceki = gk
            m = agirlik_merkezi(harita)
            if m:
                k = gri.shape[1] / float(gk.shape[1])
                hedef, guven = (m[0] * k, m[1] * k), 0.5
        if hedef:
            ornekler.append((i, hedef[0] / olcek, hedef[1] / olcek, guven))
        i += 1
    cap.release()
    return ornekler, yuz_sayisi


# ---------------------------------------------------------------- yol
def medyan_suz(x, pencere):
    if len(x) < 3 or pencere < 3:
        return x
    r = pencere // 2
    return np.array([np.median(x[max(0, i - r):i + r + 1]) for i in range(len(x))])


def gauss_yumusat(x, sigma):
    if sigma < 0.5 or len(x) < 3:
        return x
    r = int(3 * sigma)
    c = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2)
    c /= c.sum()
    return np.convolve(np.pad(x, r, mode="edge"), c, mode="valid")


def kamera_yolu(hedef, fps, olu_bolge, azami_hiz):
    """Ölü bölgeli, hız sınırlı 'kameraman' hareketi: küçük kıpırtıya tepki vermez."""
    p = np.empty_like(hedef)
    p[0] = hedef[0]
    for i in range(1, len(hedef)):
        fark = hedef[i] - p[i - 1]
        if abs(fark) > olu_bolge:
            hareket = np.clip(fark - np.sign(fark) * olu_bolge, -azami_hiz / fps, azami_hiz / fps)
            p[i] = p[i - 1] + hareket
        else:
            p[i] = p[i - 1]
    return gauss_yumusat(p, fps * 0.25)


def yol_hesapla(ornekler, sahneler, kare_sayisi, fps, src, krop, mod):
    sw, sh = src
    kw, kh = krop
    cx = np.full(kare_sayisi, sw / 2.0)
    cy = np.full(kare_sayisi, sh / 2.0)
    ozet = []
    for (a, b) in sahneler:
        s = [o for o in ornekler if a <= o[0] < b]
        if not s:
            ozet.append({"kareler": [a, b], "yontem": "orta"})
            continue
        idx = np.array([o[0] for o in s], float)
        xs = np.array([o[1] for o in s], float)
        ys = np.array([o[2] for o in s], float)
        yuzlu = np.mean([o[3] for o in s]) > 0.75
        if mod == "sabit" or len(s) < 3:
            cx[a:b], cy[a:b] = np.median(xs), np.median(ys)
        else:
            pen = max(3, int(ANALIZ_HIZI * 0.8) | 1)
            xs, ys = medyan_suz(xs, pen), medyan_suz(ys, pen)
            kareler = np.arange(a, b)
            hx = gauss_yumusat(np.interp(kareler, idx, xs), fps * 0.5)
            hy = gauss_yumusat(np.interp(kareler, idx, ys), fps * 0.5)
            cx[a:b] = kamera_yolu(hx, fps, 0.06 * sw, 0.35 * kw)
            cy[a:b] = kamera_yolu(hy, fps, 0.06 * sh, 0.35 * kh)
        ozet.append({"kareler": [a, b], "yontem": ("yüz" if yuzlu else "hareket/belirginlik") + "-" + mod})
    x0 = np.clip(np.round(cx - kw / 2), 0, sw - kw).astype(int)
    y0 = np.clip(np.round(cy - kh / 2), 0, sh - kh).astype(int)
    return x0, y0, ozet


# ---------------------------------------------------------------- çıktı
def kirp_ve_yaz(yol, cikti, x0, y0, krop, hedef_boyut, fps_str, ses):
    kw, kh = krop
    tw, th = hedef_boyut
    cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
           "-s", f"{tw}x{th}", "-r", fps_str, "-i", "-"]
    if ses:
        cmd += ["-i", yol, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", cikti]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    cap = cv2.VideoCapture(yol)
    i, son = 0, len(x0) - 1
    while True:
        ok, kare = cap.read()
        if not ok:
            break
        j = min(i, son)
        parca = kare[y0[j]:y0[j] + kh, x0[j]:x0[j] + kw]
        if (kw, kh) != (tw, th):
            parca = cv2.resize(parca, (tw, th), interpolation=cv2.INTER_LANCZOS4 if tw > kw else cv2.INTER_AREA)
        pr.stdin.write(np.ascontiguousarray(parca).tobytes())
        i += 1
    cap.release()
    pr.stdin.close()
    if pr.wait() != 0:
        sys.exit("ffmpeg kodlama hatası.")


def sigdir(yol, cikti, hedef_boyut, ses):
    tw, th = hedef_boyut
    filtre = (f"[0:v]split=2[a][b];[a]scale={tw}:{th}:force_original_aspect_ratio=increase,crop={tw}:{th},"
              f"gblur=sigma=30,eq=brightness=-0.10:saturation=0.8[bg];"
              f"[b]scale={tw}:{th}:force_original_aspect_ratio=decrease[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,format=yuv420p[v]")
    cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", yol, "-filter_complex", filtre, "-map", "[v]"]
    if ses:
        cmd += ["-map", "0:a", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-movflags", "+faststart", cikti]
    if subprocess.run(cmd).returncode != 0:
        sys.exit("ffmpeg hatası (sigdir).")


def kontrol_karesi(yol, sahneler, x0, y0, krop, cikti_jpg):
    cap = cv2.VideoCapture(yol)
    kutular = []
    for (a, b) in sahneler[:12]:
        orta = (a + b) // 2
        cap.set(cv2.CAP_PROP_POS_FRAMES, orta)
        ok, kare = cap.read()
        if not ok:
            continue
        kare = kare.copy()
        cv2.rectangle(kare, (int(x0[orta]), int(y0[orta])),
                      (int(x0[orta]) + krop[0], int(y0[orta]) + krop[1]), (0, 255, 255), max(2, kare.shape[1] // 240))
        h, w = kare.shape[:2]
        kutular.append(cv2.resize(kare, (480, int(480 * h / w))))
    cap.release()
    if not kutular:
        return
    sutun = 3
    while len(kutular) % sutun:
        kutular.append(np.zeros_like(kutular[0]))
    satirlar = [np.hstack(kutular[i:i + sutun]) for i in range(0, len(kutular), sutun)]
    cv2.imwrite(cikti_jpg, np.vstack(satirlar), [cv2.IMWRITE_JPEG_QUALITY, 85])


def main():
    p = argparse.ArgumentParser(description="Videoyu başka orana çevirir (9:16, 4:5, 1:1, 16:9).")
    p.add_argument("girdi")
    p.add_argument("cikti")
    p.add_argument("--oran", default="9:16", help="9:16, 4:5, 1:1, 16:9 ya da G:Y")
    p.add_argument("--mod", choices=["takip", "sabit", "sigdir"], default="takip")
    p.add_argument("--boyut", default="standart",
                   help="'standart' (9:16 -> 1080x1920 ...), 'kaynak' (büyütme yok) ya da GxY")
    p.add_argument("--yuz-modeli", default=None, help="OpenCV YuNet .onnx dosyası (isteğe bağlı)")
    a = p.parse_args()

    if not os.path.isfile(a.girdi):
        sys.exit(f"Dosya bulunamadı: {a.girdi}")
    if os.path.abspath(a.girdi) == os.path.abspath(a.cikti):
        sys.exit("Çıktı, girdinin üstüne yazılamaz.")
    sw, sh, fps_str, sure = ffprobe(a.girdi)
    num, den = (fps_str.split("/") + ["1"])[:2]
    fps = float(num) / float(den or 1)
    og, oy = [float(x) for x in a.oran.split(":")]
    r = og / oy
    if sw / sh > r:
        krop = (cift(sh * r), cift(sh))
    else:
        krop = (cift(sw), cift(sw / r))

    if a.boyut == "standart":
        hedef = STANDART.get(a.oran) or (cift(1080 * r) if r < 1 else 1920, 1920 if r < 1 else cift(1920 / r))
    elif a.boyut == "kaynak":
        hedef = krop
    else:
        hedef = tuple(int(x) for x in a.boyut.lower().split("x"))
    ses = ses_var_mi(a.girdi)
    os.makedirs(os.path.dirname(os.path.abspath(a.cikti)), exist_ok=True)
    bilgi(f"Girdi {sw}x{sh}, {fps:.2f} kare/sn, {sure:.1f} sn -> {a.oran} {hedef[0]}x{hedef[1]}, mod: {a.mod}")
    if a.mod != "sigdir" and hedef[0] / krop[0] > 1.5:
        bilgi(f"Uyarı: kırpılan alan {krop[0]}x{krop[1]}; {hedef[0]}x{hedef[1]} için {hedef[0] / krop[0]:.1f} kat "
              "büyütülecek, görüntü yumuşak olabilir. Mümkünse yüksek çözünürlüklü kaynak kullanın.")

    if a.mod == "sigdir":
        sigdir(a.girdi, a.cikti, hedef, ses)
        bilgi(f"Bitti: {a.cikti}")
        return

    cap = cv2.VideoCapture(a.girdi)
    kare_sayisi = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or int(sure * fps)
    cap.release()
    sahneler = sahneleri_bul(a.girdi, kare_sayisi)
    yuz = YuzBulucu(a.yuz_modeli)
    bilgi(f"{len(sahneler)} sahne. Yüz algılama: {yuz.tur or 'yok (hareket/belirginlik kullanılıyor)'}")
    ornekler, yuzlu = analiz(a.girdi, kare_sayisi, fps, yuz)
    x0, y0, ozet = yol_hesapla(ornekler, sahneler, kare_sayisi, fps, (sw, sh), krop, a.mod)
    kirp_ve_yaz(a.girdi, a.cikti, x0, y0, krop, hedef, fps_str, ses)

    taban = os.path.splitext(a.cikti)[0]
    kontrol_karesi(a.girdi, sahneler, x0, y0, krop, taban + ".kontrol.jpg")
    with open(taban + ".kadraj.json", "w", encoding="utf-8") as f:
        json.dump({"girdi": os.path.basename(a.girdi), "oran": a.oran, "mod": a.mod, "kirpma": krop,
                   "cikti_boyutu": hedef, "yuz_algilama": yuz.tur, "yuzlu_ornek": yuzlu,
                   "sahneler": ozet}, f, ensure_ascii=False, indent=1)
    bilgi(f"Bitti: {a.cikti}\nKontrol karesi: {taban}.kontrol.jpg (sarı çerçeve = kadraj)")


if __name__ == "__main__":
    main()
