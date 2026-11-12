# Wellness App — Project Checkpoint

**Son güncelleme:** 2026-11-12

## Kalıcı çalışma ilkesi — "Görünür sonuç kuralı" (2026-09-01, ürün sahibi)
Her iş bloğu telefonda görülebilir bir ekran/ekran parçasıyla biter; soyut ara
çıktılar (token listesi, kontak sayfası, sözleşme dosyası) tek başına teslim
sayılmaz. Sistem kurma işleri (altyapı, kanon, asset) mümkün olan en kısa yoldan
ekrana bağlanır, ekranı bekletmez. Eksikler placeholder'la geçilir, sonra
doldurulur. Mükemmel çıktı beklemek yerine erken göster, ürün sahibi yönlendirsin.
**Gerekçe:** 2026 Temmuz–Ağustos'ta üç ay altyapı/asset fazında kalındı, ürün
sahibi uygulamayı hiç göremedi; tek bir bitki görseli için 10 tura kadar çıkıldı.
Bu sıralama tersine çevrildi. (CLAUDE.md'ye de işlendi.)

## Öncelik değişikliği (2026-09-01, ürün sahibi)
A0 asset üretimi DURDURULDU (kalan 25 bitki + zencefil açık kalem olarak duruyor).
Aktif iş: **Phase 4 — Home retrofit**: gerçek Ana Sayfa ekranı yeni görsel
kimlikle (B1–B6 davranış sözleşmesi korunarak) giydirilir; eksik asset'ler
placeholder ile geçilir. PR #1 (kök) ve PR #7 (mobile) 2026-09-01'de merge edildi.

## Phase 4 — Home retrofit (2026-09-02, devam eden)

Ana Sayfa dört dilimde retrofit edildi, ardından ürün sahibi yön değişikliği ve
tipografi değişimi uygulandı. **Hepsi lokal; push ve merge ürün sahibi onayıyla.**

- **D1** `9a2db8d` — kanon kromu (semantic katman `color.light` → `color.chrome`,
  15 §4), kanon blok sırası (hero ikinci sıraya), tek büyük serif hiyerarşisi,
  AppText variant'larına geçiş. Yol üstünde iki kırık düzeltildi:
  `home-render-contract` testi ilk günden kırmızıydı (Reanimated mock'unda
  `FadeIn` yoktu), token-gate `filter-chip.tsx`'te kırmızıydı.
- **D2-D4 + materyal** `6ec7e34` — full-bleed Storage görselli hero, kanon 04'ün
  glass/glow/shadow/inner-highlight token boşluğu kapatıldı (`material` grubu;
  sistem 04'ten, değerler 15 §4'ten), paralaks + ışık nefesi, Caveat söz,
  parşömen editoryal kart.
- **"Büyülü" yönü** `0cbc9b6` — hero tam genişlik ve ekranın üst ~%40'ı, cam
  plaka kaldırıldı, atmosferik scrim (patlıcan→indigo→gece), radyal altın ışık
  huzmesi, tarih + ay çipi panelin içinde, lila-krem zemin + tanecik dokusu,
  yarı saydam kartlar + altın hairline. Ana Sayfa sekmesinde başlık çubuğu
  kapatıldı.
- **Tipografi değişimi** — Fraunces+Lora → **Cinzel + Jost** (Playfair
  kaldırıldı, Caveat korundu). Kanon 15'e EK-B olarak yazıldı. Türkçe kapsam
  TTF cmap'i okunarak doğrulandı (kabul kriteri geçti).

**Kanon güncellemeleri (kök depo, ürün sahibi talebiyle):** `dae1692` 02/04
uygulama eki (materyal token'ları + scrim ölçeği) · `4ed0aab` 15 EK-A (Büyülü
hero yönü; §3'ün koyu hero scrim'ine zaten izin verdiği düzeltmesiyle birlikte).

- **Hero scrim yönü — vinyet + lila** — tam boy dikey scrim kaldırıldı, bitki
  görseli merkezde net kaldı; atmosfer kenarlardan (vinyet) + ince lila sisten
  geliyor. Metin emniyeti ÖLÇÜME bağlandı: `npm run check:hero-contrast` gerçek
  pikselleri okuyup görsel başına gereken bulut gücünü çözüyor, sonuç varlık
  kaydına yazılıyor. 11 görselin hepsi + yer tutucu hâli 4.60:1. Kalıcı kapı:
  `hero-text-contrast` testi (ölçülmemiş görsel eklenemez; token değişirse
  ölçüm bayat sayılır). Bağlam çipi görselden bağımsız koyu-altın.

- **Hero KATMANSIZ (son hâl)** — görselin üstündeki tüm ışık/karartma katmanları
  kaldırıldı (vinyet, lila sis, altın huzme, adaptif bulut, metin gölgeleri).
  Hero = bitki fotoğrafı (üst ~%30, köşesiz) + altında açık krem künye şeridi
  (tarih/ay çipi koyu-altın · ad Cinzel koyu patlıcan · bilimsel ad Jost italik
  açık mor). Kontrast artık token seviyesinde: 11.8 / 5.4 / 5.3:1.
  15 EK-A ve EK-C'deki koyu scrim maddeleri EK-D ile geçersiz kılındı.
  Piksel ölçüm hattı silinmedi, uykuya alındı (`--force` ile açılır).
- **Günün kartı havuzu görselli bitkilerle sınırlandı** (ürün sahibi onayı).
  Teşhis `npm run db:check:hero`: 35 güvenli bitkinin 9'unda görsel vardı →
  günlerin ~%74'ü yer tutucuydu. Güvenlik filtresi gevşemedi; görselli bitki
  yoksa eski havuza düşer. **Açık kalem:** hero artık 9 bitki arasında dönüyor
  (~9 günde bir tekrar); kalan 26 görsel üretildikçe havuz genişler.

**~~Açık kalem — Cinzel small caps~~ KAPANDI (2026-09-18):** ürün sahibi
Cinzel'i bıraktı; display ailesi **Cormorant Garamond 600** oldu (gerçek
minüskül). Bkz. aşağıdaki "Görsel esnetme" bloğu.

