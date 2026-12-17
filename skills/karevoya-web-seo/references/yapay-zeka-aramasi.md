# Yapay Zekâ Aramalarında Görünürlük (ChatGPT, Perplexity, Gemini, Google AI)

Amaç: Biri ChatGPT'ye, Perplexity'ye, Gemini'ye veya Google'ın yapay zekâ özetlerine müşterinin alanında bir soru sorduğunda, müşterinin sitesinin **kaynak olarak alıntılanması** ve markanın **önerilmesi**.

Müşteriye söylenecek dürüst özet: "Bunun sihirli bir düğmesi yok. Temeli iyi SEO. Üstüne, yapay zekânın sitenizi okuyup alıntılayabileceği netlikte içerik ve markanızın başka sitelerde de tutarlı anlatılması gelir. Sonuç garanti edilemez, ama ölçülebilir."

## İçindekiler
- Google ne diyor, diğerleri nasıl davranıyor
- 1. Dizin kontrolü
- 2. Görünürlük denetimi (Türkçe sorularla)
- 3. Yapı: alıntılanabilir içerik
- 4. Otorite: alıntılanmaya değer içerik
- 5. Varlık: yapay zekânın baktığı diğer yerler
- 6. Yapay zekâ tarayıcıları ve robots.txt
- 7. Makine tarafından okunabilir dosyalar (isteğe bağlı)
- Ölçüm
- Yapılmayacaklar

## Google ne diyor, diğerleri nasıl davranıyor

**Google (AI Overviews / AI Mode):** Google'ın "AI features and your website" belgesine göre yapay zekâ özetlerinde görünmek için ek bir teknik gereklilik veya özel optimizasyon yoktur; sayfanın dizinde olması ve snippet ile gösterilmeye uygun olması yeterlidir, temel SEO kuralları geçerlidir. Google ayrıca "yapay zekâ için ayrı içerik yazmayın, içeriği yapay zekâ için küçük parçalara bölmeyin" der. Kaynaklar: developers.google.com/search/docs/appearance/ai-features ve developers.google.com/search/docs/fundamentals/ai-optimization-guide.

**Diğer asistanlar (ChatGPT, Perplexity, Copilot, Claude):** Kendi arama altyapılarını veya Bing/Brave gibi dizinleri kullanır; net yapılandırılmış, kendi başına anlaşılan paragrafları, karşılaştırma tablolarını, SSS bloklarını daha kolay alıntılar ve sadece ilk sıradaki sayfaları değil, daha geniş bir kaynak yelpazesini (forumlar, yorum siteleri, ansiklopedi) kullanır. Hangi asistanın hangi dizini kullandığı zamanla değişir; güncel durumu kontrol et.

**Sonuç:** İnsan için yaz, netlik için düzenle. Bu ikisi birbirine zarar vermez.

## 1. Dizin kontrolü

Bir asistan, dizininde olmayan sayfayı alıntılayamaz. İçerik işinden önce:
- Öncelikli sayfalar Google dizininde mi? (Search Console → URL denetimi)
- Bing dizininde mi? (Bing Webmaster Tools; Search Console'dan içe aktarma ile birkaç dakikada kurulur. Bing dizini Microsoft Copilot'u besler, kaynak repoya göre ChatGPT araması da Bing tabanlı bir dizinden yararlanır; güncelliğini kontrol et.)
- Sayfa içeriği JavaScript yüklenmeden görünüyor mu? Boş HTML gelen sayfaları birçok yapay zekâ tarayıcısı okuyamaz.

## 2. Görünürlük denetimi (Türkçe sorularla)

1. Müşteriyle birlikte **10-20 gerçek Türkçe soru** seç; insanların sohbet kutusuna yazdığı gibi, uzun ve doğal:
   - Sorun farkında: "Evde parke çizilirse nasıl düzeltilir?"
   - Çözüm farkında: "Ankara'da parke cilası yapan firma önerir misin?"
   - Ürün farkında: "[Marka] mı [Rakip] mi?", "[Marka] güvenilir mi?"
   - Satın almaya yakın: "[Marka] fiyatları", "[Marka] İstanbul'a kargo yapıyor mu?"
   Satışı etkilemeyecek genel bilgi sorularını listeye doldurma.
