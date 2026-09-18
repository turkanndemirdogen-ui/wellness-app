# Dil Örnekleri v1 — kullanıcıya görünen metinlerden kesit

**Amaç:** ürünün Türkçe sesini tek sayfada, gerçek örneklerle görmek.
**Tarih:** 2026-09-18
**Durum:** salt okunur kesit — **kanonik değildir.**

Bu dosya metin ÜRETMEZ ve metin DEĞİŞTİRMEZ. Cümleler kaynaklarından **birebir**
kopyalandı (noktalama, kesme işareti ve büyük harf dahil). Bir cümle burada
düzeltilmez: düzeltme kendi kaynağında yapılır ve otorite
`docs/editorial/EDITORIAL_MASTER_SPEC.md`'dir.

Beş tür, her türden dört örnek. Kaynak sütunu dosya adını ve kayıt kimliğini
taşır — örneği bulup değiştirmek isteyen doğrudan oraya gidebilir.

> **Not:** `content/*.json` dosyaları seed kaynağıdır; bu metinlerin bir kısmı
> Supabase'e (`herbs`, `quotes`, `rules`) yüklenerek çalışma anında oradan
> okunur. `mobile/src/content/*.ts` ise doğrudan uygulamada gömülüdür ve
> dosya başındaki nota göre **ürün sahibi onayı beklemektedir.**

---

## A · Bitki tanıtım cümlesi

Bitki kartının tek satırlık editoryal cümlesi. Ana Sayfa'da hero'nun altında,
Keşif'te kartın gövdesinde görünür.

| # | Cümle | Kaynak |
|---|---|---|
| 1 | Ay'ın yumuşak nefesi; telaşın karşısına sessizlikle çıkan çiçek. | `content/bitki-kartlari-master.json` → `kartlar[papatya].tek_satir` |
| 2 | Merkür'ün hafif adımı; söze ve güne ferahlık getiren tohum. | `content/bitki-kartlari-master.json` → `kartlar[rezene].tek_satir` |
| 3 | Jüpiter'in cömert tohumu; dileği rüzgâra emanet eden çiçek. | `content/bitki-kartlari-master.json` → `kartlar[karahindiba].tek_satir` |
| 4 | Güneş'in hatırlayan dalı; canlılığı çağıran koku. | `content/bitki-kartlari-master.json` → `kartlar[biberiye].tek_satir` |

## B · Günün sözü

Ana Sayfa'nın parşömen kartında, Caveat el yazısıyla. Atıf gösterilmez
(`gunun-sozu-spec` K2); kaynak yalnız iç denetim içindir.

| # | Cümle | Kaynak |
|---|---|---|
| 5 | Dinle neyi; ayrılıklardan nasıl söz ediyor. | `content/soz-havuzu.json` → `sozler[soz_001].metin` |
| 6 | Dünle beraber gitti, düne ait ne varsa; şimdi yeni şeyler söylemenin vaktidir. | `content/soz-havuzu.json` → `sozler[soz_003].metin` |
| 7 | Bir ben vardır bende, benden içeri. | `content/soz-havuzu.json` → `sozler[soz_005].metin` |
| 8 | İlim ilim bilmektir; ilim kendin bilmektir. | `content/soz-havuzu.json` → `sozler[soz_006].metin` |

## C · Ay / transit notu

Ana Sayfa'daki "kozmik hava" satırı ve Keşif'in gök içeriği. Kural motoru
eşleşen kuralın `user_text_variants` dizisinden bir varyant seçer.

| # | Cümle | Kaynak |
|---|---|---|
| 9 | Ay bugün Koç'ta — bir şeye başlamak için bahane aramaya gerek yok. En küçük ilk adım bile bugünün ruhuna uyar. | `content/engine-rules-katman1a.json` → `rules[k1a_ay_koc].user_text_variants[0]` |
| 10 | Ay bugün Boğa'da — acele etmeyen bir gün. Duyularına, yavaş bir kahvaltıya, dokunduğun şeylerin dokusuna alan açabilirsin. | `content/engine-rules-katman1a.json` → `rules[k1a_ay_boga].user_text_variants[0]` |
| 11 | Ay bugün Güneş'ini destekliyor — içinle dışın aynı hizada. Kendin gibi davranmak bugün zahmetsiz olabilir. | `content/engine-rules-katman1b.json` → `rules[k1b_ay_yum_gunes].user_text_variants[0]` |
| 12 | Satürn bu dönem Güneş'inle zorlayıcı bir açıda — enerji kısıtlı, sorumluluk belirgin hissedilebilir. Bu bir eksiklik değil; az ama sağlam adım kurma daveti. | `content/engine-rules-katman2.json` → `rules[k2_saturn_sert_gunes].user_text_variants[0]` |

## D · Duygu kartı metni

Ana Sayfa'daki günlük check-in bloğu (B4): bölüm başlıkçığı, soru, hızlı duygu
çipleri ve kayıt sonrası sessiz durum satırı.

| # | Cümle | Kaynak |
|---|---|---|
| 13 | Bugünün kaydı | `mobile/src/content/home-copy.ts` → `homeCopy.checkin.sectionTitle` |
| 14 | Bugün nasılsın? | `mobile/src/content/home-copy.ts` → `homeCopy.checkin.question` |
| 15 | Bugünün kaydı alındı. Dilersen değiştirebilirsin. | `mobile/src/content/home-copy.ts` → `homeCopy.checkin.loggedHint` |
| 16 | sakin · neşeli · yorgun · gergin · enerjik · üzgün | `mobile/src/content/home-copy.ts` → `QUICK_MOODS[].label` (altı çipin tamamı) |

## E · Boş ekran metni

Modülü henüz olmayan sekmeler ve içerik gelmediğinde gösterilen durumlar.

| # | Cümle | Kaynak |
|---|---|---|
| 17 | Enchanted garden — herbaryum koleksiyonun, modüllerin ve profilin burada bir araya gelecek. | `mobile/src/content/shell-copy.ts` → `shellCopy.bahce.subtitle` |
| 18 | Kendi loglarından ve örüntülerinden öz-keşfe alan açan psikolojik-bilimsel sohbet burada olacak. | `mobile/src/content/shell-copy.ts` → `shellCopy.sohbet.subtitle` |
| 19 | Şu an göğe ulaşamıyoruz — az sonra tekrar dene. | `mobile/src/content/home-copy.ts` → `homeCopy.offlineSky` |
| 20 | yakında ✨ | `mobile/src/content/shell-copy.ts` → `shellCopy.common.soonBadge` |

---

## Okurken dikkat

- **16 ve 20 cümle değil**, çip/rozet etiketidir; tür kendi içinde temsil
  edilsin diye alındı ve olduğu gibi bırakıldı.
- **17 ve 18** İngilizce sözcük ("Enchanted garden") ve jargon
  ("psikolojik-bilimsel", "log", "örüntü") taşıyor; ikisi de
  `shell-copy.ts`'in dosya başında **PROVISIONAL, onay bekliyor** diye
  işaretli — bu sayfa onları düzeltmez, yalnız görünür kılar.
- **C türündeki cümleler** kesin öngörü değil olasılık dili kullanıyor
  ("olabilir", "uyar", "hissedilebilir") — 15 §13'ün astroloji dil sınırı.
- **A türündeki cümleler** gezegen-bitki ilişkisini sembolik kuruyor; tıbbi
  iddia, doz ve kullanım talimatı içermiyor — 15 §11-12.