**Açık kalem — gerçek blur:** cam yüzeyler ön-tonlanmış (04 §6.3 yolu);
`expo-blur` bağımlılık onayı beklemede. Onaylanırsa yalnız `Surface` içi değişir.

**Açık kalem — Android glow:** gölge tabanlı glow Android'de görünmüyor; ürün
ekranında glow degrade katmanı olarak kullanıldı (hero ışık huzmesi).

## Görsel esnetme + dört ekranın giydirilmesi (2026-09-18, ürün sahibi kararı)

Kanon "görsel zenginliği" kural kural kısıtlarken ürünün kendi sinematik
kimliğini de kısıtlar hâle gelmişti. Ürün sahibi dört kalemi esnetti ve kalan
üç tab'ı aynı dile bağlattı. Kanon kaydı: **15 §16 GÖRSEL ESNETME** (belgenin
sonunda; çelişen eski maddeler bulundukları yerde `superseded by §16` işaretli).

**Depo durumu (ikisi de LOKAL — push ve merge ürün sahibi onayıyla):**

| Depo | Branch | Commit |
|---|---|---|
| Kök `wellness-app/` | `main` | `7a936f7` — kanon 15 §16 + 03/04/12/14/16 + ASSET-LICENSES + bu kayıt |
| `mobile/` | `feature/gorsel-esnetme-16` | `fdf9170` — uygulama (24 dosya, +1013/−491) |

Kanon commit'i `main`'e atıldı: docs commit'leri bu depoda hep doğrudan
`main`'de yaşıyor (`85d81e5`, `4ec9545`, `4d4265b`, `b87347f` aynı desende).
Mobile tarafı özellik implementasyonu olduğu için kendi feature branch'inde —
bir özellik = bir branch = bir PR.

**BÖLÜM 1 — esneyen dört kalem.** (1) Koyuluk artık yalnız VisualPanel'de değil,
hero ve görsel ağırlıklı bölümlerde de kullanılabilir — navigasyon, tab bar, form
ve uzun okuma yüzeyleri AÇIK kalır, AA korunur. (2) Glow yalnız selected/active
değil, hero ve ceremonial/celestial bölümlerde ambient ışık olarak da
kullanılabilir (bütçe aynı: viewport başına en fazla 2 kaynak). (3) Tek-accent
gevşedi: ekran başına bir ana accent + bir altın vurgu. (4) 04'ün cam/gölge/glow
renkleri mor-gece ve altın ailesini de içerebilir. **Dokunulmazlar** (güvenlik
notice'ları, T0 toksik dışlama, tıbbi iddia/doz yasağı, astrolojide kesin öngörü
yasağı, 4-tab, reduced-motion, bilimsel ad görünürlüğü, AA, ekran başına ≤2
animasyonlu öğe) aynen duruyor.