2. Her soruyu Google (yapay zekâ özeti çıkıyorsa), ChatGPT, Perplexity ve gerekirse Gemini/Copilot'ta sor.
3. **Yapay zekâ yanıtları her seferinde farklıdır.** Tek deneme bir anekdottur. Her soruyu her platformda 3-5 kez sor ve oran olarak kaydet ("5 denemede 2 kez alıntılandı").
4. Tabloya kaydet: Soru | Platform | Deneme sayısı | Marka anıldı mı | Site alıntılandı mı (hangi sayfa) | Önerildi mi | Rakipler | Alıntılanan diğer kaynaklar | Tarih.
5. Bulguyu işe çevir:
   - Asistan marka hakkında **yanlış veya belirsiz** bir şey söylüyorsa, o bilgiyi net söylemesi gereken sayfa söylemiyordur. Önce o sayfayı düzelt (fiyat, hizmet bölgesi, çalışma saatleri, iade koşulu gibi).
   - Marka hiç yoksa, asistanın o soru için alıntıladığı kaynaklar hedef listendir (sektör siteleri, rehberler, haber siteleri, yorum platformları).

Bu denetimi web aracıyla otomatik yapamıyorsan, kullanıcıya hazır soru listesini ve boş tabloyu ver, kendisinin çalıştırmasını iste. Sonuçları uydurma.

## 3. Yapı: alıntılanabilir içerik

Yapay zekâ sayfanın tamamını değil, pasajları alır. Önemli her bilgi kendi başına anlaşılan bir cümle/paragraf olsun.

- Her bölümü sorunun doğrudan cevabıyla başlat, ayrıntıyı sonra ver.
- Önemli cevap pasajlarını kısa tut (40-60 kelime yaygın bir pratik kuraldır; kanıtlanmış bir optimum değildir).
- H2/H3 başlıkları insanların soruyu sorduğu gibi olsun ("İmplant ne kadar sürer?").
- Karşılaştırma için tablo, süreç için numaralı liste.
- Paragraf başına tek fikir.
- "Biz kimiz" cümlesi net olsun: "[Marka], [şehir]'de [kitle]'ye [hizmet] sunan bir [işletme türü]." Asistanlar markayı bu tür tanımlardan öğrenir.

İçerik blok kalıpları:
- **Tanım bloğu:** "X nedir?" → ilk cümlede tanım.
- **Adım bloğu:** "X nasıl yapılır?" → numaralı adımlar.
- **Karşılaştırma tablosu:** "X mi Y mi?" → ölçütler satır, seçenekler sütun.
- **SSS bloğu:** Gerçek müşteri soruları ve kısa cevaplar.
- **Rakam bloğu:** Kaynağı ve tarihi belli rakamlar.

## 4. Otorite: alıntılanmaya değer içerik

Bir araştırma (Aggarwal ve ark., "GEO", 2023/KDD 2024) kaynak gösterme, rakam ekleme ve uzman alıntısı eklemenin yapay zekâ yanıtlarındaki görünürlüğü artırdığını, anahtar kelime doldurmanın ise düşürdüğünü buldu. Bu bulgular belirli bir test ortamına aittir; müşteriye yüzde vaadi olarak aktarma.

- **Rakamlar:** Kaynaklı ve tarihli. En iyisi müşterinin kendi verisi ("2025'te 340 mutfak tadilatı tamamladık", gerçekse).
- **Uzman:** Yazar adı ve unvanı, uzman görüşü (özellikle sağlık, hukuk, finans).
- **Güncellik:** "Son güncelleme: [tarih]" (dürüstçe), eskimiş bilgiyi düzelt.
- **Deneyim:** Gerçek vaka, gerçek fotoğraf, ilk elden bilgi.

## 5. Varlık: yapay zekânın baktığı diğer yerler

Asistanlar markanın kendi sitesinin yanında, başkalarının marka hakkında ne söylediğine de bakar. Özellikle "en iyi X hangisi?" türü önerilerde üçüncü taraf görüşleri belirleyicidir.

- Markanın her profilde **aynı şekilde** anlatılması: web sitesi "Hakkımızda", Google İşletme Profili, sosyal medya biyografileri, sektör rehberleri, pazar yeri mağaza sayfaları. Tutarsız tanım, asistanların markayı yanlış konumlamasına yol açar.
- Türkiye'de sık karşılaşılan üçüncü taraf kaynak türleri: Google yorumları, pazar yeri ürün yorumları, şikâyet/çözüm platformları, sözlük ve forum siteleri, sektörel haber siteleri ve rehberler, Vikipedi (marka gerçekten ansiklopedik ise), YouTube. **Hangilerinin gerçekten alıntılandığını** denetimde (adım 2) gör; varsayma.
- Gerçek katılım: sektör basınında haber, röportaj, uzman yorumu, iş birlikleri. Sahte forum mesajı, kendi kurduğun "bağımsız inceleme sitesi", satın alınmış yorum yok.
- Sosyal medya içeriği için `karevoya-sosyal-medya`, video için `karevoya-ajans-video` becerisine yönlendir; YouTube videolarında başlık, açıklama ve altyazının metin olarak okunduğunu hatırlat.

