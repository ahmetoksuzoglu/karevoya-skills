# Üretim adımları

Her iki yolda da: **üretimi başlatmadan önce fiyatı söyle ve açık onay al.**

## A. Higgsfield (MCP bağlantısı, oturumda araçları `generate_video` vb.)

1. **Fiyat:** `estimate_video_cost` → `{"model":"seedance_2_5","mode":"omni_reference","duration":N,"resolution":"480p","use_unlim":false}`. Ücretsizdir.
2. **Hazırlık:** Referans resimleri çıktı çözünürlüğüne küçült (480p için):
   `ffmpeg -y -i "girdi.png" -vf "scale='min(854,iw)':-2" "kucuk.png"`
   Ses örneği .wav ise mp3'e çevir: `ffmpeg -y -i "ses.wav" -c:a libmp3lame -b:a 192k "ses.mp3"`
3. **Yükleme:** `media_upload` ile dosya adlarını (ASCII, Türkçe harfsiz) ver → dönen her `upload_url`'ye:
   `curl --ssl-no-revoke -s -o /dev/null -w "%{http_code}\n" -X PUT -H "Content-Type: <tür>" --data-binary @"<dosya>" '<upload_url>'`
   Hepsi 200 dönünce `media_confirm` (resimler `type: image`, ses `type: audio`).
   `--ssl-no-revoke` yalnızca Windows'ta, ağ sertifika iptal kontrolünü engellediğinde gerekir (sertifikayı yine doğrular); Mac ve Linux'ta bu seçeneği kaldır.
   Komut/dosya erişimi yoksa (ör. claude.ai): `media_upload_widget` ile kullanıcıdan dosyaları yüklemesini iste.
4. **Üretim:** `generate_video` →
   ```json
   {"model":"seedance_2_5","mode":"omni_reference","resolution":"480p","duration":N,
    "aspect_ratio":"16:9","generate_audio":true,"use_unlim":false,
    "medias":[{"role":"start_image","value":"<ilk kare id>"},
              {"role":"image_references","value":"<id>"},
              {"role":"audio_references","value":"<id>"}],
    "prompt":"..."}
   ```
   `medias` sırası = istemdeki `@Image`/`@Audio` numaraları (ilk kare `@Image1`).
5. **Bekleme:** `jobs_wait` (en çok 15 sn'lik tekrarlar). Seedance 2.5 genelde birkaç dakika sürer; uzun beklemede kullanıcıya kısa bilgi ver.
6. **İndirme:** `curl --ssl-no-revoke -sS -o "<hedef>.mp4" "<result_url>"`
7. **Bakiye:** iş bitince `balance` ile kalan krediyi söyle.

## B. BytePlus ModelArk (resmi API)

- Model: `dreamina-seedance-2-5-260628` (Flash: `dreamina-seedance-2-5-flash-261115`).
- Uç nokta: `POST https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks`, başlık `Authorization: Bearer $ARK_API_KEY`.
- Anahtar: kullanıcı kendi bilgisayarına `ARK_API_KEY` ortam değişkeni olarak kaydeder. Anahtarı isteme, görme, yazdırma.
- İçerik: `content` listesi — `{"type":"text","text":"..."}`, `{"type":"image_url","image_url":{"url":"..."},"role":"first_frame|reference_image"}`, ses için `role:"reference_audio"`. Resim internet adresi ya da base64 olabilir.
- İlk kare kullanılırsa `ratio` = `adaptive` olmak zorunda.
- Parametreler: `generate_audio` (varsayılan açık), `watermark` (varsayılan kapalı), `seed` (aynı sonucu tekrar almak için), `camera_fixed`, `return_last_frame` (sonraki klibin ilk karesi için).
- Sonuç: görev kimliğiyle sorgulanır, video adresi indirilir.
- Hesapta Seedance 2.5'i açmak için en az $30 bakiye gerekir.
- Belgeler: https://docs.byteplus.com/en/docs/modelark/seedance-2-5 · fiyat: https://docs.byteplus.com/en/docs/modelark/model-pricing

## Kare kontrolü (her iki yol)

```
ffmpeg -v error -y -i "video.mp4" -vf "fps=0.8,scale=640:-1,tile=4x2" -frames:v 1 "pafta.png"
```
Paftayı oku ve şunlara bak: kimlik ve kıyafet sabit mi, karakter ters dönüyor mu (çanta, yama, aksesuar taraf değiştiriyor mu), nesne kayboluyor/çoğalıyor mu, fazladan kişi, yazı/altyazı, stil kayması, kadraj ilk kareyle uyumlu mu. Sorun varsa açıkça yaz; Türkçeyi kullanıcı dinler.