**BÖLÜM 2 — tipografi.** Cinzel + Jost → **Cormorant Garamond 600** (display) ·
**Spectral 400/500** (gövde/okuma + ui) · **Cormorant Garamond italik** (bilimsel
ad) · **Caveat 500** (yalnız günün sözü). Fraunces/Lora/Playfair/Inter zaten
yoktu; Cinzel ve Jost da bağımlılıklardan çıkarıldı (6 font asset, bütçe aynı).
Cormorant için harf aralığı 0.03em → 0.01em, bilimsel ad 15 → 16px (optik
telafi). Türkçe kapsam altı kesimin TTF cmap'i okunarak doğrulandı — `ğüşıöç
İĞÜŞÖÇ` tam, `Â Î Û` da var; kabul kriteri sözcükleri ("Öksürük Otu Çiçeği",
"Şeytan Pençesi") harf harf geçti. 03, 12, 14, 16, ASSET-LICENSES ve
THIRD_PARTY_NOTICES buna göre güncellendi.

**BÖLÜM 3 — dört ekran, "Büyülü" yön.** EK-D'nin katmansız hero'su geçersiz:
hero yeniden tam genişlik (kenar boşluğu sıfır, üst ~%40, köşe yuvarlaması
yalnız altta), üstünde **aşağı koyulaşan mor-gece scrim** (cam plaka YOK), ad
doğrudan scrim üzerinde büyük beyaz Cormorant, altında italik bilimsel ad açık
lila. Üst köşeden inen **radyal altın ışık** ambient katmanla aynı bantta nefes
alıyor. Tarih + ay çipi hero'nun içinde, üst köşelerde; ay çipi altın vurgulu
(beyaz çip yok). Zemin lila-krem gradient + doku; kartlar yarı saydam beyaz +
altın hairline; söz kartında parşömen dokusu belirginleşti (0.05 → 0.08).
**Keşif** ScreenShell + exploreSpec + ambient zemine retrofit edildi ve bitki
kartları PlantCard ızgarasına geçti (eski `Text role` alias'ı ve ham
fontWeight/borderWidth borcu bitti — token-gate istisnası kaldırıldı).
**Bahçe ve Sohbet** de aynı kabuk + zemin; boş durumları artık zemin
tonlamasının üstünde yaşıyor ve "yakında" etiketi duruyor.

**Kontrast — ölçüm yerine token.** Scrim iki parça: tüm paneldeki atmosfer
(şeffaf → 0.52, görseli boğmaz) ve **ada bağlı metin bandı** (0.88 → 0.94,
üstünde 48pt geçiş şeridiyle atmosfere eriyor). Bant katman sırasının en
üstünde olduğu için yazının altındaki opaklık ekran boyundan, Dynamic Type
ölçeğinden, satır sayısından ve görselden bağımsız — ad **11.4:1**, bilimsel ad
**7.3:1**, çip **7.3:1**. Yeni kalıcı kapı
`__tests__/hero-scrim-contrast.test.ts`. EK-C'nin piksel ölçüm hattı ve EK-D'nin
krem şerit testi **uykuya alındı, silinmedi**.

*Yol üstünde yakalanan hata:* ilk uygulamada scrim tek parçaydı ve koyu ucu
panelin yüzdesine bağlıydı. 280pt'lik kısa bir hero'da iki satırlık bir ad o
ucun ÜSTÜNE çıkıyordu (opaklık ~0.58 → beyaz yazı ~3:1, AA fail). Bant ada
bağlanarak düzeltildi; test artık yüzde tabanlı bir hesabın geri gelmesini de
yakalıyor.

**Yürürlükte kalan:** EK-D §D.4 — günün kartı havuzu görseli olan bitkilerle
sınırlı, güvenlik filtresi önce uygulanır.

**Doğrulama (mobile):** `npx tsc --noEmit` temiz · `npm run lint` + token-gate
temiz (Keşif'in ham fontWeight/borderWidth istisnası kaldırıldı) · `npm test`
**280 geçti / 25 uykuda** (2 suite `describe.skip`).

**Dokunulan dosyalar.** Kök: `docs/design/03, 04, 12, 14, 15, 16` ·
`docs/legal/ASSET-LICENSES.md` · bu kayıt. Mobile: `tokens.json` (+üretilmiş
`primitive.generated.ts`) · `theme/typography.ts` · `theme/semantic.ts` ·
`app/_layout.tsx` · `app/(tabs)/_layout.tsx` · dört tab ekranı ·
`domain-ui/daily-herb-hero.tsx` · `components/states/state-scaffold.tsx` ·
`content/shell-copy.ts` · `dev-gallery.tsx` · `scripts/check-tokens.mjs` ·
`THIRD_PARTY_NOTICES.md` · `package.json` · beş test + yeni
`__tests__/hero-scrim-contrast.test.ts`.

### Açık kalemler (bu tur)

1. **TELEFONDA GÖRÜLMEDİ — en öncelikli.** Blok cihazda hiç çalıştırılmadı.
   Ürün sahibi gözüyle karara bağlanacaklar: Cormorant'ın ekrandaki ağırlığı ve
   okunurluğu (küçük x-yüksekliği), Spectral'in gövde metninde tonu, scrim'in
   bitki görselini ne kadar örttüğü, altın ışığın gücü ve nefes hızı, ay çipinin
   altın vurgusu.
2. **PR açılmadı, push edilmedi.** Mobile `feature/gorsel-esnetme-16`
   branch'inde commit'li ama `origin`'e gitmedi; kök `main` de `origin/main`'in
   1 commit önünde. İkisi de ürün sahibi onayı bekliyor.
3. **Keşif ızgarası ölçülmedi.** Bitki kartları 2 kolona (geniş ekranda 3)
   geçti; kart yüksekliği ve görsel en-boyu cihazda kontrol edilmeli.
4. **Uyuyan hatlar.** EK-C piksel ölçüm hattı (`measure-hero-contrast.py`,
   `hero-text-contrast`) ve EK-D krem şerit testi (`hero-strip-contrast`)
   `describe.skip` ile duruyor; `material.heroTextSafety` ve `heroStrip`
   token grupları da yerinde ama okunmuyor. Yerleşim geri dönerse açılır.
5. **Devralınan açık kalemler** (bu turda kapanmadı): gerçek blur (`expo-blur`
   bağımlılık onayı), Android'de gölge-tabanlı glow görünmüyor, zencefil
   görseli yayında değil.

### Sıradaki adım

**1. Ürün sahibi ekranı telefonda görür** (Ana Sayfa · Keşif · Bahçe · Sohbet)
ve yukarıdaki 1. maddeyi karara bağlar. Bu, "Görünür sonuç kuralı"nın bu turdaki
kapanışıdır ve diğer her şeyden önce gelir.
**2. Onay gelirse** `feature/gorsel-esnetme-16` push edilir ve PR açılır;
kök `main` de push edilir.
**3. Sonra** aşağıdaki "kalan 26 bitki görseli" işine geçilir — hero havuzu
bugün 9 bitkiyle sınırlı.

## "Işık Küresi" — Ana Sayfa (2026-11-12, ürün sahibi kararı)

İki aylık aradan sonraki ilk tur. **Hero karartma denemesi (A/B/C) kapandı ve
kazanan üçünden biri DEĞİL, yeni bir yön oldu.**

**TEŞHİS (yönü belirleyen cümle — ürün sahibi):** ekranın düz görünmesinin
sebebi hero değil **arka plandı**. Düz krem zemin atmosfer üretmiyordu.
"Dreamy" his fotoğraftan değil, **fotoğrafın içinde durduğu ortamdan** gelir.
Bu yüzden iş hero'dan ortama taşındı.

**Yeni kural (kanona işlendi):** (1) fotoğrafın rengine hiçbir renk eklenmez,
(2) hero'da karartma kullanılmaz, (3) atmosfer arka plan katmanından gelir.

**KAPSAM — yalnız Ana Sayfa.** Ürün sahibi açıkça "dört ekranı birden yapma;
önce bunu telefonda göreceğim" dedi. Keşif / Bahçe / Sohbet **değişmedi**: yeni
malzemeler opt-in (`Card tone="luminous"`, `Chip luminous`, `HomeAtmosphere`),
diğer üç tab `AmbientBackground` ve eski kart tonlarıyla kaldı.

**Depo durumu (ikisi de LOKAL — push ürün sahibi onayıyla):**

| Depo | Branch | Commit |
|---|---|---|
| Kök `wellness-app/` | `main` | `4e5e847` — kanon 15 §16.3 yeniden yazıldı (+ extract-hero-shadow UYKUDA notu) |
| `mobile/` | `feature/gorsel-esnetme-16` | `7e6db25` — uygulama (22 dosya, +1667/−1030) |

**Ne yapıldı.**
- **Atmosfer katmanı (yeni, en önemli parça)** — `HomeAtmosphere`: beş duraklı
  dikey renk geçişi (`#E3D9EB` → `#DCE5EE` → `#EFE2E4` → `#FAEDE2` → `#FDFAF7`)
  + %2.5 doku + **7 parıltı taneciği** (3-6px beyaz daire + yumuşak ışık
  gölgesi; dekoratif, a11y ağacından gizli, **hareketsiz**) + paralaks +
  çevresel tepki. Hale (~460px, beyazdan lilaya, kenarda tamamen şeffaf)
  küreye bağlı olduğu için hero'da çizilir.
