# Higgsfield araçları: modeller, hazır iş akışları, görsel, ses, tutarlılık, düzeltme, teslim

Seçenek tablosunu hazırlarken ve yöntem ararken oku. Parametreleri yine `models_explore` ile doğrula.

## 1. Video üretim modelleri

| İş | Seçim | Not |
|---|---|---|
| Karakter tutarlı sahne, 2D/anime, Türkçe diyalog | **Seedance 2.5** (`omni_reference`) | 30 görsel + 10 video + 10 ses referansı, 4–30 sn. Varsayılan: 480p, `bitrate_mode: high` (Örnek Dizi'da 2. bölümden itibaren hızlı/geniş planlar 720p, bkz. yapımın klip becerisi), 8–10 sn |
| Ucuz deneme | Seedance 2.5 Flash (480/720p) ya da Wan 3.0 | Son çıktı ana modelle |
| Sinema görüntüsü | **Cinema Studio 4.0** | Kamera gövdesi, lens, diyafram, ışık düzeni, renk paleti, dönem, tür, kurgu temposu |
| Tek, çok gerçekçi plan | Veo 3.1 | En çok 8 sn, yalnızca ilk kare |
| Uzun, ucuz, gerçekçi | Wan 3.0 / Prime | 30 sn, 10 referans; çizgi filmde stil kayabilir |
| Gerçekçi hareket, element ile karakter | Kling 4.0 | 30 sn, 7 element. **2D çizgi film/anime için önerme** (stili bozuyor) |
| Video düzenleme / klip uzatma | Gemini Omni Flash 1.2 (`edit`, `extend`), Seedance `video_edit`/`video_extension` | |
| Hareket aktarma | Genjutsu (`hf_mult_motion_control`), Kling 3.0 Motion Control | Dans, jest |
| Videodaki nesneyi değiştirme | Genjutsu replace | |
| Konuşan kafa, hazır ses kaydı | **Intone** | 1–2 karakter, dudak uyumlu |
| Eskizden video | Draw To Video | |

Seedance 2.5 az bilinen modlar: `end_image` (son kare sabit → kusursuz geçiş), `video_extension`, `video_edit`, `video_references` (iyi eski klibi referans ver).

## 2. Hazır iş akışları (`get_preset_instructions` ile yükle)

**Hikaye ve dizi**
- `/short-drama` — senaryo ya da fikirden tek kısa dizi bölümü (dikey/yatay), görünüm galerisi, plan, yüz, ses. Kendi dizisi olan işlerde ilk bakılacak yer.
- `/manga-engine` — manga/çizgi roman üretimi (ÜÇ HİLAL için).
- `/faceless-video` ve stilleri: `/faceless-hand-drawn`, `/faceless-pastel-flat-2d`, `/faceless-paper-diorama`, `/faceless-fairy-tale-myth`, `/faceless-whiteboard-doodle`, `/stickman-explainer`, `/vox-mixed-media` — anlatıcılı, yüz göstermeyen açıklama videoları (çocuk eğitim içeriği, belgesel tarzı YouTube).
- `/narration` — anlatım sesi.
- `/character-sheet` — karakter sayfası, dönüş, ifade sayfası.
- `/monsters` — yaratık, fantastik ırk, savaş canavarı (fantastik roman görselleri).

**Kurgu ve son işlem**
- `/video-montage` — bitmiş klipleri birleştirme, müzik değiştirme, konuşma altyazısı.
- `/video-editing`, `/editing-room` — zaman çizelgesinde kurgu, hareketli grafik.
- `/video-sound-design` — mevcut videoya efekt, foley, geçiş sesi (Epidemic Sound kütüphanesi ya da üretim), platform ses seviyesine mastering.
- `/video-redub` — aynı dilde yeni seslerle yeniden seslendirme; videonun müzik ve efektleri korunur.
- `/creator-dub` — kendi videonu başka dillere dudak uyumlu dublaj + altyazı + çevrilmiş başlık.
- `/higgsfield-enhance-video` — videoyu 1080p'ye yükseltip iyileştirme (Kling düzenlemesi üzerinden; 2D çizgi filmde önce tek klipte dene).
- `/captions` — kelime kelime senkron altyazı.
- `/thumbnail-generation` — YouTube/Instagram kapak.
- `/reel-effects`, `/layer-reveal-hf` — reels efektleri.
- `/angles` — tek çekimi çok kameralı kurguya çevirme.

**Renk ve ışık (videoyu yeniden üretmeden)**
- `/color-grade` — referans kareye ya da 20 film görünümüne göre renk eşitleme, LUT dışa aktarma. **Sahneler arası renk tutarlılığı için.**
- `/grade-hf` ve `-grade-hf` komutları: yalnızca renk değişir (Teal & Orange, Kodachrome, Desaturated, Warm Amber, Day-for-Night, Bleach Bypass ...).
- `/lighting-hf` ve `-hf` ışık komutları: Seedance video edit ile ışığı değiştirir; kişi, kadraj, hareket, dudak uyumu, ses korunur (Golden hour, Blue hour, Moonlight, Window light, Firelight, Rembrandt, Chiaroscuro, God rays ...).

**Marka, reklam, ürün**
- `/product-photoshoot` — ürün çekimi, packshot, yaşam tarzı, hero banner, carousel, statik reklam paketi.
- `/brand-asset-creation` — logo, kurumsal kimlik, marka kiti, brandbook, ambalaj, tabela, sosyal medya grafiği, afiş, sunum.
- `/ads-studio` — marka/ürün sayfasından reklam kreatifleri; `/drama-ads` mikro dizi reklamı.
- `/ugc-video` (inceleme, kutu açılışı, deneme, eğitim), `/ad-multiplier` (bir reklamı başka dil/kitle/ürüne).
- `/marketing-*`: rakip araştırmasından reklam, hook/başlık varyantları, reklam yerelleştirme, boyut uyarlama, kampanya verisi analizi.
- `/website-builder-flow` — web sitesi, açılış sayfası, tarayıcı oyunu; `/playable`, `/playable-ad`.

**3D ve masaüstü programları**
- `/3d-jutsu` — barındırılan 3D sahne kurma (kurması ücretsiz): mekan, dekor, kamera, ışık; aynı mekanın farklı açıları.
- `/photo-to-3d-model` — fotoğraftan dokulu 3D model (GLB).
- `/use-after-effects`, `/use-premiere`, `/use-photoshop`, `/use-illustrator`, `/use-blender`, `/use-davinci` (DaVinci Studio ister), `/use-video-editor` — kullanıcının bilgisayarındaki programlara bağlantı; After Effects komutları: `/2d-character`, `/illustration-animation`, `/logo-animation`, `/kinetic-typography`, `/lyrics-animation`, `/poster-animation`, `/paper-collage`, `/localization-motion`.

**Galeriler** (`get_presets`): Viral efektler, Genjutsu hareket hazırları ve **Genjutsu Styles** (kendi videonu hareketi koruyarak başka bir görünümde yeniden çizer), Katana düzenleme hazırları (~100 kurgu stili), Soul görsel stilleri, Shorts Studio (`/shorts`), Musical Cards.

## 3. Görsel modelleri

| İş | Model |
|---|---|
| Genel, varsayılan | GPT Image 2.6 (düşük kaliteyle dene, sonra yükselt; GIF/SVG çıktı verir) |
| Yeni çizgi/illüstrasyon karakter | Nano Banana 2 |
| Karakter sayfası, verilen görseli bozmadan düzenleme | Seedream 5.5 |
| Yazılı tasarım, afiş | Nano Banana Pro, Ideogram 4.6, GPT Image 2.6 |
| Logo, ikon, vektör | Recraft V4.1, Ideogram Vector |
| Gerçekçi yeni kişi / tutarlı sinema karakteri / mekan | Soul 2.0, Soul Cast, Soul Location |
| Sinematik kare | Cinema Studio Image 2.5, Soul Cinema |
| Ürün ve reklam görseli | Marketing Studio Product Shot, DTC Ads |
| Çok referanslı düzenleme | FLUX 3 Image (10), MiniMax H3 Image (16) |
| Genişletme, arka plan silme, büyütme | FLUX.2 Pro Outpaint, Image Background Remover, Bytedance/Topaz Upscale |
| Bilinmeyen | Auto (`image_auto`) |

## 4. Ses ve müzik

| İş | Araç |
|---|---|
| Türkçe seslendirme, çok karakterli diyalog | Eleven v4 (10 ses) ya da Seed Audio 1.5 |
| Ucuz kısa replik / ses örneği | Seed Audio 1.0 |
| Karakter sesi oluşturma / klonlama | `create_voice` → voice element (her üretimde aynı ses) |
| Müzik (sözlü/sözsüz, 10 dk'ya kadar) | ElevenLabs Music v2.5 |
| Ses efekti | `search_sound_effects` → `preview_sound_effect` → `download_sound_effect` |
| Müzik/konuşma ayırma | `separate_stems`, Seed Audio 1.5 `stem_separation` |
| Video çevirisi (Türkçe dahil 30 dil) | Seed Audio 1.5 `video_translation`, Audio Dubbing, Dubbing |

## 5. Tutarlılık altyapısı (her projenin başında bir kez)
- **Elements** (`elements_create`, `elements_search`, `elements_assign`): her ana karakter, mekan ve kritik nesne için öğe. Kling 4.0 doğrudan kullanır; diğer modellerde referans kaynağı.
- Karakter sayfası (`/character-sheet`), sabit karakter sesleri (`create_voice`), mekan açıları (`/3d-jutsu`).
- **Karakter kâğıdı kuralı (resmî Seedance 2.5 kılavuzu):** tam boy önden ve arkadan levhada yüz olmaz; yüz yalnız yakın 3/4 levhada, gülümseyen ve nötr iki halde. Her durum (temiz, ıslak, yırtık kıyafet) ayrı görsel. Yeni karakter görseli kabul edilmeden önce farklı poz ve ışıkta on kez üretilip tanınırlığı sınanır (ücretli, onayla). Yeni mekân için önden resim yerine boş mekânın yavaş kamera gezintisi. Ayrıntı: `karevoya-seedance-tr/references/kilitler-ve-teknikler.md`.
- Proje klasörü: `get_preferences` → `create_project` / `create_folder`; aynı işin her üretiminde aynı `folder_id`.

## 6. Düzeltme (yeniden üretmeden önce)

| Sorun | Araç |
|---|---|
| Titreme | Video Deflicker |
| Sahneler arası renk farkı | `/color-grade` ya da `-grade-hf` |
| Işık yanlış | Editing Room Relight ya da `-hf` ışık komutu |
| Açı beğenilmedi | Editing Room Camera Move, `/angles` |
| Tek nesne/hata | Editing Room Edit, Seedance `video_edit`. İstem: "Around the N-second mark, change only X from A to B. Keep the characters, movement, camera, lighting, composition and timing unchanged." |
| Dudak uyumu bozuk | Sync Lipsync 3 (`sync_so`) |
| Ses yanlış karakterde | `voice_change`, `/video-redub` |
| Akıcılık | FPS Boost |

## 7. Çözünürlük ve teslim
- **En ucuz:** 480p üret, kurgu bitince bir kez kullanıcının bilgisayarında Real-ESRGAN `realesr-animevideov3` x2 (ücretsiz, 4 GB ekran kartı yeter), ücretsiz DaVinci Resolve'da 1080p'ye otur.
- Krediyle: `/higgsfield-enhance-video`, Bytedance Video Upscale (`preset: aigc`), Topaz; HDR için Topaz Hyperion. Önce fiyat.
- Reframe: 16:9 → 9:16 / 1:1 (Shorts, Reels, TikTok).
- Dağıtım öncesi `virality_predictor`, `video_analysis_create`; TikTok yayını `tiktok_prepare_publish` (her zaman onayla).

