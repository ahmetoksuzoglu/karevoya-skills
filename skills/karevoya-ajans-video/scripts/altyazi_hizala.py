# -*- coding: utf-8 -*-
"""
altyazi_hizala.py — Onaylı Türkçe metni seslendirmeye kelime kelime oturtur.

Ne yapar:
  * Seslendirme (ses ya da video) + ONAYLI senaryo metni -> kelime zamanlı altyazı.
    Metin yeniden yazılmaz; ş, ğ, ı, İ ve marka adları metinde nasıl yazıldıysa öyle kalır.
  * Çıktılar: <ad>.srt (satır düzeyi, 9:16 için varsayılan 2 satır x 32 karakter),
    <ad>.kelimeler.json (kelime kelime zaman), istenirse <ad>.ass ve altyazısı gömülü video.
  * Metin verilmezse önce sesi yazıya döker (<ad>.dokum.txt), sonra hizalar.
    Döküm hatalı olabilir: düzeltip --metin ile tekrar çalıştırın.

Hizalama motorları (sırayla denenir, --motor ile seçilebilir):
  1. wav2vec2 : WhisperX + Türkçe hizalama modeli (mpoyraz/wav2vec2-xls-r-300m-cv7-turkish).
                İlk kullanımda Hugging Face'ten iner; --hizalama-modeli ile yerel klasör verilebilir.
  2. whisper  : Yerel Whisper modeli (~/.cache/whisper/*.pt) ile metni sese zorla oturtur.
                İnternet gerektirmez. (openai-whisper paketi, MIT)
Hiçbir ücretli servis ya da API anahtarı kullanılmaz.

Örnek:
  python altyazi_hizala.py ses.wav --metin senaryo.txt --cikti cikti/ --ad reklam_v1
  python altyazi_hizala.py video.mp4 --metin senaryo.txt --gom --buyuk-harf
  python altyazi_hizala.py video.mp4            (metin yok: döküm + hizalama)

Metin dosyası: düz UTF-8 metin. Boş satır = burada yeni altyazı başlasın.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata

try:  # kurum ağlarında Windows sertifika deposunu kullan (indirmeler için)
    import truststore
    truststore.inject_into_ssl()
except Exception:
    pass

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

SR = 16000
CUMLE_SONU = re.compile(r"[.!?…]+[\"'”’)»]*$")
ARA_DURAK = re.compile(r"[,;:—–-]+[\"'”’)»]*$")
NOKTALAMA = ".,;:!?…\"'“”‘’()[]«»—–-"


# ---------------------------------------------------------------- Türkçe harf
def tr_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def tr_buyuk(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


def sade(s):
    """Karşılaştırma için: küçük harf, noktalama yok."""
    return tr_kucuk(s).strip(NOKTALAMA + " ")


def bilgi(msg):
    print(msg, flush=True)


# ---------------------------------------------------------------- metin
def metni_oku(yol):
    with open(yol, "r", encoding="utf-8-sig") as f:
        ham = unicodedata.normalize("NFC", f.read())
    kelimeler = []
    for paragraf in re.split(r"\n\s*\n", ham):
        parcalar = paragraf.split()
        for i, k in enumerate(parcalar):
            kelimeler.append({"kelime": k, "zorunlu_kes": i == len(parcalar) - 1})
    if kelimeler:
        kelimeler[-1]["zorunlu_kes"] = True
    return kelimeler


# ---------------------------------------------------------------- ses
def sesi_yukle(yol):
    import numpy as np
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-i", yol, "-f", "s16le", "-ac", "1",
           "-acodec", "pcm_s16le", "-ar", str(SR), "-"]
    out = subprocess.run(cmd, capture_output=True)
    if out.returncode != 0 or not out.stdout:
        sys.exit("Ses okunamadı (ffmpeg): " + out.stderr.decode("utf-8", "replace")[-400:])
    return np.frombuffer(out.stdout, np.int16).astype(np.float32) / 32768.0


# ---------------------------------------------------------------- whisper
_WHISPER = {}


def whisper_yukle(model_adi):
    if model_adi not in _WHISPER:
        import whisper
        bilgi(f"Whisper modeli yükleniyor: {model_adi} (yerel)")
        _WHISPER[model_adi] = whisper.load_model(model_adi, device="cpu")
    return _WHISPER[model_adi]


def whisper_dokum(ses, model_adi):
    model = whisper_yukle(model_adi)
    bilgi("Ses yazıya dökülüyor (metin verilmedi)...")
    r = model.transcribe(ses, language="tr", fp16=False, word_timestamps=True,
                         condition_on_previous_text=False)
    kelimeler = []
    for seg in r["segments"]:
        for w in seg.get("words", []):
            t = w["word"].strip()
            if t:
                kelimeler.append({"kelime": t, "baslangic": float(w["start"]),
                                  "bitis": float(w["end"]), "skor": float(w.get("probability", 0))})
    return kelimeler, r["text"].strip()


def whisper_pencere_hizala(model, ses_parca, kelimeler):
    """Verilen kelimeleri ≤30 sn'lik ses parçasına oturtur. Zamanlar parçaya göredir."""
    import whisper
    from whisper.audio import N_FRAMES, N_SAMPLES, HOP_LENGTH, log_mel_spectrogram
    from whisper.timing import find_alignment
    tok = whisper.tokenizer.get_tokenizer(model.is_multilingual, num_languages=model.num_languages,
                                          language="tr", task="transcribe")
    metin = " " + " ".join(k["kelime"] for k in kelimeler)
    tokens = tok.encode(metin)
    if len(tokens) > 440:
        raise ValueError("Pencere çok uzun (token sınırı)")
    mel = log_mel_spectrogram(ses_parca, model.dims.n_mels, padding=N_SAMPLES)[:, :N_FRAMES]
    num_frames = min(len(ses_parca) // HOP_LENGTH, N_FRAMES)
    hiz = find_alignment(model, tok, tokens, mel, num_frames)
    # parçaları karakter konumuyla kendi kelimelerimize eşle
    sinirlar, pos = [], 0
    for k in kelimeler:
        pos += 1  # boşluk
        sinirlar.append((pos, pos + len(k["kelime"])))
        pos += len(k["kelime"])
    sonuc = [dict(k, baslangic=None, bitis=None, skor=None) for k in kelimeler]
    pos = 0
    for w in hiz:
        a, b = pos, pos + len(w.word)
        pos = b
        # yalnız noktalama olan parçalar sessizliği yutar; zamana katma
        if not w.word.strip() or not w.word.strip(NOKTALAMA + " "):
            continue
        for i, (s, e) in enumerate(sinirlar):
            if s < b and a < e:
                r = sonuc[i]
                r["baslangic"] = w.start if r["baslangic"] is None else min(r["baslangic"], w.start)
                r["bitis"] = w.end if r["bitis"] is None else max(r["bitis"], w.end)
                r["skor"] = float(w.probability) if r["skor"] is None else min(r["skor"], float(w.probability))
    return sonuc


# ---------------------------------------------------------------- wav2vec2 (WhisperX)
TR_HIZALAMA = "mpoyraz/wav2vec2-xls-r-300m-cv7-turkish"


def hf_erisilebilir():
    try:
        import requests
        r = requests.head(f"https://huggingface.co/api/models/{TR_HIZALAMA}", timeout=6, allow_redirects=True)
        return r.status_code == 200
    except Exception:
        return False


def wav2vec2_yukle(model_yolu):
    if not (model_yolu and os.path.isdir(model_yolu)) and not hf_erisilebilir():
        # ağ yoksa yalnız önbellekten dene; yeniden deneme döngüsüne girme
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["TRANSFORMERS_OFFLINE"] = "1"
    import whisperx
    bilgi("Türkçe hizalama modeli yükleniyor (WhisperX wav2vec2)...")
    return whisperx.load_align_model(language_code="tr", device="cpu", model_name=model_yolu)


def wav2vec2_pencere_hizala(paket, ses_parca, kelimeler):
    import whisperx
    model, meta = paket
    # Türkçe küçük harf (İ->i, I->ı) karakter sayısını korur; kelime sırası aynı kalır
    metin = " ".join(tr_kucuk(k["kelime"]) for k in kelimeler)
    sure = len(ses_parca) / SR
    r = whisperx.align([{"text": metin, "start": 0.0, "end": sure}], model, meta, ses_parca,
                       "cpu", return_char_alignments=False)
    ws = r.get("word_segments", [])
    sonuc = [dict(k, baslangic=None, bitis=None, skor=None) for k in kelimeler]
    if len(ws) == len(kelimeler):
        for r_, w in zip(sonuc, ws):
            r_["baslangic"], r_["bitis"], r_["skor"] = w.get("start"), w.get("end"), w.get("score")
    else:  # sıralı metin eşlemesi
        j = 0
        for w in ws:
            while j < len(kelimeler) and sade(kelimeler[j]["kelime"]) != sade(w["word"]):
                j += 1
            if j < len(kelimeler):
                sonuc[j]["baslangic"], sonuc[j]["bitis"], sonuc[j]["skor"] = w.get("start"), w.get("end"), w.get("score")
                j += 1
    return sonuc


# ---------------------------------------------------------------- pencereler
def bosluklari_doldur(kelimeler, sure):
    """Zamanı olmayan kelimelere (sayı, simge) komşularından zaman ver."""
    n = len(kelimeler)
    for i, k in enumerate(kelimeler):
        if k.get("baslangic") is None or k.get("bitis") is None:
            onceki = next((kelimeler[j]["bitis"] for j in range(i - 1, -1, -1)
                           if kelimeler[j].get("bitis") is not None), 0.0)
            sonraki_j = next((j for j in range(i + 1, n) if kelimeler[j].get("baslangic") is not None), None)
            sonraki = kelimeler[sonraki_j]["baslangic"] if sonraki_j is not None else min(sure, onceki + 0.6)
            eksik = (sonraki_j if sonraki_j is not None else n) - i
            adim = max(0.0, sonraki - onceki) / max(1, eksik)
            k["baslangic"] = round(onceki, 3)
            k["bitis"] = round(onceki + adim, 3)
            k["tahmini"] = True
    # sıra düzeltmesi
    for i, k in enumerate(kelimeler):
        if i and k["baslangic"] < kelimeler[i - 1]["bitis"] - 0.02:
            k["baslangic"] = kelimeler[i - 1]["bitis"]
        if k["bitis"] < k["baslangic"] + 0.05:
            k["bitis"] = k["baslangic"] + 0.05
    return kelimeler


def konusma_bolgeleri(ses):
    """Silero VAD (faster-whisper içinde gelir, internet istemez) ile konuşma aralıkları (sn)."""
    try:
        from faster_whisper.vad import get_speech_timestamps, VadOptions
        b = get_speech_timestamps(ses, VadOptions(threshold=0.4, min_silence_duration_ms=250, speech_pad_ms=60))
        return [(x["start"] / SR, x["end"] / SR) for x in b]
    except Exception:
        return None


def uzunlari_duzelt(kelimeler, bolgeler):
    """Sessizliği yutan kelimeleri kısaltır, sınırları konuşma bölgelerine oturtur."""
    import numpy as np
    sureler = [k["bitis"] - k["baslangic"] for k in kelimeler if not k.get("tahmini")]
    medyan = min(0.7, float(np.median(sureler))) if sureler else 0.4
    azami = max(0.8, medyan * 2.5)

    def bolge_icinde(t):
        return any(a - 0.05 <= t <= b + 0.05 for a, b in bolgeler)

    for i, k in enumerate(kelimeler):
        if bolgeler:
            # başlangıç sessizlikteyse bir sonraki konuşma başlangıcına, bitiş sessizlikteyse önceki konuşma sonuna çek
            if not bolge_icinde(k["baslangic"]):
                sonraki = [a for a, b in bolgeler if a > k["baslangic"]]
                if sonraki and sonraki[0] < k["bitis"]:
                    k["baslangic"] = sonraki[0]
            if not bolge_icinde(k["bitis"]):
                onceki = [b for a, b in bolgeler if b < k["bitis"]]
                if onceki and onceki[-1] > k["baslangic"]:
                    k["bitis"] = onceki[-1]
        if k["bitis"] - k["baslangic"] > azami:
            cumle_sonu = bool(CUMLE_SONU.search(k["kelime"]) or ARA_DURAK.search(k["kelime"]))
            once_cumle = i == 0 or bool(CUMLE_SONU.search(kelimeler[i - 1]["kelime"]))
            if once_cumle and not cumle_sonu:
                k["baslangic"] = k["bitis"] - azami
            else:
                k["bitis"] = k["baslangic"] + azami
    return kelimeler


def kaba_zamanlar(metin_kelimeleri, dokum):
    """Metin kelimelerini döküm kelimeleriyle eşleştirip kaba zaman verir (uzun sesler için)."""
    import difflib
    a = [sade(k["kelime"]) for k in metin_kelimeleri]
    b = [sade(k["kelime"]) for k in dokum]
    kopya = [dict(k, baslangic=None, bitis=None) for k in metin_kelimeleri]
    for blok in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for t in range(blok.size):
            kopya[blok.a + t]["baslangic"] = dokum[blok.b + t]["baslangic"]
            kopya[blok.a + t]["bitis"] = dokum[blok.b + t]["bitis"]
    eslesen = sum(1 for k in kopya if k["baslangic"] is not None)
    return kopya, eslesen


def pencerelere_bol(kaba, sure, azami=28.0):
    """Kelimeleri ≤azami sn'lik pencerelere böler; tercihen cümle sonlarından keser."""
    pencereler, bas = [], 0
    while bas < len(kaba):
        p_bas = max(0.0, kaba[bas]["baslangic"] - 0.4)
        son, iyi = bas, None
        for j in range(bas, len(kaba)):
            if kaba[j]["bitis"] + 0.5 - p_bas > azami:
                break
            son = j
            if CUMLE_SONU.search(kaba[j]["kelime"]) or ARA_DURAK.search(kaba[j]["kelime"]):
                iyi = j
        kes = son if son == len(kaba) - 1 else (iyi if iyi is not None and iyi > bas else son)
        p_son = min(sure, kaba[kes]["bitis"] + 0.6)
        if kes + 1 < len(kaba):
            p_son = min(p_son, max(kaba[kes + 1]["baslangic"], kaba[kes]["bitis"]) + 0.2)
        pencereler.append((bas, kes, p_bas, p_son))
        bas = kes + 1
    return pencereler


def hizala(ses, kelimeler, motor, whisper_modeli, hizalama_modeli):
    sure = len(ses) / SR
    if sure <= 29.5:
        pencereler = [(0, len(kelimeler) - 1, 0.0, sure)]
    else:
        bilgi(f"Ses {sure:.0f} sn; önce kaba zamanlama için döküm yapılıyor...")
        dokum, _ = whisper_dokum(ses, whisper_modeli)
        kaba, eslesen = kaba_zamanlar(kelimeler, dokum)
        bilgi(f"Metin ile döküm eşleşmesi: {eslesen}/{len(kelimeler)} kelime")
        if eslesen < max(3, len(kelimeler) // 4):
            sys.exit("Metin bu sese uymuyor gibi (çok az kelime eşleşti). Doğru dosyalar mı?")
        kaba = bosluklari_doldur(kaba, sure)
        pencereler = pencerelere_bol(kaba, sure)

    paket, kullanilan = None, motor
    if motor in ("otomatik", "wav2vec2"):
        try:
            paket = wav2vec2_yukle(hizalama_modeli)
            kullanilan = "wav2vec2"
        except Exception as e:
            if motor == "wav2vec2":
                sys.exit(f"Türkçe hizalama modeli yüklenemedi: {str(e)[:300]}")
            bilgi("Not: Türkçe wav2vec2 modeli yüklenemedi (internet/Hugging Face erişimi yok olabilir). "
                  "Yerel Whisper ile hizalanıyor.")
            kullanilan = "whisper"
    if kullanilan == "whisper":
        model = whisper_yukle(whisper_modeli)

    sonuc = []
    for (i, j, p_bas, p_son) in pencereler:
        parca = ses[int(p_bas * SR):int(p_son * SR)]
        grup = kelimeler[i:j + 1]
        if kullanilan == "wav2vec2":
            h = wav2vec2_pencere_hizala(paket, parca, grup)
        else:
            h = whisper_pencere_hizala(model, parca, grup)
        for k in h:
            if k["baslangic"] is not None:
                k["baslangic"] = round(float(k["baslangic"]) + p_bas, 3)
                k["bitis"] = round(float(k["bitis"]) + p_bas, 3)
        sonuc.extend(h)
    sonuc = bosluklari_doldur(sonuc, sure)
    return uzunlari_duzelt(sonuc, konusma_bolgeleri(ses)), kullanilan


# ---------------------------------------------------------------- altyazı blokları
def satirlara_bol(kelimeler, satir_kar, satir_say):
    metin = " ".join(kelimeler)
    if len(metin) <= satir_kar or satir_say == 1:
        return [metin]
    if satir_say == 2:
        en_iyi = None
        for i in range(1, len(kelimeler)):
            a, b = " ".join(kelimeler[:i]), " ".join(kelimeler[i:])
            if len(a) <= satir_kar and len(b) <= satir_kar:
                fark = abs(len(a) - len(b))
                if en_iyi is None or fark < en_iyi[0]:
                    en_iyi = (fark, [a, b])
        return en_iyi[1] if en_iyi else None
    satirlar, cur = [], ""
    for k in kelimeler:
        if cur and len(cur) + 1 + len(k) > satir_kar:
            satirlar.append(cur)
            cur = k
        else:
            cur = (cur + " " + k).strip()
    satirlar.append(cur)
    return satirlar if len(satirlar) <= satir_say else None


def bloklara_bol(kelimeler, satir_kar=32, satir_say=2, azami_sure=6.0, durak=0.7):
    bloklar, cur = [], []

    def kapat():
        if cur:
            bloklar.append(list(cur))
            cur.clear()

    for i, k in enumerate(kelimeler):
        if cur:
            aday = [w["kelime"] for w in cur] + [k["kelime"]]
            sigmaz = satirlara_bol(aday, satir_kar, satir_say) is None
            uzun = k["bitis"] - cur[0]["baslangic"] > azami_sure
            bosluk = k["baslangic"] - cur[-1]["bitis"] > durak
            if sigmaz or uzun or bosluk:
                kapat()
        cur.append(k)
        dolu = len(" ".join(w["kelime"] for w in cur)) / float(satir_kar * satir_say)
        if k.get("zorunlu_kes") or CUMLE_SONU.search(k["kelime"]) or (ARA_DURAK.search(k["kelime"]) and dolu > 0.55):
            kapat()
    kapat()

    sonuc = []
    for n, b in enumerate(bloklar):
        bas = b[0]["baslangic"]
        son = b[-1]["bitis"] + 0.15
        if n + 1 < len(bloklar):
            son = min(son, bloklar[n + 1][0]["baslangic"] - 0.04)
            if son - bas < 0.7:
                son = min(bas + 0.7, bloklar[n + 1][0]["baslangic"] - 0.04)
        else:
            son = max(son, bas + 0.7)
        sonuc.append({"baslangic": round(bas, 3), "bitis": round(max(son, bas + 0.3), 3),
                      "satirlar": satirlara_bol([w["kelime"] for w in b], satir_kar, satir_say)
                      or [" ".join(w["kelime"] for w in b)]})
    return sonuc


def zk_srt(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def zk_ass(t):
    cs = int(round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def srt_yaz(bloklar, yol, buyuk):
    with open(yol, "w", encoding="utf-8") as f:
        for n, b in enumerate(bloklar, 1):
            satirlar = [tr_buyuk(s) if buyuk else s for s in b["satirlar"]]
            f.write(f"{n}\n{zk_srt(b['baslangic'])} --> {zk_srt(b['bitis'])}\n" + "\n".join(satirlar) + "\n\n")


def video_boyutu(yol):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height", "-of", "csv=p=0", yol], capture_output=True, text=True)
    try:
        w, h = out.stdout.strip().split(",")[:2]
        return int(w), int(h)
    except Exception:
        return None


def ass_yaz(bloklar, yol, gen, yuk, font, buyuk, punto=None):
    dikey = yuk > gen
    punto = punto or int(yuk * (0.040 if dikey else 0.055))
    alt = int(yuk * (0.22 if dikey else 0.08))   # 9:16'da platform düğmelerinin üstünde kalsın
    yan = int(gen * 0.08)
    kenar = max(2, int(punto * 0.08))
    with open(yol, "w", encoding="utf-8-sig") as f:
        f.write("[Script Info]\nScriptType: v4.00+\nWrapStyle: 2\nScaledBorderAndShadow: yes\n"
                f"PlayResX: {gen}\nPlayResY: {yuk}\n\n[V4+ Styles]\n"
                "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
                "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
                "Alignment, MarginL, MarginR, MarginV, Encoding\n"
                f"Style: Alt,{font},{punto},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,"
                f"{kenar},{max(1, kenar // 2)},2,{yan},{yan},{alt},162\n\n[Events]\n"
                "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        for b in bloklar:
            satirlar = [tr_buyuk(s) if buyuk else s for s in b["satirlar"]]
            metin = r"\N".join(s.replace("{", "(").replace("}", ")") for s in satirlar)
            f.write(f"Dialogue: 0,{zk_ass(b['baslangic'])},{zk_ass(b['bitis'])},Alt,,0,0,0,,{metin}\n")


def gom(video, ass_yolu, cikti_yolu):
    klasor = os.path.dirname(os.path.abspath(ass_yolu))
    cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", os.path.abspath(video),
           "-vf", f"ass={os.path.basename(ass_yolu)}", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
           "-pix_fmt", "yuv420p", "-c:a", "copy", os.path.abspath(cikti_yolu)]
    r = subprocess.run(cmd, cwd=klasor, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        sys.exit("Altyazı gömülemedi (ffmpeg): " + r.stderr[-600:])


# ---------------------------------------------------------------- ana
def main():
    p = argparse.ArgumentParser(description="Onaylı Türkçe metni sese oturtup altyazı üretir.")
    p.add_argument("girdi", help="Seslendirme ya da video dosyası")
    p.add_argument("--metin", help="Onaylı senaryo metni (.txt, UTF-8). Verilmezse ses yazıya dökülür.")
    p.add_argument("--cikti", default=None, help="Çıktı klasörü (varsayılan: girdinin yanı değil, ./altyazi_cikti)")
    p.add_argument("--ad", default=None, help="Çıktı dosya adı (uzantısız)")
    p.add_argument("--satir-karakter", type=int, default=32, help="Satır başına en çok karakter (9:16 için 32)")
    p.add_argument("--satir-sayisi", type=int, default=2, help="Altyazı başına en çok satır")
    p.add_argument("--motor", choices=["otomatik", "wav2vec2", "whisper"], default="otomatik")
    p.add_argument("--whisper-modeli", default="medium", help="Yerel Whisper modeli: small, medium, large-v3-turbo")
    p.add_argument("--hizalama-modeli", default=None, help="Türkçe wav2vec2 modelinin yerel klasörü (isteğe bağlı)")
    p.add_argument("--gom", action="store_true", help="Altyazıyı videoya göm (girdi video olmalı)")
    p.add_argument("--buyuk-harf", action="store_true", help="Altyazıyı Türkçe kurala göre BÜYÜK harf yaz (i->İ)")
    p.add_argument("--font", default="Arial", help="Gömme fontu (ğ, ş, İ, ı içermeli)")
    p.add_argument("--punto", type=int, default=None, help="Gömme yazı boyutu (piksel)")
    a = p.parse_args()

    if not os.path.isfile(a.girdi):
        sys.exit(f"Dosya bulunamadı: {a.girdi}")
    ad = a.ad or os.path.splitext(os.path.basename(a.girdi))[0]
    cikti = a.cikti or os.path.join(os.getcwd(), "altyazi_cikti")
    os.makedirs(cikti, exist_ok=True)

    ses = sesi_yukle(a.girdi)
    sure = len(ses) / SR
    bilgi(f"Girdi: {os.path.basename(a.girdi)} ({sure:.1f} sn)")

    if a.metin:
        kelimeler = metni_oku(a.metin)
        if not kelimeler:
            sys.exit("Metin dosyası boş.")
        hizali, motor = hizala(ses, kelimeler, a.motor, a.whisper_modeli, a.hizalama_modeli)
        kaynak = "onayli_metin"
    else:
        dokum, duz = whisper_dokum(ses, a.whisper_modeli)
        with open(os.path.join(cikti, ad + ".dokum.txt"), "w", encoding="utf-8") as f:
            f.write(duz + "\n")
        if not dokum:
            sys.exit("Seste konuşma bulunamadı.")
        for k in dokum:
            k["zorunlu_kes"] = False
        dokum[-1]["zorunlu_kes"] = True
        if a.motor == "whisper":
            hizali, motor = uzunlari_duzelt(bosluklari_doldur(dokum, sure), konusma_bolgeleri(ses)), "whisper"
        else:
            hizali, motor = hizala(ses, dokum, a.motor, a.whisper_modeli, a.hizalama_modeli)
        kaynak = "dokum (kontrol edin!)"

    bloklar = bloklara_bol(hizali, a.satir_karakter, a.satir_sayisi)
    srt_yolu = os.path.join(cikti, ad + ".srt")
    srt_yaz(bloklar, srt_yolu, a.buyuk_harf)
    json_yolu = os.path.join(cikti, ad + ".kelimeler.json")
    with open(json_yolu, "w", encoding="utf-8") as f:
        json.dump({"kaynak": kaynak, "motor": motor, "sure": round(sure, 3),
                   "kelimeler": [{"kelime": k["kelime"], "baslangic": k["baslangic"], "bitis": k["bitis"],
                                  "skor": None if k.get("skor") is None else round(float(k["skor"]), 3),
                                  **({"tahmini": True} if k.get("tahmini") else {})} for k in hizali],
                   "altyazilar": bloklar}, f, ensure_ascii=False, indent=1)

    zayif = [k["kelime"] for k in hizali if k.get("tahmini")]
    bilgi(f"Hizalama motoru: {motor}. {len(hizali)} kelime, {len(bloklar)} altyazı.")
    if zayif:
        bilgi(f"Zamanı tahmin edilen kelimeler (kulakla kontrol edin): {', '.join(zayif[:15])}")
    bilgi(f"SRT : {srt_yolu}\nJSON: {json_yolu}")

    if a.gom:
        boyut = video_boyutu(a.girdi)
        if not boyut:
            sys.exit("Gömme için girdi video olmalı.")
        ass_yolu = os.path.join(cikti, ad + ".ass")
        ass_yaz(bloklar, ass_yolu, boyut[0], boyut[1], a.font, a.buyuk_harf, a.punto)
        video_cikti = os.path.join(cikti, ad + "_altyazili.mp4")
        bilgi("Altyazı videoya gömülüyor...")
        gom(a.girdi, ass_yolu, video_cikti)
        bilgi(f"Video: {video_cikti}")


if __name__ == "__main__":
    main()