- **Hero: ışık küresi** — tam genişlik fotoğraf paneli gitti. 236px daire
  (içinde fotoğraf, 2px beyaz kenar, üstten cam parlaklığı), 272/310px iki
  eşmerkezli halka (dıştaki soluk), 272'nin dışına altın-beyaz glow.
- **Yazı kürenin ALTINDA**, ortalı ve **koyu**: ad Cormorant 600 42px
  `#4A3B52` · bilimsel ad Cormorant italik 19px `#6B5874` · cümle Spectral
  15px `#5E4D68`. Açık zeminde koyu yazı olduğu için **kontrast sorunu kökten
  çözüldü** — scrim'e gerek kalmadı.
- **Kartlar kendi ışığını taşıyor** — 135° katmanlı gradient + 1px beyaz kenar
  + 26px köşe + lila-mor yumuşak gölge + üst kenar iç parlaklığı. Duygu/eylem
  çipleri aynı dilde. Söz kartı `grain` ile **parşömen dokusunu korur**
  (kanonun "söz kartında doku belirgin" maddesiyle çelişmesin).
- **Android notu uygulandı** — gerçek blur yok: cam efekti blur ile değil
  katmanlı gradient'le kuruldu, gölge `elevation` vermez (yarı saydam yüzeyde
  Android gölgesi köşe yuvarlamasını takip etmiyor; `tokenShadowStyle`).
  Halka glow'u da RN gölgesi değil **SVG radyal** — RN gölgesi yalnız iOS'ta
  görünüyordu.

**AA SAPMASI — kayıtlı ve bilinçli.** Ürün sahibi bilimsel ad için `#7A6484`
verdi; o değer atmosferin en koyu durağında **3.86:1** kalıyor ve 19px/400
WCAG "büyük metin" sayılmadığı için 4.5:1 eşiğini geçmiyor. "AA kontrast
korunur" aynı turun **değişmezler** listesinde olduğundan tonun hue değeri
**birebir** korunarak %12 koyultuldu (R:G:B oranı aynı: 0.924) → **`#6B5874`,
4.70:1**. Diğer iki renk verildiği gibi (ad 7.55:1, cümle 5.62:1). Hale ve
parıltı bileşiklenmiş hâlleri dahil ölçülen en kötü değer **4.68:1**.
*Ürün sahibi isterse tam `#7A6484`'e dönülür — o zaman AA değişmezi bu tek
öğe için bilinçli olarak esnetilmiş olur.*

