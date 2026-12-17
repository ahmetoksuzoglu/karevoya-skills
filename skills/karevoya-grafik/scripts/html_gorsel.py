# -*- coding: utf-8 -*-
"""HTML/CSS şablonunu tam ölçüde PNG'ye çevirir (birden çok ölçü tek seferde).

Kullanım:
  python html_gorsel.py --sablon sablon.html --veri veri.json --tokens brand/tokens.json \
      --olcu instagram-dikey --olcu story --olcu 1080x1080 --cikti teslim/ --ad gozleme-gunu --kontrol

  --sablon   HTML şablonu. İçinde {{alan}} (yazı) ve {{{alan}}} (ham HTML) yer tutucuları.
             Tokenlar CSS değişkeni olarak gelir: var(--renk-ana), var(--font-baslik) ...
             Her ölçüde ayrıca --w, --h (px) ve <html data-olcu="1080x1350"> verilir.
  --veri     JSON. Eksik alan görünür "[GEREKLİ: alan]" olur, asla uydurulmaz.
             Görsel yolları (foto.jpg) veri.json'un klasörüne göre çözülür.
  --tokens   marka tokens.json
  --olcu     birden çok verilebilir: 1080x1350 ya da hazır ad (bkz. --olculer)
  --olcek    piksel yoğunluğu (varsayılan 1 = tam ölçü)
  --bicim    png (varsayılan) ya da jpg
  --kontrol  ayrıca: yazı arkası kontrast (WCAG), taşma, üst üste binen yazı,
             font yedeğe düştü mü (Türkçe harf), font ailesi sayısı, story güvenli alanı;
             _kontrol/ klasörüne 200 px küçük görsel ve göz kısma (bulanık gri) görseli.
  --tema-yaz theme.css   tokens.json'dan theme.css yazar ve çıkar.

Çıkış kodu: 0 = sorun yok, 1 = --kontrol sorun buldu, 2 = kullanım hatası.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _ortak import (HAZIR_OLCULER, buyuk_yazi_mi, css_renk_rgb, esik,  # noqa: E402
                    base_ekle, gecici_klasor, hata, head_ekle, json_oku, klasor_sil,
                    lang_tr_var_mi, olcu_coz, sablonu_doldur, tarayici_ac,
                    tema_css, tokenlari_duzlestir)

YAZI_GIZLE_CSS = ("<style id='kv-gizle'>*,html body .yer-tutucu{color:transparent!important;"
                  "text-shadow:none!important;-webkit-text-stroke:0!important;"
                  "text-decoration-color:transparent!important}</style>")

TOPLA_JS = r"""
() => {
  const W = innerWidth, H = innerHeight;
  const kutular = [], tasanlar = [];
  let i = 0;
  for (const el of document.body.querySelectorAll('*')) {
    if (['SCRIPT','STYLE','NOSCRIPT','TEMPLATE'].includes(el.tagName)) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r0 = el.getBoundingClientRect();
    if (cs.display !== 'inline' && el.clientWidth > 0 && cs.overflow !== 'visible' &&
        (el.scrollWidth > el.clientWidth + 2 || el.scrollHeight > el.clientHeight + 2)) {
      tasanlar.push({etiket: el.tagName.toLowerCase(), sinif: String(el.className||''),
                     neden: 'içerik kutusuna sığmıyor (kesiliyor)'});
    }
    const metinler = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim());
    if (!metinler.length) continue;
    let satirlar = [];
    for (const t of metinler) {
      const rg = document.createRange(); rg.selectNodeContents(t);
      for (const r of rg.getClientRects()) if (r.width > 0 && r.height > 0)
        satirlar.push([r.left, r.top, r.right, r.bottom]);
    }
    if (cs.overflow !== 'visible' && cs.display !== 'inline') {   // kırpılan kısmı ölçme
      satirlar = satirlar.map(s => [Math.max(s[0], r0.left), Math.max(s[1], r0.top),
                                    Math.min(s[2], r0.right), Math.min(s[3], r0.bottom)])
                         .filter(s => s[2] > s[0] && s[3] > s[1]);
    }
    if (!satirlar.length) continue;
    let op = 1; for (let e = el; e; e = e.parentElement) op *= parseFloat(getComputedStyle(e).opacity);
    const k = [Math.min(...satirlar.map(s=>s[0])), Math.min(...satirlar.map(s=>s[1])),
               Math.max(...satirlar.map(s=>s[2])), Math.max(...satirlar.map(s=>s[3]))];
    if (cs.display !== 'inline' && r0.width > 0 &&
        (k[2] > r0.right + 2 || k[0] < r0.left - 2 ||
         k[3] > r0.bottom + Math.max(4, 0.35 * parseFloat(cs.fontSize)))) {
      tasanlar.push({etiket: el.tagName.toLowerCase(), sinif: String(el.className||''),
                     neden: 'yazı kendi kutusundan taşıyor'});
    }
    el.setAttribute('data-kv-m', String(i));
    kutular.push({i, etiket: el.tagName.toLowerCase(), sinif: String(el.className||''),
      metin: metinler.map(t => t.textContent).join(' ').replace(/\s+/g,' ').trim().slice(0, 50),
      kutu: k, satirlar, renk: cs.color, boyut: parseFloat(cs.fontSize),
      kalinlik: cs.fontWeight, aile: cs.fontFamily, golge: cs.textShadow !== 'none', opaklik: op});
    i++;
  }
  const imgs = [...document.images].map(im => ({src: im.currentSrc.slice(-60), yuklendi: im.complete && im.naturalWidth > 0,
      dogal: [im.naturalWidth, im.naturalHeight], ekranda: [im.getBoundingClientRect().width, im.getBoundingClientRect().height]}));
  const bs = getComputedStyle(document.body), br = document.body.getBoundingClientRect();
  const icerik = [br.left + parseFloat(bs.paddingLeft), br.top + parseFloat(bs.paddingTop),
                  br.right - parseFloat(bs.paddingRight), br.bottom - parseFloat(bs.paddingBottom)];
  return {W, H, kutular, tasanlar, imgs, icerik, lang: document.documentElement.lang};
}
"""


def html_hazirla(sablon_yolu, veri_yolu=None, tokens_yolu=None, ekstra_css=""):
    """Şablonu doldurur. Döner: (html, eksik_alanlar, uyarilar)."""
    sablon_yolu = Path(sablon_yolu).resolve()
    try:
        belge = sablon_yolu.read_text(encoding="utf-8")
    except FileNotFoundError:
        hata(f"Şablon bulunamadı: {sablon_yolu}")
    uyarilar = []
    if not lang_tr_var_mi(belge):
        uyarilar.append('Şablonda <html lang="tr"> yok: büyük harfe çevirmede i→İ hatalı olabilir '
                        '(text-transform: uppercase "SIPARIŞ" yazar). Ekle.')
    veri, veri_klasoru = {}, None
    if veri_yolu:
        veri = json_oku(veri_yolu)
        veri_klasoru = str(Path(veri_yolu).resolve().parent)
    belge, eksikler = sablonu_doldur(belge, veri, veri_klasoru)
    css = ""
    if tokens_yolu:
        degiskenler = tokenlari_duzlestir(json_oku(tokens_yolu))
        css += ":root{" + "".join(f"{k}:{v};" for k, v in degiskenler.items()) + "}"
    css += (".yer-tutucu{background:#FFE600!important;color:#000!important;"
            "outline:3px dashed #E00!important;font-family:Arial,sans-serif!important;"
            "font-size:max(14px,.6em)!important;padding:0 .2em!important}")
    css += ekstra_css
    base = f'<base href="{sablon_yolu.parent.as_uri()}/">'
    belge = base_ekle(belge, base + f"<style id='kv-tokenlar'>{css}</style>")
    return belge, eksikler, uyarilar


def sayfaya_yukle(page, belge, gecici, ad="sayfa"):
    """Geçici dosyaya yazar, açar, font ve görsellerin yüklenmesini bekler."""
    yol = Path(gecici) / f"{ad}.html"
    yol.write_text(belge, encoding="utf-8")
    page.goto(yol.as_uri(), wait_until="load")
    page.evaluate("document.fonts.ready.then(() => true)")
    page.evaluate("""Promise.all([...document.images].map(im => im.complete ? 1 :
        new Promise(r => { im.onload = im.onerror = r; })))""")
    page.wait_for_timeout(250)


KALINLIK_KELIMELERI = ("semibold", "semilight", "demibold", "extrabold", "ultrabold", "bold", "light",
                       "extralight", "thin", "black", "heavy", "medium", "regular", "italic", "condensed")


def aile_adi(ad):
    """'Segoe UI Semibold' -> 'Segoe UI' (kalınlık adı ayrı aile sayılmasın)."""
    parcalar = ad.split()
    while len(parcalar) > 1 and parcalar[-1].lower() in KALINLIK_KELIMELERI:
        parcalar.pop()
    return " ".join(parcalar)


def fontlari_incele(page, kutular):
    """CDP ile her yazı öğesinde gerçekten kullanılan fontu bulur."""
    sorunlar, uyarilar, aileler = [], [], set()
    try:
        cdp = page.context.new_cdp_session(page)
        cdp.send("DOM.enable")
        cdp.send("CSS.enable")
        kok = cdp.send("DOM.getDocument", {"depth": -1})["root"]["nodeId"]
        dugumler = cdp.send("DOM.querySelectorAll", {"nodeId": kok, "selector": "[data-kv-m]"})["nodeIds"]
    except Exception as e:
        return [], [f"Font incelemesi yapılamadı: {e}"], set()
    istek_eksik = {}
    for dugum, k in zip(dugumler, kutular):
        try:
            fontlar = cdp.send("CSS.getPlatformFontsForNode", {"nodeId": dugum})["fonts"]
        except Exception:
            continue
        if not fontlar:
            continue
        for f in fontlar:
            aileler.add(aile_adi(f["familyName"]))
        istenen = k["aile"].split(",")[0].strip().strip("'\"")
        ozel = any(f.get("isCustomFont") for f in fontlar)
        if not ozel and not any(istenen.lower() in f["familyName"].lower() or
                                f["familyName"].lower() in istenen.lower() for f in fontlar):
            istek_eksik.setdefault(istenen, set()).add(fontlar[0]["familyName"])
        if len(fontlar) > 1:
            ana = max(fontlar, key=lambda f: f["glyphCount"])
            yedek = [f"{f['familyName']} ({f['glyphCount']} harf)" for f in fontlar if f is not ana]
            sorunlar.append(f"'{k['metin']}' içinde bazı harfler yedek fontla çizildi: {', '.join(yedek)} "
                            f"(ana font {ana['familyName']}). Türkçe harf eksik olabilir; fontu değiştir.")
    for istenen, kullanilan in istek_eksik.items():
        uyarilar.append(f"İstenen font '{istenen}' yüklü değil; yerine {', '.join(sorted(kullanilan))} kullanıldı. "
                        "Fontu brand/fonts/ içine koyup @font-face ile bağla.")
    return sorunlar, uyarilar, aileler


def kontrol_et(page, belge, gecici, W, H, olcek, ad, kontrol_klasoru, ana_png):
    """Kontrol raporu: (sorunlar, uyarilar, ayrinti)."""
    from PIL import Image, ImageFilter, ImageOps
    import io
    from kontrast_kontrol import bolge_olc

    veri = page.evaluate(TOPLA_JS)
    sorunlar, uyarilar = [], []

    # 1) Fontlar
    s, u, aileler = fontlari_incele(page, veri["kutular"])
    sorunlar += s
    uyarilar += u
    if len(aileler) > 2:
        uyarilar.append(f"{len(aileler)} font ailesi kullanılmış ({', '.join(sorted(aileler))}); en fazla 2 olsun.")

    # 2) Taşma ve tuval dışı
    for t in veri["tasanlar"]:
        sorunlar.append(f"Taşma: <{t['etiket']} class='{t['sinif']}'> {t['neden']}.")
    for k in veri["kutular"]:
        x0, y0, x1, y1 = k["kutu"]
        if x0 < -1 or y0 < -1 or x1 > W + 1 or y1 > H + 1:
            sorunlar.append(f"'{k['metin']}' tuvalin dışına çıkıyor.")
        elif "yer-tutucu" not in k["sinif"]:
            ic = veri["icerik"]
            if x0 < ic[0] - 2 or y0 < ic[1] - 2 or x1 > ic[2] + 2 or y1 > ic[3] + 2:
                uyarilar.append(f"'{k['metin']}' kenar boşluğuna taşıyor (body padding dışında).")
        if k["opaklik"] < 1 or (css_renk_rgb(k["renk"])[1] < 1):
            uyarilar.append(f"'{k['metin']}' yarı saydam; kontrast ölçümü yaklaşık.")

    # 3) Üst üste binen yazılar
    ks = veri["kutular"]
    for a_i in range(len(ks)):
        for b_i in range(a_i + 1, len(ks)):
            for sa in ks[a_i]["satirlar"]:
                for sb in ks[b_i]["satirlar"]:
                    ix = min(sa[2], sb[2]) - max(sa[0], sb[0])
                    iy = min(sa[3], sb[3]) - max(sa[1], sb[1])
                    if ix > 2 and iy > 2:
                        kucuk = min((sa[2]-sa[0])*(sa[3]-sa[1]), (sb[2]-sb[0])*(sb[3]-sb[1]))
                        if kucuk and ix * iy / kucuk > 0.15:
                            sorunlar.append(f"Yazılar üst üste biniyor: '{ks[a_i]['metin']}' ve '{ks[b_i]['metin']}'.")
                            break
                else:
                    continue
                break

    # 4) Story / dikey video güvenli alanı (yaklaşık: üst 250, alt 340 px, 1080x1920 için)
    if abs(W / H - 9 / 16) < 0.01:
        ust, alt = 250 * H / 1920, 340 * H / 1920
        for k in ks:
            if k["kutu"][1] < ust or k["kutu"][3] > H - alt:
                uyarilar.append(f"'{k['metin']}' story/reels güvenli alanının dışında olabilir "
                                "(üst ~250 px, alt ~340 px platform düğmeleri). Güncel ölçüyü kontrol et.")

    # 5) Görseller
    for im in veri["imgs"]:
        if not im["yuklendi"]:
            sorunlar.append(f"Görsel yüklenemedi: …{im['src']}")
        elif im["ekranda"][0] > 0 and im["dogal"][0] < im["ekranda"][0] * olcek * 0.95:
            uyarilar.append(f"Görsel büyütülmüş, bulanık görünebilir: …{im['src']} "
                            f"({im['dogal'][0]} px, ekranda {im['ekranda'][0]:.0f} px)")

    # 6) Kontrast: yazıyı gizle, arkasını ölç
    page.add_style_tag(content=YAZI_GIZLE_CSS.replace("<style id='kv-gizle'>", "").replace("</style>", ""))
    page.wait_for_timeout(100)
    zemin = Image.open(io.BytesIO(page.screenshot(type="png")))
    kontrast_tablosu = []
    for k in ks:
        rgb, alfa = css_renk_rgb(k["renk"])
        if rgb is None:
            continue
        olcum = bolge_olc(zemin, k["satirlar"], rgb, olcek)
        if not olcum:
            continue
        buyuk = buyuk_yazi_mi(k["boyut"], k["kalinlik"])
        gerekli = esik(buyuk)
        gecti = olcum["p5"] >= gerekli
        kontrast_tablosu.append({"metin": k["metin"], "oran_p5": round(olcum["p5"], 2),
                                 "en_kotu": round(olcum["en_kotu"], 2), "gereken": gerekli,
                                 "boyut_px": k["boyut"], "gecti": gecti, "golge": k["golge"]})
        if not gecti:
            ek = " (yazı gölgesi var; gölge ölçülmedi, gözle de bak)" if k["golge"] else ""
            sorunlar.append(f"Kontrast düşük: '{k['metin']}' {olcum['p5']:.2f}:1, gereken {gerekli}:1{ek}.")

    # 7) Eleştiri görselleri: 200 px küçük ve göz kısma
    kontrol_klasoru.mkdir(parents=True, exist_ok=True)
    ana = Image.open(ana_png).convert("RGB")
    kucuk = ana.copy()
    kucuk.thumbnail((200, 200 * ana.height // ana.width), Image.LANCZOS)
    kucuk.save(kontrol_klasoru / f"{ad}-200px.png")
    gri = ImageOps.grayscale(ana).filter(ImageFilter.GaussianBlur(max(3, ana.width // 90)))
    gri.save(kontrol_klasoru / f"{ad}-goz-kisma.png")

    ayrinti = {"olcu": f"{W}x{H}", "yazi_sayisi": len(ks), "font_aileleri": sorted(aileler),
               "kontrast": kontrast_tablosu, "sorunlar": sorunlar, "uyarilar": uyarilar}
    (kontrol_klasoru / f"{ad}-rapor.json").write_text(json.dumps(ayrinti, ensure_ascii=False, indent=2),
                                                     encoding="utf-8")
    return sorunlar, uyarilar, ayrinti


def main():
    ap = argparse.ArgumentParser(description="HTML şablonunu tam ölçüde PNG'ye çevirir")
    ap.add_argument("--sablon")
    ap.add_argument("--veri")
    ap.add_argument("--tokens")
    ap.add_argument("--olcu", action="append", help="1080x1350 ya da hazır ad; birden çok kez verilebilir")
    ap.add_argument("--cikti", default=".", help="çıktı klasörü")
    ap.add_argument("--ad", help="dosya adı başı (varsayılan: şablon adı)")
    ap.add_argument("--olcek", type=float, default=1.0)
    ap.add_argument("--bicim", choices=["png", "jpg"], default="png")
    ap.add_argument("--kontrol", action="store_true")
    ap.add_argument("--olculer", action="store_true", help="hazır ölçüleri listele")
    ap.add_argument("--tema-yaz", metavar="THEME_CSS", help="tokens.json'dan theme.css yaz")
    a = ap.parse_args()

    if a.olculer:
        print("Hazır ölçüler (teslimden önce platformun güncel ölçüsünü kontrol et):")
        for k, (w, h) in HAZIR_OLCULER.items():
            print(f"  {k:18} {w}x{h}")
        return
    if a.tema_yaz:
        if not a.tokens:
            hata("--tema-yaz için --tokens gerekli.")
        Path(a.tema_yaz).write_text(tema_css(json_oku(a.tokens)), encoding="utf-8")
        print(f"theme.css yazıldı: {a.tema_yaz}")
        return
    if not a.sablon or not a.olcu:
        ap.print_help()
        sys.exit(2)

    from playwright.sync_api import sync_playwright

    belge, eksikler, uyarilar = html_hazirla(a.sablon, a.veri, a.tokens)
    ad = a.ad or Path(a.sablon).stem
    cikti = Path(a.cikti)
    cikti.mkdir(parents=True, exist_ok=True)
    for u in uyarilar:
        print("UYARI:", u)
    if eksikler:
        print("SORUN: Doldurulmamış alanlar görünür yer tutucuyla basıldı (teslimden önce doldur): "
              + ", ".join(sorted(set(eksikler))))

    toplam_sorun = len(set(eksikler)) if a.kontrol else 0
    gecici = gecici_klasor()
    try:
        with sync_playwright() as pw:
            tarayici = tarayici_ac(pw)
            for olcu in a.olcu:
                W, H = olcu_coz(olcu)
                ek = (f"<style>:root{{--w:{W}px;--h:{H}px}}</style>"
                      f"<script>document.documentElement.dataset.olcu='{W}x{H}'</script>")
                sayfa_belge = head_ekle(belge, ek)
                page = tarayici.new_page(viewport={"width": W, "height": H}, device_scale_factor=a.olcek)
                sayfaya_yukle(page, sayfa_belge, gecici, f"{ad}-{W}x{H}")
                dosya = cikti / f"{ad}-{W}x{H}.{a.bicim}"
                if a.bicim == "jpg":
                    page.screenshot(path=str(dosya), type="jpeg", quality=92)
                else:
                    page.screenshot(path=str(dosya), type="png")
                print(f"Yazıldı: {dosya}  ({int(W * a.olcek)}x{int(H * a.olcek)} px)")
                if a.kontrol:
                    s, u, ayr = kontrol_et(page, sayfa_belge, gecici, W, H, a.olcek,
                                           f"{ad}-{W}x{H}", cikti / "_kontrol", dosya)
                    print(f"  Kontrol {W}x{H}: {len(ayr['kontrast'])} yazı ölçüldü, "
                          f"fontlar: {', '.join(ayr['font_aileleri']) or '-'}")
                    for satir in ayr["kontrast"]:
                        isaret = "GEÇTİ" if satir["gecti"] else "KALDI"
                        print(f"    {isaret:5} {satir['oran_p5']:5.2f}:1 / {satir['gereken']}  {satir['metin']}")
                    for x in s:
                        print("  SORUN:", x)
                    for x in u:
                        print("  UYARI:", x)
                    toplam_sorun += len(s)
                page.close()
            tarayici.close()
    finally:
        klasor_sil(gecici)

    if a.kontrol:
        print(f"\nKüçük görsel ve göz kısma görselleri: {cikti / '_kontrol'}")
        if toplam_sorun:
            print(f"SONUÇ: {toplam_sorun} sorun var. Düzeltmeden müşteriye gösterme.")
            sys.exit(1)
        print("SONUÇ: otomatik kontroller geçti. Şimdi gözle bak: 3 saniye, göz kısma, 200 px testi.")


if __name__ == "__main__":
    main()
