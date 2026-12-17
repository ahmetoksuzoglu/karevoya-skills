# Teslim kontrol listesi

İş akışının 9. adımı. Her video, ajans sahibine gösterilmeden önce bu listeden geçer. Claude Code'da proje klasörüne `teslim-kontrol.md` olarak kopyala ve işaretle; sohbette listeyi doldurulmuş olarak mesajda ver.

Neden liste: Müşterinin geri çevirdiği videoların çoğu yaratıcı nedenle değil, küçük hatalarla döner (yanlış logo, kesik altyazı, bozuk "ş", alçak ses, eksik ibare). Bu hatalar teslimden önce beş dakikada yakalanır.

```
TESLİM KONTROL: <Müşteri> / <Proje> / <dosya adı>     Kontrol eden: <ad>   Tarih: <GG.AA.YYYY>
```

## 1. Teknik
- [ ] Oran platforma uygun (9:16 / 4:5 / 1:1 / 16:9) ve kenarlarda siyah bant yok
- [ ] Çözünürlük doğru (en az 1080 px kısa kenar)
- [ ] Süre brifteki ve platformdaki sınır içinde (ör. TikTok reklam 9–15 sn önerilen; Shorts reklam < 60 sn; bumper ≤ 6 sn)
- [ ] MP4 (H.264), AAC stereo ses, sabit kare hızı, 30 fps ya da altı
- [ ] Dosya boyutu platform sınırının altında (TikTok 500 MB, LinkedIn 500 MB, Meta 4 GB)
- [ ] Dosya adı kurala uygun: `musteri_proje_platform_oran_sure_v01.mp4`
- [ ] Tüm sürümler (ana, kısa, diğer oranlar) aynı son onaylı kurgudan çıktı
- [ ] İlk ve son kare temiz (siyah kare, yarım geçiş, donma yok)

## 2. Altyazı ve ekrandaki yazılar
- [ ] Altyazı var ve konuşmayla eşzamanlı
- [ ] Türkçe karakterler doğru: ç ğ ı İ ö ş ü (özellikle büyük harfte "İ" ve "I")
- [ ] Yazım ve noktalama kontrol edildi; marka adı doğru yazılmış
- [ ] Satır başına en fazla ~32 karakter, en fazla 2 satır; telefonda okunur boyut
- [ ] Tüm yazılar güvenli alanın içinde (Meta: üst %14, alt %35, yan %6; çoklu platformda üst 270 px, alt 670 px, yan 180 px)
- [ ] Ekrandaki yazılar ekranda okunacak kadar kalıyor (kural: kelime başına ~0,3 sn, en az 1,5 sn)
- [ ] AI'nın ürettiği bozuk yazı, harf benzeri leke, anlamsız tabela yok
- [ ] SRT dosyası ayrıca hazır (YouTube, LinkedIn için)

## 3. Ses
- [ ] Tümleşik ses seviyesi **-14 LUFS** civarında (±1), gerçek tepe en fazla -1 dBTP (sosyal medya için)
- [ ] Konuşma müziğin üstünde rahat anlaşılıyor
- [ ] Türkçe telaffuz kullanıcı tarafından dinlendi (AI konuşmasında özellikle: yanlış vurgu, yutulan hece, yabancı aksan); dinlenecek saniyeler not edildi
- [ ] Marka ve ürün adları doğru okunuyor
- [ ] Müzik sonda yumuşak bitiyor (son ~0,8 sn kısılma); ani kesik yok
- [ ] Ses kapalıyken de video anlaşılıyor
- [ ] Müzik ve efekt lisans belgesi `izinler/` klasöründe

## 4. Marka
- [ ] Logo doğru sürüm, doğru renk, bozulmamış oran; marka profilindeki logo notlarına uygun
- [ ] Marka renkleri profildekiyle aynı
- [ ] Ton ve hitap (sen/siz) marka profiline uygun; kaçınılan kelime yok
- [ ] Ürün ya da marka ilk saniyelerde görünüyor; son kartta logo + CTA var
- [ ] CTA brifteki ile aynı ve tek (web adresi / hesap adı doğru)

## 5. Yasal ibareler ve etiketler
- [ ] Gerçekçi AI karakter varsa ekranda "yapay zekâ ile oluşturulmuş dijital karakter" ibaresi var ve okunur
- [ ] Kampanya, fiyat, indirim koşulları doğru ve okunur
- [ ] Influencer anlatımlıysa "Reklam" / "Tanıtım" ibaresi var
- [ ] Sektöre özel zorunlu ibareler var (marka profili "Yasal/sektörel kısıtlar")
- [ ] `hukuk-etik.md` §9 kontrol listesi tamamlandı
- [ ] Yükleme notu hazır: platformun AI beyan ayarı açılacak

## 6. AI kare kontrolü (AI ile üretilen planlar için)
Kare paftası çıkar (ya da videoyu yavaş oynat) ve şunlara bak:
- [ ] Yüz ve kimlik plan boyunca aynı; karakter başka birine dönüşmüyor
- [ ] Eller ve parmaklar doğal (fazla/eksik parmak yok)
- [ ] Kıyafet, saç, aksesuar planlar arasında tutarlı
- [ ] Karakter ters dönmüyor, yer değiştirmiyor; nesne el değiştirmiyor
- [ ] Nesne kaybolmuyor ya da çoğalmıyor; fazladan kişi yok
- [ ] Ürün şekli, rengi, etiketi gerçek ürünle aynı (değilse plan yeniden üretilir ya da gerçek çekim kullanılır)
- [ ] Gerçek bir kişiye, ünlüye ya da başka markaya benzeyen yüz, logo, ambalaj yok
- [ ] Stil plan boyunca aynı (çizgi film gerçekçiye kaymıyor)

## 7. Onay ve arşiv
- [ ] Harcama kaydı `maliyet-ve-onay.md` dosyasında güncel (onaylanan / harcanan)
- [ ] Ajans sahibi taslağı gördü; müşteriye gönderme kararı onun
- [ ] Müşteri revizyonları senaryo ve plan listesine işlendi (yalnızca değişen planlar yeniden üretildi)
- [ ] Müşteri tarafında onay veren kişinin yazılı onayı alındı
- [ ] Arşiv: son dosyalar `teslim/`, izinler ve lisanslar `izinler/`, istemler ve proje dosyaları proje klasöründe