**Deneme kodu SİLİNDİ** (ürün sahibi talimatı): `domain-ui/hero-trial.ts` ·
`material.heroTrial` token grubu · `domain-ui/herb-hero-shadow.json` ·
hero'nun `__DEV__` A/B/C düğmesi · token-gate'teki `hero-trial` istisnası
(12 → 11 denetimli istisna).
**Uykuda, silinmedi:** `material.heroAtmosphere`, `material.onPanel`,
`homeSpec.heroHeight` (280 — küre artık sabit ölçülü),
`scripts/extract-hero-shadow.py` (başlığına UYKUDA notu düşüldü).

**Kapılar (yeni):** `__tests__/hero-light-orb.test.ts` (geometri + "renk
eklenmez" kaynak denetimi — uyuyan token'lar geri sızarsa patlar) ·
`__tests__/home-atmosphere-contrast.test.ts` (AA, hale/parıltı bileşik
zeminleri dahil) · `__tests__/light-card-contract.test.ts` (malzeme değerleri +
Android elevation 0 + **opt-in kilidi**: diğer üç ekranın değişmediğini tutar).
`hero-scrim-contrast` uyuyan token **tazelik muhafızına** dönüştü.
`daily-herb-hero-contract`: "panel yüksekliği çağırandan gelir" sözleşmesi
"ölçü token'dan gelir" oldu.

**Yol üstünde yakalanan iki hata (kendi testlerimde):**
1. Kaynak-metin iddiaları hero'nun **açıklama yorumuna** takılıyordu — başlık
   "heroAtmosphere tüketilmez" diye yazdığı için ham metinde arama yapan iddia
   tam da bu belgelemeyi ihlal sayıyordu. `codeOnly()` ile yorumlar ayıklandı:
   iddialar artık koda bakıyor, belgeye değil.
2. "Hale zemini yalnız AÇAR, kontrastı düşüremez" iddiası **yanlıştı**:
   `haloMid` lila tonu stop0 ile neredeyse aynı parlaklıkta, %50 bileşiklenince
   zemin bir tık koyulaşıyor (beyaza kontrast 1.3644 → 1.3705). İddia daha
   güçlü ve doğru olanla değiştirildi: her olası bileşik zeminde **AA korunur**.

**Doğrulama (mobile):** `npx tsc --noEmit` temiz · `npm run lint` + token-gate
temiz · `npm test` **318 geçti / 25 uykuda** (2 suite `describe.skip`) ·
**Android paketi gerçekten derlendi** (Metro HTTP 200, 15 MB; yeni modüller
pakette, deneme kodu yalnız açıklama yorumunda kaldı).

**Ortam (iki aylık aradan sonra):** LAN dev sunucusu ayakta —
`exp://192.168.1.25:8081`. **Supabase DURAKLATILMIŞ:** proje hostname'i hiç
çözülmüyor (`yscrpnesaqzvojakirbr.supabase.co` → NXDOMAIN, internet çalışıyor),
`npm run db:check` 3 kontrolde `fetch failed`. Tazeleme **ürün sahibi
adımıdır**: management API token'ı depoda yok (`.env` yalnız URL + anon +
service_role), restore panelden yapılır. Ana Sayfa bundan **etkilenmez** —
B3 hero asla boş kalmaz (gömülü açılış bitkisi, ONAYLI zincir), ama bitki
**fotoğrafı Storage'dan geldiği için küre yer tutucu motifle çizilir**.

### Açık kalemler (bu tur)

1. **TELEFONDA GÖRÜLMEDİ — en öncelikli.** Ürün sahibi gözüyle karara
   bağlanacaklar: atmosfer geçişinin gücü, halenin ve parıltıların okunurluğu,
   kürenin ölçüsü (236px küçük mü), cam parlaklığının fotoğrafı yıkayıp
   yıkamadığı, 42px adın ağırlığı, ışıklı kartların zeminden ayrışması.
2. **Supabase duraklatılmış** — restore edilmeden hero fotoğrafı gelmiyor
   (yer tutucu motif çizilir). Panelden "Restore project".
3. **Hero bağlam çipleri kendi kararım** — ürün sahibi bu turda çipleri
   tariflemedi. Koyu gece hapı açık zeminde tek koyu leke kalıyordu, bu yüzden
   kartlarla aynı ışıklı malzemeye taşındı ("beyaz çip kullanılmaz" korunarak).
   Onaylanmazsa geri alınır.
4. **Diğer üç ekran eski dilde** — kasıtlı (ürün sahibi kararı). Beğenilirse
   aynı malzeme Keşif/Bahçe/Sohbet'e uygulanır, sonra Türkçe metin turu.
5. **PR açılmadı, push edilmedi** — ikisi de lokal, `origin`'in önünde.
6. **Devralınan açık kalemler:** gerçek blur (`expo-blur` onayı), kalan 26
   bitki görseli (hero havuzu 9 bitkiyle sınırlı), zencefil görseli yayında
   değil.

### Sıradaki adım

**1.** Ürün sahibi **Ana Sayfa'yı telefonda görür** ve yukarıdaki 1-3'ü karara
bağlar. ("Görünür sonuç kuralı"nın bu turdaki kapanışı.)
**2. Beğenilirse** aynı görsel dil Keşif · Bahçe · Sohbet'e uygulanır.
**3. Sonra** Türkçe metin turu.