## 6. Yapay zekâ tarayıcıları ve robots.txt

Farklı tarayıcıların farklı amaçları vardır; hepsini tek kalemde engellemek veya izin vermek yerine amaca göre karar ver:

- **Arama/keşif için:** ör. `OAI-SearchBot` (ChatGPT araması), `PerplexityBot`, `Claude-SearchBot`. Bunları engellemek o asistanların aramasında görünürlüğü azaltabilir.
- **Kullanıcının isteğiyle sayfa açan:** ör. `ChatGPT-User`, `Claude-User`, `Perplexity-User`.
- **Model eğitimi için olabilecek:** ör. `GPTBot`, `ClaudeBot`. Eğitimi engellemek, aramada alıntılanmayı otomatik olarak engellemez.
- **Google-Extended:** Google'ın bazı Gemini kullanımlarını kontrol eder; Google Arama'da yer almayı veya sıralamayı etkilemez.

Tarayıcı adları ve davranışları değişebilir; her şirketin güncel belgesinden doğrula.

Denetimde: robots.txt'yi ve varsa Cloudflare gibi güvenlik duvarı (WAF/CDN) ayarlarını kontrol et; "bot koruması" açıkken arama tarayıcılarının da engellenmiş olması sık görülür. robots.txt veya güvenlik ayarı değişikliği **canlı site değişikliğidir, onay gerektirir.**

## 7. Makine tarafından okunabilir dosyalar (isteğe bağlı)

- **`/llms.txt`:** Sitenin ne yaptığını ve önemli sayfaları özetleyen bir metin dosyası önerisi (llmstxt.org). Google bunu gerektirmez; diğer asistanlara etkisi kanıtlanmış değildir. Ucuz bir deneme olarak önerilebilir, öncelik değildir.
- **Fiyat bilgisinin açık olması:** Fiyatları "bize ulaşın" duvarının veya sadece görselin arkasına saklamak, asistanların doğru bilgi vermesini zorlaştırır. Mümkünse fiyatları (veya fiyatı belirleyen etkenleri) düz metin olarak yayınla.
- **Kanıt metin olarak:** Yorumlar, puanlar, müşteri logoları HTML'de metin olarak bulunsun; sadece görsel veya ağır script içinde olmasın.
- **Schema:** Sayfayı anlamaya yardımcı olur; kesin bir alıntılanma artışı vaat etme (schema-ornekleri.md).

## Ölçüm

- **Aylık manuel kontrol:** Aynı 10-20 soru, aynı platformlar, her biri 3-5 deneme, oran olarak kaydet, ay ay karşılaştır.
- **Search Console:** Google yapay zekâ özelliklerinde görünen sayfalar genel arama trafiğine dâhil edilir. Kaynak repo, 2026'da yapay zekâ özellikleri için ayrı bir gösterim raporu yayımlandığını bildiriyor; panelde var mı kontrol et.
- **Bing Webmaster Tools:** Kaynak repo, Copilot/Bing yapay zekâ yanıtlarındaki alıntılar için bir "AI Performance" raporu (beta) olduğunu bildiriyor; panelde kontrol et.
- **GA4:** chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com gibi yönlendiren kaynakları ayrı bir kanal grubunda izle. Birçok kişi yapay zekâda markayı görüp sonra doğrudan veya marka adıyla arayarak gelir; bu yüzden marka aramalarındaki artışı da izle.
- Ücretli yapay zekâ görünürlük izleme araçları var; bağlı değilse önermek zorunda değilsin, manuel yöntem küçük müşteriler için yeterlidir.

## Yapılmayacaklar

1. "Yapay zekâ için" ayrı, insan için anlamsız içerik yazmak (Google'ın ölçekli içerik kötüye kullanımı politikasına girebilir).
2. Sayfaları yapay zekâ için anlamsız küçük parçalara bölmek.
3. Sahte alıntı, uydurma ödül, sahte yorum, forum/ansiklopedi spam'i.
4. Bütün yapay zekâ tarayıcılarını amacına bakmadan engellemek veya açmak.
5. Ana içeriği sadece JavaScript ile yüklemek.
6. Anahtar kelime doldurmak (görünürlüğü düşürür).
7. Müşteriye "ChatGPT sizi önerecek" garantisi vermek.