## Sıradaki iş — kalan 26 bitki görseli (ürün sahibi kararı, 2026-09-02)

Hero katmansız hale gelince "büyülü his" TAMAMEN görselden geliyor; havuz da 9
bitkiyle sınırlı, yani kullanıcı ~9 günde bir aynı hero'yu görüyor. Bu yüzden
sıradaki oturum **kalan 26 bitki görseli** olacak — hem tekrarı kırar hem
ekranın karakterini belirler.

**Reçeteye eklenecek yeni kural (ürün sahibi):** mor-altın ışık · yumuşak odak ·
özne üst-orta bölgede.

**Sıra kararı:** ~~bu iş Keşif · Bahçe · Sohbet tab'larından ÖNCE yapılır~~ →
**2026-09-18'de değişti:** ürün sahibi dört ekranı kesintisiz giydirmeyi istedi,
üç tab görsel dile bağlandı (yukarıdaki blok). Kalan 26 görsel yine sıradaki iş
ama artık tab'ları beklettiği için değil, hero havuzunu genişlettiği için —
bugün hero 9 bitki arasında dönüyor. Reçete kuralı (mor-altın ışık · yumuşak
odak · özne üst-orta bölgede) yeni scrim'le de uyumlu: scrim üstü şeffaf
bıraktığı için özne üst-orta bölgede net kalır.

Not: A0 asset üretimi 2026-09-01'de durdurulmuştu; bu karar onu hero'ya bağlı
ve sınırlı bir kapsamla yeniden açar (26 görsel + zencefil açık kalemi).

## Current repository state
- Root repository: `wellness-app/` — tasarım arşiv temizliği `1a8a121` (superseded
  tasarım belgeleri + design-prova → `docs/archive/design-tarihce/`; kalıcı telif
  dosyası `docs/legal/ASSET-LICENSES.md` oluşturuldu)
- Mobile repository: `wellness-app/mobile/`
- Active mobile branch: `master` (feat/phase-3-core-components merge'lendi)
- Latest merged master: `1ee4019` — Görsel Kimlik P3 core components (PR #6, lokal
  squash — **push bekliyor**, ürün sahibi kendi komutuyla)
- Önceki: `6d8aa43` — Görsel Kimlik P2 glyph sistemi (PR #5, squash)
- Önceki kilometre taşları: P1 foundations `189a380` · Sprint 2.2A `bacfadf` ·
  Phase 1 `657a30d` · Home B1–B6 `5268064`
- Aktif dev build: EAS `d86c16fa` (commit 3f4739c; react-native-svg +
  lucide-react-native native dahil) — P2 sonrası native değişiklik yok,
  build geçerli
- Current Sprint: **Görsel Kimlik P3 (core components) MERGE'LENDİ (2026-07-27,
  PR #6)** · P2 glyph sistemi merge'lendi (PR #5) · P1 foundations merge'lendi
  (PR #4) · Sprint 2.2A kapandı (2026-07-18) · ACG paket yerleşimi tamam
  (2026-07-19, ADR §14) — sıradaki iş: Adım 6 (aşağıda) · paralel iş kolu:
  A0 asset üretimi (Batch-1, aşağıda madde 11)

## Completed
1. Phase 1 foundation T1–T15 + fiziksel cihaz kabulü
2. App shell, tokens, theme, primitives, dört sekmeli navigasyon
3. Günlük Pusula B1–B6 (`5268064`)
4. **Sprint 2.2A — Home Premium UI Refinement (`bacfadf`):**
   B3 hero mimarisi + gömülü Papatya açılış kartı · ambient arka plan ·
   haptics · iskeletler/sabit yükseklikler · MoonPhaseGlyph · B5 kaydet/paylaş ·
   Living World A5 dilimi · bileşen kontratları (docs/components/)
5. Sprint 2.2A fiziksel cihaz kabulü (2 tur, 2026-07-18): yeni dev build
   (expo-haptics + expo-linear-gradient) ile; 1. tur ambient bulgusu →
   GEÇİCİ ambient tonları derinleştirildi → 2. tur 9-10-11 GEÇTİ.
   Detay: `mobile/docs/HOME-DAILY-COMPASS-NOTES.md`
6. **Görsel Kimlik P1 — foundations (`189a380`, PR #4, 2026-07-22):**
   15 kilitleri altında token temeli (`tokens.json` + generated) · tipografi
   sistemi (Fraunces/Lora/Caveat/Playfair + system sans; `AppText` rol API'si,
   `text-tr` locale helper, `THIRD_PARTY_NOTICES.md` OFL kayıtları) ·
   surface/panel sistemi (`VisualPanel` — koyuluk yalnız panelde) ·
   `ScreenShell` + `screen-specs` · `AtmosphereProvider` · sözleşme
   bileşenleri (`ProTeaser`, `SymbolicReferenceNotice`, `HealthInformationNotice`,
   `AstrologyInterpretationNotice`) · `plant-safety` filtresi · glyphs ·
   12 test suite + `check-tokens` script'i · dev-gallery.
   **dev-gallery ürün sahibi kabulü (2026-07-22): fontlar Türkçe temiz, panel
   koyuluğu yalnız panelde / krom krem, sözleşme bileşenleri yerinde — GEÇTİ.**
7. **Görsel Kimlik P2 — glyph sistemi (`6d8aa43`, PR #5, 2026-07-22):**
   30 monoline SVG (05 §5 kilitli ağaç: 10 planet + 12 zodiac + 8 ay fazı) ·
   `GlyphSvg` tabanı (viewBox 24, stroke 1.5, currentColor, a11y sözleşmesi) ·
   dispatcher'lar (PlanetGlyph 02 §6 renkleri, ZodiacGlyph 3 mod,
   MoonPhaseDataGlyph) · `fourPhaseToGlyph` 4→8 köprüsü ·
   `resolveGlyphBreath` (1.012 ≤ maxScale 1.02; reduced-motion'da statik) ·
   02 §6-7 planet/zodiac token'ları · dev-gallery P2 vitrini + native yetenek
   kapısı (eski client teşhis ekranı — çökme dersi) · 8 yeni test suite
   (gerçek-SVG sanity dahil; toplam 19 suite / 159 test / 30 snapshot) ·
   bağımlılık: react-native-svg 15.15.4 (MIT) + lucide-react-native 1.25.0
   (ISC, kullanım Phase 3) — lisanslar THIRD_PARTY_NOTICES + ASSET-LICENSES §2b.
   **dev-gallery ürün sahibi kabulü (2026-07-22): 30 glyph doğru render — GEÇTİ.
   Karakter kararı: glyph'ler işlevsel monoline simge olarak KALIR; illüstratif
   zenginlik asset katmanının işidir (sanat-yönü kilidi).**
8. **Görsel Kimlik P3 — core components (`1ee4019`, PR #6, 2026-07-27):**
   Icon primitive emoji → Lucide SVG geçişi (`ICON_SOURCE='svg'`, API değişmedi,
   yeni native build gerekmedi; 14 UI ikonu, crystalBall→Orbit ürün kararı) ·
   AppHeader/BackButton/HeaderAction · SectionHeader · TabItem · Field iskeleti +
   TextField/TextArea/SearchField (04 §18 durum matrisi) · FilterChip ·
   InlineNotice (4 ton) · PlantCard (4 varyant, bilimsel ad kilidi 07 §6) ·
   LoadingState · 3 yeni test suite (toplam 22 suite / 183 test / 30 snapshot) ·
   dev-gallery P3 vitrini.
   **dev-gallery ürün sahibi kabulü (2026-07-27): tüm bileşenler + etkileşimler
   çalışıyor — GEÇTİ.**

## Open items
1. **TalkBack kabul turu (madde 12)** — ertelendi; sonraki cihaz turunda.
2. **`public.quotes` tablosu + seed (launch-blocker #3):** `content/soz-havuzu.json`
   kök seed pipeline'ına eklenecek; mobil B5 kod yolu hazır, tablo gelince
   kendiliğinden açılır. Söz mikro-eylem cihaz testi (madde 7) buna bağlı.
3. **Haptic his ayarı → Görsel Kimlik (Faz 6):** titreşim çalışıyor ama çok
   minimal bulundu; şiddet/his ayarı Görsel Kimlik sprintinde.
4. **Türkçe metin cilası → Görsel Kimlik sprintiyle birlikte:** ana sayfa
   cümle düşüklükleri (`mobile/src/content/home-copy.ts`).
5. **Nihai ambient/palet tonları Faz 6'da** (bugünkü hex'ler GEÇİCİ);
   timeOfDay saat dilimleri de GEÇİCİ (theme-provider).
6. Favoriler liste ekranı · R1.5 görsel söz paylaşım şablonu · çevirmeli
   kart (GS-1=b) — ayrı onaylı iş kalemleri.
10. **Görsel Kimlik P3 sonrası kalanlar (13 faz planı, P4+):** ekran/bileşen
    migrasyonu hâlâ açık (ekranlar legacy `Spacing`/tema yolunda; glyph'lerin ve
    P3 bileşenlerinin ekran adaptasyonu Phase 4 Home retrofit'inde —
    `domain-ui/moon-phase-glyph` ve `PLANET_GLYPH` Unicode'u o zamana dek
    yerinde) · ~~UI ikon geçişi~~ TAMAM (P3, `1ee4019`) · **ay fazı: 8 SVG
    HAZIR (P2, `6d8aa43`); veri genişlemesi (4→8 faz) Adım 6 astro-core'da —
    `fourPhaseToGlyph` köprüsü o güne dek arayüzü 4 doğru fazda tutar** ·
    production paywall ekranı (`ProTeaser` yalnız contract).
11. **A0 asset üretimi — Batch-1 (2026-07-27):** fal hesabı 2026-07-25'ten beri
    kilitli ("Exhausted balance", destek yanıtı bekleniyor) → üretim
    **Replicate'e taşındı** (`fofr/sdxl-multi-controlnet-lora`, KarrasDPM,
    edge_canny 0.25, seed 666; fal script'leri duruyor, kilit açılırsa geri
    dönülebilir). ControlNet ağırlığı farklı (union → dedike canny) →
    mini-kalibrasyon partisi olarak üretildi. **12/12 üretildi (~$0.20):
    9 PASS (melisa/adaçayı/kantaron şerhli) · 3 REVİZE (zencefil rizom
    morfolojisi — form kararı ürün sahibinde; aynısefa seyrek petal;
    atkuyruğu iğnemsi halka dallar eksik).** Kontak sayfası sunuldu; PASS
    onayı + revize turu sonrası kalan 24 bitkiye geçilecek. Çıktılar çalışma
    klasöründe, repoya girmedi (A0 brief §10).
    **Güncelleme 2026-08-27/28 (rekonstrüksiyon):** Batch-1 çıktıları Temp
    temizliğinde kaybolmuştu; kalıcı staging `Yedekler\wellness-assets\`
    (A0 §13) kurulup 12/12 yeniden üretildi ve ürün sahibi imzasıyla mühürlendi
    (`owner-signoff`). Zencefil REV4: Naturalis/Bernecker CC0 suluboya referansı,
    seed 333 · cond 0.45 (§12.1c rizom şerhi geçerli). Karahindiba: REV3 Köhler
    yan-profil kırpım seed 222 seçildi; REV4 CC0 fotoğraf denemesi (Beechview)
    seri diline uygun kazanan vermedi — karar gerekçesi metadata `reviewNote`.
    Aşama 2 (bucket `botanicals` + `image_path/image_version`, migration 0007
    canlı) yükleme adımı ürün sahibinde; Aşama 3 `HerbImage` mobil PR #7.
    **Yöntem değişikliği (2026-08-28, ürün sahibi):** zencefil + karahindiba
    için AI üretimi bırakıldı; CC0 kaynak doğrudan işlenir (`process-direct.py`,
    ASSET-LICENSES §4d, `aiGenerated:false`). Karahindiba: Beechview 02 (CC0
    fotoğraf) işlenmiş sürüm **onaylı** (3/4 açı kabul edilmiş sınır). Zencefil:
    CC0 yetişen-bitki fotoğrafı bulunamadı (Commons 2 tur + Commons-dışı 1 tur),
    Naturalis suluboya adayı seri diline uymadı → **yayında değil, 10 §11 yer
    tutucu**. Batch-1 **11/12 kartla KAPANDI (2026-08-28):** bucket `botanicals`
    public, `herbs.image_path/image_version` 11 satır canlı, `npm run
    db:check:images` GEÇTİ; ASSET-LICENSES §4 `approvedBy` mühürlü,
    `content/bitki-gorselleri.json` 11 kayıt. Aşama 3 (`HerbImage` + dev-gallery
    gerçek kartlar) mobil PR #7; kök script/doküman PR #1 — ikisi merge bekliyor.
    **AÇIK KALEM — zencefil görseli:** kalan 25 bitkiyle birlikte yeniden ele
    alınır; hedef CC0/PD fotoğraf (yeşil kamışsı sap + iki sıralı mızrak yaprak),
    doğrudan işleme hattından geçer. İşlenmiş suluboya adayı staging'de saklı.
7. **Adım 6/7 sırası KİLİTLİ:** önce astro-core+motor, golden fixture'lar
   yeşil, SONRA ACG (Adım 7 komutu acg-spec §8 sonunda).
8. **MapTiler:** Free plan ticari kullanım için DEĞİL → lansman öncesi Flex
   plana geçiş + attribution kontrolü (acg-spec §5; ADR §14 kalıcı kısıt).
9. **KVKK/GDPR:** doğum verisi + Claude API yurt dışı aktarımı için nitelikli
   avukat onayı yayın-öncesi listede (rapor RQ7; ADR §14 kalıcı kısıt).

## Yayın öncesi (launch-checklist eki — ana liste: roadmap Phase 9)
- KVKK aydınlatma + açık rıza metni (doğum verisi, yurt dışı aktarım) — avukat teyidi
- App Store 4.3(b) riski: fark anlatısı hazır olsun (bütünsel wellness ≠ salt astroloji);
  web-app fallback planı çekmecede
- MapTiler ticari plan + harita attribution kontrolü
- (Roadmap Phase 9'daki mevcut kalemler: TR metin polisajı, "esinlenmiştir"
  görünürlüğü, kriz kaynakları teyidi, disclaimer denetimi, AI-görsel lisans teyidi)

## Next work (sıra, ürün sahibi talimatı 2026-07-18/19)
1. **Adım 6 — Astro-core + in-house natal/transit motoru + LLM context builder.**
   Spec: `specs/astro-engine-spec.md`. Claude Code'a komut (plan mode):
   > "Adım 6'ya geç: astro-engine-spec.md'yi oku ve uygula — ortak astro-core +
   > in-house natal/transit motoru + LLM context builder. Plan mode'da önce
   > planı sun, onayımı bekle. Golden fixture'lar geçmeden Sohbet
   > entegrasyonuna geçme."
2. **Adım 7 — Astrokartografi modülü** (Adım 6 fixture'ları yeşil OLMADAN başlama).
   Spec: `specs/acg-spec.md`. Claude Code'a komut (plan mode):
   > "Adım 7'ye geç: acg-spec.md'yi oku ve uygula. Plan mode'da planı sun,
   > onayımı bekle. 12 kenar-durum fixture'ı geçmeden harita katmanına geçme."
3. **plant-safety zip'i yalnız ürün sahibi "başla" deyince açılır** (Adım 6/7'den
   bağımsız ayrı iş — aynı branch/commit'te karıştırılmaz).
