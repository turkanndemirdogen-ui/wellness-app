# 15 — PRODUCT LOCKS & VISUAL OVERRIDES

**Belge durumu:** HIGHEST-PRIORITY CANONICAL OVERRIDE  
**Sürüm:** 1.2  
**Tarih:** 2026-07-21 · son revizyon 2026-11-12  
**Hedef:** React Native + Expo + TypeScript

> **Okuma sırası (2026-09-18):** gövde (§1–§16) → EK-A…EK-D → **§16 GÖRSEL
> ESNETME**. En sondaki blok en yenisidir ve çakışmada kazanır. Gövdedeki ve
> eklerdeki çelişen maddeler `superseded by §16` diye işaretlendi.

> **REVİZYON 2026-11-12 — "IŞIK KÜRESİ" (ürün sahibi kararı):** §16.3'ün hero
> bölümü **yeniden yazıldı**. Mor-gece scrim tarifi geçersizdir; yeni kural üç
> maddedir — (1) fotoğrafın rengine hiçbir renk eklenmez, (2) hero'da karartma
> kullanılmaz, (3) atmosfer arka plan katmanından gelir. Kapsam **yalnız Ana
> Sayfa**; Keşif/Bahçe/Sohbet bu turda değişmedi (bkz. §16.3 kapsam uyarısı).

## 1. Öncelik kuralı

Bu belge, `00–14` arasındaki tüm tasarım belgelerinin üzerinde çalışır. Çelişki halinde bu belge geçerlidir.

**BİLİNÇLİ DEĞİŞİKLİKLER:**
- 5 tab önerisinin iptali
- Inter’in ana body fontu olmaktan çıkarılması
- genel UI yüzeylerinin gece koyulaştırılmasının iptali
- toksik bitkilerin ürün envanteri ve öneri zincirinden dışlanması
- Free/Pro teaser desenlerinin zorunlu hale getirilmesi

## 2. Sabit platform ve bilgi mimarisi

Platform: React Native + Expo + TypeScript.

Ana navigasyon yalnızca dört tab içerir:

1. Ana Sayfa
2. Keşif
3. Bahçe
4. Sohbet

```ts
type MainTab = 'home' | 'explore' | 'garden' | 'chat'
```

Mood, Cycle, Skin Care, Journal, Astrology, Rituals, Plants/Herbal Library, Profile, Settings, Saved ve Pro yalnızca alt ekranlardır. Yeni ana tab oluşturulamaz.

## 3. Ana görsel kimlik

Ana uygulama kromu açık krem-pudra kalır:

- warm cream
- pearl
- powder blush
- pale stone
- soft parchment
- muted sage
- soft celestial blue

Koyuluk yalnızca:
- hero görsel paneli
- ritual cover
- astrology chart paneli
- garden dusk vignette
- night illustration
- modal içindeki görsel alan
- image-backed teaser

içinde kullanılabilir.

> **superseded by §16 (2026-09-18):** yukarıdaki liste GENİŞLETİLDİ. Koyu /
> atmosferik yüzey artık hero'da ve görsel ağırlıklı bölümlerde de
> kullanılabilir. Aşağıdaki cümle ise AYNEN geçerlidir ve §16'nın da
> dokunmadığı sınırdır.

Navigation, forms, journal editor, settings, legal, long-form text ve ana background koyulaştırılamaz.

## 4. Kesin renk tokenları

```ts
export const chrome = {
  background: '#F8F2EC',
  backgroundAlt: '#FCF8F4',
  surface: '#FFFDFC',
  surfaceTint: '#F5ECE7',
  powder: '#EFD9DD',
  parchment: '#F6EEE4',
  stone: '#E7E0D8',
  border: '#D8CEC5',
  textPrimary: '#2E2926',
  textSecondary: '#625954',
  textMuted: '#827771',
} as const

export const botanical = {
  sage: '#879A7A',
  moss: '#687655',
  fern: '#55735D',
  eucalyptus: '#78968B',
  olive: '#8D8A58',
  bark: '#765B49',
  ochre: '#B68943',
  terracotta: '#A45F48',
  calendula: '#D9982F',
  borage: '#4D78A6',
  hypericum: '#D2B42C',
} as const

export const celestial = {
  moon: '#A9B8C2',
  sky: '#7C9DB3',
  dusk: '#65728D',
  indigo: '#4B5374',
  violet: '#827394',
  plum: '#67505F',
  gold: '#C5A260',
  copper: '#A66F52',
} as const

export const visualPanels = {
  dusk: '#3F4A5D',
  night: '#222B38',
  ritual: '#31303D',
  astrology: '#293346',
  gardenNight: '#26392F',
} as const
```

`visualPanels` tokenları ana screen background olarak kullanılamaz.

## 5. Tipografi kilidi

> **superseded by §16 (2026-09-18):** aşağıdaki `fontRoles` tablosu tarihseldir
> (önce EK-B, sonra §16.2 değiştirdi). Aktif tablo **§16.2**'dedir:
> Cormorant Garamond 600 / Spectral 400-500 / Cormorant italic / Caveat.
> Bu bölümün KURALLARI — Türkçe karakter zorunluluğu, `tr-TR` locale dönüşümü,
> rol disiplini, Caveat'ın yalnız kısa sözde kullanımı — aynen geçerlidir.

Font rolleri:

```ts
export const fontRoles = {
  display: 'Fraunces',
  reading: 'Lora',
  quote: 'Caveat',
  ceremonial: 'Playfair Display',
  ui: 'System',
} as const
```

- Fraunces: hero, screen title, section title, plant common name, ritual title
- Lora: journal prompt, editorial article, plant lore, reflective paragraph
- Caveat: yalnız kısa söz; maksimum 32 kelime ve 2 satır
- Playfair Display: nadir premium/ceremonial vurgu; ekran başına maksimum bir kullanım
- System sans: controls, metadata, forms, navigation

`Fraunces + Inter only` kararı iptal edilmiştir.

Türkçe karakter desteği zorunludur:

```text
Ç ç Ğ ğ İ ı Ö ö Ş ş Ü ü
```

Locale dönüşümü:

```ts
text.toLocaleUpperCase('tr-TR')
text.toLocaleLowerCase('tr-TR')
```

## 6. Global ölçü tokenları

```ts
export const layout = {
  screenPadding: 20,
  compactScreenPadding: 16,
  topPadding: 16,
  sectionGap: 28,
  denseSectionGap: 20,
  cardGap: 12,
  largeCardGap: 16,
  inlineGap: 8,
  heroRadius: 24,
  cardRadius: 16,
  compactRadius: 12,
  buttonHeight: 48,
  touchTarget: 44,
} as const
```

Her ekran şu sözleşmeyi içermelidir:

```ts
type ScreenVisualSpec = {
  screenId: string
  backgroundHex: string
  surfaceHex: string
  accentHex: string
  visualPanelHex?: string
  horizontalPadding: number
  topPadding: number
  sectionGap: number
  cardGap: number
  heroHeight?: number
  cardRadius: number
  panelRadius: number
  motionLevel: 'M0' | 'M1' | 'M2' | 'M3'
  maxAnimatedElements: 0 | 1 | 2
}
```

## 7. Ana ekran spesifikasyonları

### Ana Sayfa

```ts
export const homeSpec = {
  screenId: 'home',
  backgroundHex: '#F8F2EC',
  surfaceHex: '#FFFDFC',
  accentHex: '#879A7A',
  visualPanelHex: '#3F4A5D',
  horizontalPadding: 20,
  topPadding: 16,
  sectionGap: 28,
  cardGap: 12,
  heroHeight: 280,
  cardRadius: 16,
  panelRadius: 24,
  motionLevel: 'M1',
  maxAnimatedElements: 2,
} as const
```

Sıra:
1. Tarih + moon chip
2. Daily plant hero
3. Mood shortcut
4. Daily celestial insight
5. Slot ladder
6. Free/Pro teaser
7. Save/share

### Keşif

```ts
export const exploreSpec = {
  screenId: 'explore',
  backgroundHex: '#FCF8F4',
  surfaceHex: '#FFFDFC',
  accentHex: '#7C9DB3',
  visualPanelHex: '#293346',
  horizontalPadding: 20,
  topPadding: 16,
  sectionGap: 32,
  cardGap: 16,
  heroHeight: 220,
  cardRadius: 16,
  panelRadius: 24,
  motionLevel: 'M1',
  maxAnimatedElements: 1,
} as const
```

### Bahçe

```ts
export const gardenSpec = {
  screenId: 'garden',
  backgroundHex: '#F6EEE4',
  surfaceHex: '#FFFDFC',
  accentHex: '#687655',
  visualPanelHex: '#26392F',
  horizontalPadding: 16,
  topPadding: 12,
  sectionGap: 24,
  cardGap: 12,
  heroHeight: 360,
  cardRadius: 16,
  panelRadius: 24,
  motionLevel: 'M1',
  maxAnimatedElements: 2,
} as const
```

### Sohbet

```ts
export const chatSpec = {
  screenId: 'chat',
  backgroundHex: '#F8F2EC',
  surfaceHex: '#FFFDFC',
  accentHex: '#827394',
  visualPanelHex: '#31303D',
  horizontalPadding: 16,
  topPadding: 12,
  sectionGap: 20,
  cardGap: 10,
  cardRadius: 16,
  panelRadius: 20,
  motionLevel: 'M0',
  maxAnimatedElements: 0,
} as const
```

## 8. Alt ekran spesifikasyonları

### Mood

```ts
{
  backgroundHex: '#FCF8F4',
  surfaceHex: '#FFFDFC',
  accentHex: '#78968B',
  horizontalPadding: 20,
  sectionGap: 24,
  heroHeight: 180,
  cardRadius: 16,
  motionLevel: 'M2',
  maxAnimatedElements: 1
}
```

### Cycle

```ts
{
  backgroundHex: '#F8F2EC',
  surfaceHex: '#FFFDFC',
  accentHex: '#A45F48',
  visualPanelHex: '#4B5374',
  horizontalPadding: 20,
  sectionGap: 24,
  heroHeight: 220,
  cardRadius: 16,
  motionLevel: 'M1',
  maxAnimatedElements: 1
}
```

### Skin Care

```ts
{
  backgroundHex: '#FCF8F4',
  surfaceHex: '#FFFDFC',
  accentHex: '#78968B',
  horizontalPadding: 20,
  sectionGap: 24,
  heroHeight: 180,
  cardRadius: 16,
  motionLevel: 'M0',
  maxAnimatedElements: 0
}
```

### Journal

```ts
{
  backgroundHex: '#F6EEE4',
  surfaceHex: '#FFFDFC',
  accentHex: '#765B49',
  horizontalPadding: 20,
  sectionGap: 24,
  cardRadius: 16,
  motionLevel: 'M0',
  maxAnimatedElements: 0
}
```

### Plants

```ts
{
  backgroundHex: '#F8F2EC',
  surfaceHex: '#FFFDFC',
  accentHex: '#879A7A',
  horizontalPadding: 20,
  sectionGap: 24,
  heroHeight: 260,
  cardRadius: 16,
  motionLevel: 'M1',
  maxAnimatedElements: 1
}
```

### Astrology

```ts
{
  backgroundHex: '#FCF8F4',
  surfaceHex: '#FFFDFC',
  accentHex: '#65728D',
  visualPanelHex: '#293346',
  horizontalPadding: 20,
  sectionGap: 24,
  heroHeight: 260,
  cardRadius: 16,
  motionLevel: 'M1',
  maxAnimatedElements: 1
}
```

### Rituals

```ts
{
  backgroundHex: '#F8F2EC',
  surfaceHex: '#FFFDFC',
  accentHex: '#C5A260',
  visualPanelHex: '#31303D',
  horizontalPadding: 20,
  sectionGap: 24,
  heroHeight: 280,
  cardRadius: 16,
  motionLevel: 'M3',
  maxAnimatedElements: 2
}
```

## 9. Motion kilidi

```ts
export const motionLimits = {
  maxScale: 1.02,
  pressScale: 0.98,
  maxAnimatedElementsPerScreen: 2,
} as const
```

- Ekran başına maksimum 1–2 animasyonlu öğe
- Ambient duration: 8–16 saniye
- Responsive duration: 160–300ms
- Ceremonial duration: 3–5 saniye

Reduced Motion açıkken tüm ambient hareketler tamamen durur.

## 10. Erişilebilirlik

- Normal text: WCAG AA, minimum 4.5:1
- Large text: minimum 3:1
- Essential icon: minimum 3:1
- Touch target: minimum 44×44
- Durumlar yalnız renkle anlatılmaz
- Dynamic Type desteklenir
- Caveat kritik metinde kullanılmaz
- Koyu visual panel üstünde scrim zorunludur

## 11. Toksik bitki güvenlik kilidi

Datura, Atropa belladonna, Aconitum, Digitalis, Ricinus communis, Nerium oleander, Conium maculatum ve benzeri yüksek riskli toksik bitkiler yalnızca tarihsel, kültürel, sanatsal, sembolik veya estetik referans olabilir.

Toksik bitkiler:

- ürün envanterine giremez
- kişisel öneriye giremez
- ritüel bileşeni olamaz
- Garden collectible olamaz
- tüketim/uygulama CTA’sı alamaz
- affiliate ürüne bağlanamaz
- doz veya kullanım talimatı içeremez

UI etiketi:

```text
Tarihsel / sembolik referans
Kullanım önerisi değildir
```

## 12. Sağlık dili

Yasak:

- tedavi eder
- iyileştirir
- önler
- tanı koyar
- doz
- reçete
- kesin etki
- garantili sonuç

Kullanılabilir:

- geleneksel olarak ilişkilendirilir
- destekleyici bağlamda ele alınır
- bazı kullanıcılar tarafından rahatlatıcı bulunabilir
- profesyonel değerlendirme gerekebilir
- kanıt düzeyi sınırlıdır

## 13. Astroloji dili

Yasak:

- kesin kader
- olacak
- yaşayacaksın
- ruh eşi kesinliği
- kesin sonuç
- evlilik/ayrılık/ölüm kesinliği

Kullanılabilir:

- temayı vurgulayabilir
- farkındalık alanı açabilir
- şu konuya dikkat çekebilir
- içgörü amacıyla değerlendirilebilir
- kesin öngörü değildir

## 14. Free / Pro teaser

İlk anlamlı sonuç ücretsizdir.

```ts
type ProTeaserProps = {
  title: string
  preview: string
  lockedDetailCount?: number
  ctaLabel: string
  visualPanel?: boolean
}

export const proTeaser = {
  backgroundHex: '#FFFDFC',
  accentHex: '#C5A260',
  borderHex: '#D8CEC5',
  lockedPanelHex: '#31303D',
  radius: 16,
  padding: 16,
  gap: 12,
} as const
```

Kurallar:

- Sonucun tamamını kilitleme
- Aynı viewportta maksimum 1 teaser
- Teaser ekranı domine etmez
- CTA dürüst ve nettir
- Sahte blur ile manipülasyon yok
- Free/Pro farkı işlevsel olarak açıklanır

## 15. Claude Code bağlayıcı özeti

Claude Code:

1. Ana tab sayısını 4 olarak korur.
2. Mood/Cycle/Skin/Journal için tab oluşturmaz.
3. Ana UI kromunu açık krem-pudra tutar.
4. ~~Koyu renkleri yalnız visual panel tokenlarından kullanır.~~ →
   **superseded by §16.1/1**: hero ve görsel ağırlıklı bölümler de koyu
   olabilir; `visualPanels` hâlâ screen background OLAMAZ.
5. ~~Fraunces/Lora/Caveat/Playfair rollerini korur.~~ →
   **superseded by §16.2**: Cormorant Garamond / Spectral / Caveat.
6. Türkçe karakter desteğini test eder.
7. Her ekran için açık HEX ve spacing spec kullanır.
8. Toksik bitkileri envanter ve öneri zincirinden dışlar.
9. Tıbbi iddia ve doz dili üretmez.
10. Astrolojide kesin kader dili üretmez.
11. Free/Pro teaser desenlerini component ve screen contractlarına ekler.
12. Reduced Motion’da tüm ambient hareketleri durdurur.
13. Bu belgeyi `00–14` üzerinde en yüksek öncelikli kaynak kabul eder.

## 16. Kilitlenen karar (2026-07-21)

> **Kısmen superseded by §16 GÖRSEL ESNETME (2026-09-18).** İşaretli iki madde
> değişti; geri kalan beşi aynen kilitlidir. (Numara çakışması bilinçlidir:
> gövde bölümünün numarası korundu, yeni karar seti belgenin SONUNDA ayrı bir
> blok olarak yaşıyor.)

Tasarım sistemi:

- 4 sabit tab
- açık krem-pudra krom *(krom açık; ama koyuluk artık hero'da da yaşayabilir — §16.1/1)*
- ~~koyuluk yalnız görsel panellerde~~ → **superseded by §16.1/1**
- ~~Fraunces/Lora/Caveat/Playfair rol sistemi~~ → **superseded by §16.2**
  (Cormorant Garamond / Spectral / Caveat)
- kesin ekran tokenları
- minimal ve durdurulabilir motion
- toksik bitkiler için tam ürün dışlama
- güvenli sağlık ve astroloji dili
- Free/Pro teaser desenleri

ile kilitlenmiştir.

---

# EK-A — "BÜYÜLÜ" HERO YÖNÜ (2026-09-02, ürün sahibi kararı)

**Durum (2026-09-18 notu):** EK-D bu eki geçersiz kılmıştı; **§16 GÖRSEL
ESNETME EK-D'yi geçersiz kıldı** ve EK-A'nın beş maddesi (tam genişlik hero,
yükseklik tabanı, zemin tonlaması, yarı saydam kart, koyu panel üstü metin
renkleri) yeniden YÜRÜRLÜKTE. Yalnız scrim'in biçimi §16.3'ten okunur.

Bu ek belgenin GÖVDESİNİ değiştirmez; §3-§7'nin Ana Sayfa hero
katmanına uygulanışını genişletir ve genişlemenin sınırını çizer. Ürün sahibi
"Büyülü" (C) yönünü onayladı: hero düz/açık dil yerine dreamy-sinematik olacak.

## A.1 Düzeltme — koyu hero scrim zaten izinliydi

Karar "koyuluk yalnız VisualPanel'de" kuralını genişletiyor gibi sunuldu; ancak
**§3 zaten "hero görsel paneli"ni koyuluğa izinli yerler arasında sayıyor.**
Atmosferik scrim taşıyan hero, mevcut kanona AYKIRI DEĞİLDİ. Bu ekin genişlettiği
şey scrim'in kendisi değil, aşağıdaki beş maddedir.

## A.2 Genişleyen beş madde

1. **Koyu panel üstü metin renkleri.** §5 ve §10 yalnız açık krom üstü metni
   tanımlıyordu. Hero artık metni doğrudan koyu scrim üzerinde taşıyor; bunun
   için `material.onPanel` grubu eklendi: `primary` ve `secondary` 02 §12
   "Text colors — Dark" tablosundan BİREBİR, `lilac` (#CBBEDA) bilimsel ad için
   `celestial.violet`ten türetildi. Bu renkler KROMA sızamaz — yalnız hero
   görsel katmanında geçerlidir.
2. **Hero tam genişlik.** §6 `screenPadding: 20` ekran kolonunu tanımlar; hero
   artık bu kolondan negatif marjla taşıp ekran kenarına dayanır. Köşe
   yuvarlaması yalnız ALT iki köşededir (üst kenar ekranla birleşir).
3. **Hero yüksekliği taban oldu.** §7 `heroHeight: 280` artık sabit değil
   TABAN'dır: panel `max(280, ekran yüksekliği × 0.40)` kadar yer kaplar.
   Spec token'ı değişmedi; ekran onu alt sınır olarak okur.
4. **Ekran zemini düz renk değil.** §7 `backgroundHex: '#F8F2EC'` korunuyor ama
   üzerine çok hafif lila-krem dikey geçiş (`material.ambientTint`) ve %2.5
   tanecik dokusu (04 §17.2) biniyor. Bu bir TONLAMA'dır, koyulaşma değil:
   krom açık kalır.
5. **Standart kart yüzeyi yarı saydam.** §4 `chrome.surface (#FFFDFC)` artık
   kartlarda 0.88 alfa ile (glass mist tint'i) ve ince altın saç çizgisiyle
   kullanılıyor; zemin tonlaması kartın altından hafifçe okunur.

Ayrıca Ana Sayfa sekmesinde navigasyon başlık çubuğu KAPATILDI: hero ekranın en
üstünden başlar, başlığın taşıdığı bağlam (tarih + ay çipi) panelin içine indi.
Diğer sekmeler başlıklı ve açık kalır.

## A.3 Değişmeyen sınır

Aşağıdakiler bu ekle **genişlemedi** ve genişletilemez:

- Navigation (tab bar), form yüzeyleri, journal editörü, settings, legal ve
  uzun okuma yüzeyleri **açık krem-pudra** kalır (§3).
- `visualPanels` token'ları hâlâ screen background olamaz (§4); hero scrim'i
  ayrı bir token grubudur (`material.heroAtmosphere`) ve yalnız hero görsel
  katmanında tüketilir.
- Dört sabit tab (§2), font rol sistemi (§5), motion sınırları (§9) ve
  erişilebilirlik eşikleri (§10) aynen geçerlidir.
- **§10 AA eşiği hero'da da geçerlidir:** scrim'in alt durağı 0.90 opaklıktadır;
  adın oturduğu bantta kontrast alttaki görselden bağımsız hesaplanır ve
  `__tests__/contrast-aa.test.ts` en kötü hâli (beyaz görsel) test eder.

## A.4 Uygulandığı yer

`mobile/src/domain-ui/daily-herb-hero.tsx` (panel) ·
`mobile/src/design-system/tokens/tokens.json` → `material.heroAtmosphere`,
`material.onPanel`, `material.ambientTint`, `material.texture`,
`material.borderTone.gold` · `theme/semantic.ts` (semantic eşleme) ·
`components/ambient-background.tsx` (zemin tonlaması + doku) ·
`components/card.tsx` (yarı saydam yüzey + altın kenar + parşömen dokusu).

---

# EK-B — TİPOGRAFİ SİSTEMİ DEĞİŞİMİ (2026-09-02, ürün sahibi kararı)

**Durum:** ~~AKTİF~~ → **superseded by §16.2 (2026-09-18)**: B.1'in rol tablosu
(Cinzel + Jost) yerini Cormorant Garamond + Spectral'e bıraktı ve B.5'in açık
kalemi böylece kapandı. B.2 (Fraunces/Lora/Playfair çıkarıldı), B.3 (display
≥20px alt sınırı) ve B.4 (Türkçe kapsam TTF cmap'ten doğrulanır) **aynen
geçerlidir** — yalnız aileler değişti.

Bu ek §5'in **font ailesi tablosunu değiştirir**; §5'in kuralları
(Türkçe karakter zorunluluğu, `tr-TR` locale dönüşümü, rol disiplini, Caveat'ın
yalnız kısa sözde kullanımı) aynen geçerlidir. Çelişki halinde bu ek uygulanır.

## B.1 Yeni rol tablosu

```ts
export const fontRoles = {
  display: 'Cinzel',      // Cinzel 600
  body:    'Jost',        // Jost 400
  ui:      'Jost',        // Jost 500
  sci:     'Jost Italic', // Jost 400 italic
  quote:   'Caveat',      // Caveat 500 — korundu
} as const
```

| Rol | Aile / kesim | Kural |
|---|---|---|
| `display` | Cinzel 600 | **YALNIZCA ≥20px**, en fazla **2 satır**, `letterSpacing 0.03em`. Kullanım: hero bitki adı, ekran başlıkları, bölüm başlıkları. Buton, form, kart altyazısı ve uzun metinde **KESİNLİKLE** kullanılmaz. |
| `body` | Jost 400 | Minimum **15px**, `lineHeight 1.7`. Editoryal paragraf, bitki cümlesi, gövde metni. |
| `ui` | Jost 500 | Tab bar, buton, çip, form etiketi. |
| `sci` | Jost 400 italic | Bilimsel ad. **Hiçbir kart varyantında gizlenmez** (07 §6 kilidi sürüyor). |
| `quote` | Caveat 500 | Yalnız kısa söz: maksimum 32 kelime, 2 satır (§5 kuralı korundu). |

## B.2 Çıkarılanlar

- **Fraunces** ve **Lora** token haritasından çıkarıldı; hiçbir variant'ta ve
  hiçbir eski `Text role` alias'ında kalmadı (test: `typography-role-mapping`).
- **Playfair Display** kaldırıldı: `ceremonial` variant'ı hiçbir yüzeyde
  kullanılmıyordu, splash font bütçesini boşuna tüketiyordu. `ceremonial`
  variant'ı korundu ama artık Cinzel 400'e bakar.
- `Fraunces + Inter only` kararı zaten §5'te iptal edilmişti; Inter hâlâ yok.

## B.3 Cinzel alt sınırı — bilinçli sapma

Cinzel 20px altında oranlarını kaybediyor. Eski `Text role` alias'ındaki
`heading.s` (16px) bu yüzden display ailesine **giremez** ve `ui` ailesine
(Jost 500) düşürülür. Kural hem çalışma anında (`__DEV__` uyarısı) hem testte
(`typography-role-mapping` → "display ailesi 20px altında kullanılamaz")
bağlanmıştır.

## B.4 Türkçe kapsam — kabul kriteri ve nasıl doğrulandığı

Ürün sahibi kabul kriteri: *"Öksürük Otu Çiçeği" ve "Şeytan Pençesi" hem
başlıkta hem gövdede doğru render olmalı; harfler sistem yedeğine düşerse
fontun TTF'i genişletilmiş latin içermiyor demektir.*

Doğrulama yapısal varsayımla değil, **yüklenen TTF dosyalarının cmap tablosu
okunarak** yapılır (`__tests__/turkish-font-characters.test.ts`). Yüklenen beş
kesimin (Cinzel 400/600, Jost 400/500/400-italic) ve Caveat 500'ün hepsinde
`Ç ç Ğ ğ İ ı Ö ö Ş ş Ü ü` **tam** kapsanıyor; `Â â Î î Û û` de mevcut. Font
paketi sürümü değişip kapsam daralırsa test kırmızıya döner.

## B.5 Açık kalem — Cinzel'in küçük harf karakteri

Cinzel, Roma yazıtlarından türemiş bir **majüskül** ailesidir: küçük harfleri
gerçek minüskül değil, **küçük büyük harf (small caps)** biçimindedir. Yani
"Papatya" ekranda büyük harf ritmiyle okunur. Bu, 03 §7.1'in "tamamı uppercase
yasak" kuralına metin dönüşümüyle DEĞİL, fontun kendi karakteriyle yaklaşan bir
görünümdür — `textTransform` uygulanmıyor, metin olduğu gibi yazılıyor.
Ürün sahibi telefonda görüp onaylamalı; istenmezse display ailesi minüskülü olan
bir majüskül-alternatifiyle (ör. Cormorant, Spectral) değiştirilir.

---

# EK-C — HERO SCRIM YÖNÜ: VİNYET + LİLA (2026-09-02, ürün sahibi kararı)

**Durum:** ~~AKTİF~~ → **superseded by §16.3 (2026-09-18)**. Vinyet + lila sis
+ adaptif bulut düzeni KALDIRILDI: koyuluk kenardan değil YUKARIDAN AŞAĞI gelir
(dikey mor-gece scrim). C.3'ün görsel-başına piksel ölçüm hattı bu yüzden
konusuz — uykuya alındı. C.4'ün "beyaz çip kullanılmaz" kuralı **korundu**
(çip artık mor-gece yüzey + açık altın metin). C.5'in "kalıcı kapı" ilkesi de
korundu; kapının kendisi `hero-scrim-contrast` oldu.

EK-A'nın sınırları (krom açık kalır, `visualPanels` screen background olamaz,
AA eşiği geçerli) aynen durur.

## C.1 Neden değişti

EK-A'nın tam boy dikey scrim'i bitki görselini üstten aşağı karartıyordu:
atmosfer vardı ama **bitkinin kendisi görünmüyordu.** Ürün sahibi kararı:
görsel merkezde tam netlikte kalsın, atmosfer kenarlardan gelsin.

## C.2 Yeni katman düzeni

1. **Vinyet** — elips radyal (merkez %50/%38, yarıçap %80): `%30 şeffaf →
   %78 rgba(74,42,110,0.42) → %100 rgba(40,20,64,0.78)`. Koyulaşma yalnız
   kenarlarda; görselin ortası dokunulmadan kalır.
2. **Lila sis** — tüm hero üstünde düz katman `rgba(140,96,190,0.18)`.
3. **Adaptif bulut** — yalnız metin bandı açık olan görsellerde (bkz. C.3).
4. **Altın ışık huzmesi** — üst köşeden radyal, en üstteki katman; korundu.

Tam boy dikey scrim (`heroAtmosphere.top/upper/mid/bottom`) KALDIRILDI.

## C.3 Metin emniyeti — ölçüme bağlı, göz kararı değil

Koyu taban kalkınca beyaz yazı açık zeminli görsellerde okunmaz hale geliyordu.
İki katmanlı emniyet:

1. **Metin gölgesi** — ad ve bilimsel adda `0 1px 10px rgba(30,12,45,0.55)`,
   her zaman.
2. **Adaptif bulut** — sol-alt merkezli, kenarları tamamen yumuşak koyu radyal.
   **Gücü görsel başına ÇÖZÜLÜR:** `scripts/measure-hero-contrast.py` gerçek
   WebP piksellerini okur, hero'nun cover kırpmasını modeller, metin
   dikdörtgenindeki EN AÇIK pikseli bulur, katmanları bindirir ve eşiği geçen
   en küçük bulut alfasını ikili aramayla bulur. Sonuç varlık kaydına
   (`content/bitki-gorselleri.json`) ve üretilmiş haritaya
   (`herb-hero-luma.generated.ts`) yazılır — **cihazda hesaplanmaz.**

**Ölçüm sonucu (11 canlı görsel):** vinyet + sis tek başına hiçbir görselde
yetmiyordu (1.60–3.25:1). Çözülen bulut alfalarıyla hepsi **4.60:1**. En zoru
karahindiba (parlak sarı çiçek, α=0.80), en kolayı biberiye (α=0.36).
Görseli olmayan bitkide yer tutucu yüzeyi de açık olduğu için o hâl de
ölçülüyor (α=0.84 → 4.60:1).

## C.4 Bağlam şeridi — görselden bağımsız

Tarih ve ay çipi görsele göre DEĞİŞMEZ: sabit koyu-altın metin (`#7A5C1E`),
aynı tonda %45 hairline. **Beyaz çip kullanılmaz.**

Ölçülen sapma: koyu-altın metin doğrudan fotoğraf üstünde **2.63:1** veriyordu
(AA fail). Bu yüzden çipe aynı altın ailesinin açık ucundan ince bir yüzey
eklendi (`rgba(247,236,208,0.82)`) → **4.71:1**. Yüzey beyaz değildir; kural
"beyaz çip kullanma" olduğu için altın ailesinde kalındı. Ürün sahibi isterse
yüzey kaldırılır — o durumda çip AA'yı geçmez ve bu bilinçli bir kabul olur.

## C.5 Kalıcı kapı

`__tests__/hero-text-contrast.test.ts` üç şeyi bağlar: (1) varlık kaydındaki
her görselin ölçümü var mı — **ölçülmemiş görsel eklenemez**; (2) ölçülen
kontrastların hepsi ≥4.5:1 mi; (3) ölçümün yapıldığı katman değerleri bugünkü
token'larla aynı mı — vinyet/sis/bulut değeri değişirse ölçüm bayatlar ve test
kırmızıya döner. Yeniden ölçüm: `npm run check:hero-contrast`.

---

# EK-D — HERO KATMANSIZ; KOYU SCRIM MADDELERİ GEÇERSİZ (2026-09-02)

**Durum:** ~~AKTİF~~ → **superseded by §16.3 (2026-09-18)**. D.1 (katmansız
hero), D.2 (görselin altındaki krem şerit, üst ~%30, köşe yok) ve D.3 (şerit
kontrastı) **GEÇERSİZ**: hero yeniden koyu scrimli, tam genişlik ve ekranın üst
~%40'ı. D.5 (tek hareket paralaks) da genişledi: paralaksa ışık nefesi eklendi,
bütçe yine 2 öğe. **D.4 YÜRÜRLÜKTE KALIR** — günün kartı havuzu görseli olan
bitkilerle sınırlıdır ve güvenlik filtresi önce uygulanır.

Bu ek, **EK-A ve EK-C'deki koyu hero scrim maddelerini GEÇERSİZ
kılar.** §3'ün "koyuluk yalnız VisualPanel'de" kuralı hero için de eski hâline
döner: hero görsel katmanı artık hiçbir koyu değer taşımaz.

## D.1 Karar

Hero, bitki fotoğrafının kendisidir. Görselin üstünde **hiçbir katman yoktur**.
Kaldırılanlar: vinyet radyali, lila sis, radyal altın ışık huzmesi, adaptif
metin-arkası bulut, metin gölgeleri.

## D.2 Yerleşim

- Görsel tam genişlik, ekranın üst **~%30'u**, **köşe yuvarlaması yok**.
  Durum çubuğunun altından başlar (üstünde scrim olmadığı için ikonların
  fotoğrafa binmesi okunurluğu bozardı).
- Görselin hemen **altında açık krem şerit** (`#F5EDE2`): tarih + ay çipi
  (koyu-altın `#7A5C1E`, aynı tonda %45 hairline) · bitki adı Cinzel koyu
  patlıcan (`#3A2154`) · bilimsel ad Jost italik açık mor (`#6E5590`).
- Şeridin altı mevcut Ana Sayfa akışına bağlanır.

## D.3 Kontrast — ölçüm yerine token

Metin fotoğrafın üstünde olmadığı için "metin alanındaki en açık piksel"
ölçüsü konusuzlaştı. Zemin artık sabit bir token olduğundan kontrast token
seviyesinde kesin doğrulanıyor (`__tests__/hero-strip-contrast.test.ts`):
bitki adı **11.8:1** · bilimsel ad **5.4:1** · çip metni **5.3:1** — hepsi AA.

Piksel ölçümü hattı **silinmedi, uykuya alındı**:
`__tests__/hero-text-contrast.test.ts` (`describe.skip` + gerekçe) ve
`scripts/measure-hero-contrast.py` (`--force` olmadan uyku notu basıp çıkar).
Yerleşim ileride görsel-üstü metne dönerse ikisi de olduğu gibi geri açılır.
`material.heroAtmosphere` ve `material.heroTextSafety` token grupları da
yerinde ama hiçbir bileşen okumuyor (`$description` içinde UYKUDA işaretli).

## D.4 Bağlı ürün kararı — günün kartı havuzu

Katmansız hero görselsiz bitkide ekranın üst üçte birini boş yer tutucuya
çevirir. Teşhis (`npm run db:check:hero`): güvenli havuzdaki 35 bitkinin yalnız
**9'unda** görsel var → günlerin **~%74'ünde** yer tutucu çıkıyordu.

Ürün sahibi kararıyla `pickDailyHerb` havuzu **görseli olan bitkilerle
sınırlandı**. Güvenlik filtresi GEVŞEMEDİ (app_safe + uyarı çipsiz koşulu
aynen önce uygulanır); görsel koşulu onun üstüne biner. Görselli hiçbir bitki
yoksa eski havuza düşer — ekran boş kalmaz. Görseller üretildikçe havuz
kendiliğinden genişler.

## D.5 Hareket

Hero'da kalan tek hareket **paralaks**tır (görsel scroll'dan yavaş kayar) —
ışık ya da karartma katmanı değil, uzamsal ilişki. Ambient katman + hero = 2
animasyonlu öğe (§9 sınırında). Reduced-motion'da ikisi de durur.

---

# §16 — GÖRSEL ESNETME (2026-09)

**Durum:** HIGHEST-PRIORITY CANONICAL OVERRIDE · ürün sahibi kararı, 2026-09-18

**Okuma notu:** Belge gövdesindeki `## 16. Kilitlenen karar (2026-07-21)` ayrı
bir bölümdür ve numarası korunmuştur; bu blok ona ek değil, onun üstünde çalışan
yeni karar setidir. Çakışmada **bu blok kazanır.** Gövdedeki ve eklerdeki
çelişen maddeler bulundukları yerde `superseded by §16` diye işaretlendi —
silinmediler; hangi kararın neyi değiştirdiği izlenebilir kalsın diye.

> Gerekçe: kanon "görsel zenginlik"i kural kural kısıtlarken ürünün kendi
> sinematik kimliğini de kısıtlar hâle gelmişti. Ürün sahibi kararı: esnetilecek
> dört kalem aşağıdadır; geri kalan her kilit — özellikle güvenlik, erişim ve
> navigasyon kilitleri — **aynen** durur.

## 16.1 Esneyen dört kalem

### 1. Koyuluk kilidi genişletildi (§3 · §4)

Koyu/atmosferik yüzey artık **yalnız VisualPanel'de değil**, aynı zamanda
**hero'da ve görsel ağırlıklı bölümlerde** de kullanılabilir.

Değişmeyen sınır:

- Navigasyon (tab bar, başlık çubuğu), **form alanları**, journal editörü,
  settings, legal ve **uzun okuma yüzeyleri** AÇIK kalır.
- AA kontrast eşiği (§10) koyu yüzeylerde de aynen geçerlidir ve **ölçülerek**
  kanıtlanır, göz kararıyla değil.
- `visualPanels` token'ları hâlâ screen background OLAMAZ (§4). Hero'nun
  koyuluğu ayrı bir token grubunda (`material.heroAtmosphere`) yaşar ve yalnız
  hero görsel katmanında tüketilir.

### 2. Glow kısıtı gevşetildi (04 §10.3)

Glow artık **yalnız selected/active durumlarda değil**, hero ve
ceremonial/celestial bölümlerde **ambient ışık** olarak da kullanılabilir.

Değişmeyen sınır: **viewport başına en fazla 2 glow kaynağı** (04 §10.3'ün
sayısı) ve 04 §10.4'ün neon yasakları (her çipte glow, metin arkasında glow,
buton metni glow'u, uzun okuma yüzeyinde glow) aynen durur.

### 3. Tek-accent kuralı gevşetildi

Ekran başına **bir ana accent + bir vurgu rengi** kullanılabilir; vurgu rengi
**altın**dır (§4 `celestial.gold` ailesi).

Ana accent hâlâ ekran sözleşmesinden gelir (§6 `accentHex`) ve ekran kendi
accent'ini icat etmez. Altın onun YERİNE geçmez: hairline, çip kenarı, ışık
huzmesi gibi ince katmanlarda yaşar.

### 4. 04'ün materyal değerleri krem/adaçayı ailesine indirgenmez

`04_SURFACE_GLASS_GLOW_SYSTEM.md`'in cam, gölge ve glow renkleri artık
**mor-gece ve altın ailesini de** içerebilir. 15 §4'ün HEX kilidi sürüyor:
yeni renk icat edilmez, mevcut ailelerden (`celestial.violet`, `celestial.gold`,
`visualPanels`) türetilir ve türetme test edilir (`material-tokens`).

## 16.2 Font sistemi (BÖLÜM 2)

EK-B'nin rol tablosu **superseded**. Yeni tablo:

| Rol | Aile / kesim | Kural |
|---|---|---|
| `display` | **Cormorant Garamond 600** | YALNIZCA ≥20px, en fazla 2 satır, `letterSpacing 0.01em`. Hero bitki adı, ekran ve bölüm başlıkları. Buton, form, çip, kart altyazısı ve uzun metinde **KESİNLİKLE** kullanılmaz. |
| `body` / okuma | **Spectral 400** | Minimum 15px, `lineHeight 1.7`. Editoryal paragraf, bitki cümlesi, gövde metni. |
| `ui` | **Spectral 500** | Tab bar, buton, çip, form etiketi. |
| `sci` | **Cormorant Garamond 400 italic** | Bilimsel ad. Hiçbir kart varyantında gizlenmez (07 §6 kilidi sürüyor). |
| `quote` | **Caveat 500** | **YALNIZ günün sözü.** Maksimum 32 kelime, 2 satır; kritik metinde asla. |

**Çıkarılanlar:** `Fraunces`, `Lora`, `Playfair Display` — ve EK-B'nin getirdiği
`Cinzel`, `Jost`. Beşi de token haritasında, `Text role` alias'ında ve
bağımlılıklarda YOK (`typography-role-mapping` testi bunu bağlar).

**EK-B B.5'in açık kalemi kapandı.** Cinzel majüskül bir yazıt ailesiydi:
küçük harfleri gerçek minüskül değil small-caps'ti, her ad ekranda büyük harf
ritmiyle okunuyordu. Cormorant Garamond aynı seremonik tınıyı **gerçek
minüskülle** verir. Spectral ekran için çizilmiş, geniş x-yükseklikli bir okuma
serifidir ve display serifiyle aynı aileden gelir — ekran iki aileye bölünmez.

**Ayarlar:**

- `displayLetterSpacingEm` 0.03 → **0.01**. Cinzel'in inscriptional açılması
  Cormorant'ı cılız gösteriyordu.
- `displayMinSize` **20px korundu**: Cormorant'ın x-yüksekliği küçüktür.
  16px'lik `heading.s` bu yüzden hâlâ `ui` ailesine düşer (bilinçli sapma).
- `scientificName` 15 → **16px** (satır yüksekliği 22 → 24): Cormorant italiğinin
  x-yüksekliği Jost'unkinden belirgin küçük — optik telafi.

**Türkçe karakter testi ZORUNLU.** Yüklenen altı kesimin (Cormorant Garamond
400 / 600 / 400-italic, Spectral 400 / 500, Caveat 500) TTF cmap tabloları
okundu: `ğ ü ş ı ö ç İ Ğ Ü Ş Ö Ç` **tam** kapsanıyor, `Â â Î î Û û` da mevcut.
Kabul kriteri sözcükleri ("Öksürük Otu Çiçeği", "Şeytan Pençesi") harf harf
doğrulandı. Kapı: `__tests__/turkish-font-characters.test.ts` — font paketi
sürümü değişip kapsam daralırsa kırmızıya döner.

## 16.3 Dört ekranın giydirilmesi (BÖLÜM 3)

Seçilen yön: **"Büyülü"**. Dört ana tab (Ana Sayfa · Keşif · Bahçe · Sohbet)
aynı görsel dili konuşur.

### Hero (Ana Sayfa) — "IŞIK KÜRESİ"

> **REVİZYON 2026-11-12 (ürün sahibi kararı).** Aşağıdaki mor scrim tarifi
> **GEÇERSİZ**; yerine bu bölüm geçer. Hero karartma denemesi (A nötr /
> B bitkinin kendi gölgesi / C katmanlı derinlik) kapandı ve kazanan üçünden
> biri **değil**, yeni bir yön oldu.

**TEŞHİS (yönü belirleyen cümle):** ekranın düz görünmesinin sebebi hero
**değildi, arka plandı**. Düz krem zemin atmosfer üretmiyordu. "Dreamy" his
fotoğraftan değil, **fotoğrafın içinde durduğu ortamdan** gelir.

#### Yeni kural (üç madde — bu bölümün çekirdeği)

1. **Fotoğrafın rengine hiçbir renk eklenmez.**
2. **Hero'da karartma kullanılmaz.**
3. **Atmosfer arka plan katmanından gelir.**

#### Atmosfer katmanı (en önemli parça)

Düz krem zemin kalktı. Yerine **beş duraklı dikey renk geçişi**:
`#E3D9EB` 0% → `#DCE5EE` 26% → `#EFE2E4` 52% → `#FAEDE2` 76% → `#FDFAF7` 100%
(`material.homeAtmosphere`). Üstüne iki şey biner:

- **Işık halesi:** hero küresinin arkasında ~**460px** çapında yumuşak radyal
  ışık — beyazdan lilaya, **kenarda tamamen şeffaf**. Token'ı atmosfer
  grubunda yaşar, çizimi küreye bağlıdır (merkezi küreyle birlikte kayar).
- **Parıltı tanecikleri:** ekrana dağılmış **7 adet** (6-8 bandı) 3-6px beyaz
  daire, etrafında yumuşak ışık gölgesi. **Dekoratif ve a11y ağacından gizli**;
  **hareketsiz** — animasyonlu olsalardı ekran başına 2 animasyonlu öğe bütçesi
  (§9) aşılırdı.

Bu bir **tonlama değil ekranın kendi ortamıdır**, ama **koyulaşma da değildir**:
en koyu durak bile açık bir lilâdır, **krom (tab bar, üst krom) açık kalır** (§3).

#### Hero: ışık küresi

Tam genişlik fotoğraf paneli **gitti**. Yerine (`material.heroOrb`):

- Ortada **236px** çapında daire: içinde bitki fotoğrafı (cover), **2px beyaz
  kenarlık**, içeride **üstten beyaz bir cam parlaklığı** (üst kenarda toplanır,
  %55'ten önce biter — fotoğrafın gövdesini yıkamaz).
- Çevresinde **iki eşmerkezli ışık halkası**: **272px** ve **310px**, 1px beyaz,
  **dıştaki daha soluk**.
- **272px olanın dışına** yumuşak **altın-beyaz glow**. SVG radyal gradient ile
  çizilir, RN gölgesiyle değil: Android'de `elevation` kapalı olduğu için
  platform gölgesi yalnız iOS'ta görünürdü.
- **Tarih + ay çipi hero'nun içinde, üst köşelerde** (§16'nın bu maddesi
  **korunur**). Çipler artık açık zeminde: koyu gece hapı yerine kartlarla aynı
  `lightCard` malzemesi + koyu metin; ay çipi yine **altın vurgulu**.
  "Beyaz çip kullanılmaz" kuralı korunur — bu düz beyaz bir hap değil, lila →
  beyaz → krem geçişi taşıyan yarı saydam bir yüzeydir.

#### Yazı — kürenin ALTINDA

Ortalı ve **koyu** (`material.onAtmosphere`):

| Rol | Kesim | Punto | Renk |
|---|---|---|---|
| Bitki adı | Cormorant Garamond 600 | 42px | `#4A3B52` |
| Bilimsel ad | Cormorant Garamond italik 400 | 19px | `#6B5874` |
| Editoryal cümle | Spectral 400 | 15px | `#5E4D68` |

> **AA SAPMASI — KAYITLI.** Ürün sahibi bilimsel ad için `#7A6484` verdi. O
> değer atmosferin en koyu durağında **3.86:1** kalıyor ve 19px/400 WCAG "büyük
> metin" sayılmadığı için 4.5:1 eşiğini geçmiyor. "AA kontrast korunur" aynı
> turun **değişmezler** listesinde olduğundan tonun hue değeri **birebir**
> korunarak %12 koyultuldu (R:G:B oranı aynı: 0.924) → `#6B5874`, **4.70:1**.
> Diğer iki renk verildiği gibi: ad 7.55:1, cümle 5.62:1.

**Kontrast — scrim yerine ZEMİN.** Eski yönde yazı fotoğrafın üstündeydi, bu
yüzden okunurluk bir karartma bandına bağlıydı. Artık yazının altında **fotoğraf
yok**: açık ortamın üstünde koyu metin. Garanti hâlâ **konuma değil token'a**
bağlıdır — en kötü hâl atmosferin **en koyu durağıdır** (koyu metin için zemin
koyulaştıkça kontrast düşer; hale ve parıltı zemini yalnız açar). Hale/parıltı
bileşiklenmiş hâlleri dahil ölçülen en kötü değer **4.68:1**.
Kapılar: `__tests__/home-atmosphere-contrast.test.ts` (AA),
`__tests__/hero-light-orb.test.ts` (geometri + "renk eklenmez"),
`__tests__/light-card-contract.test.ts` (kart/çip malzemesi).

#### Bu revizyonla uykuya alınanlar (hiçbiri silinmedi)

- `material.heroAtmosphere` (mor-gece scrim + lila sis + altın huzme) ve
  `material.onPanel` (koyu panel üstü açık metin) — Ana Sayfa'da tüketilmez.
  Tazelik muhafızı: `__tests__/hero-scrim-contrast.test.ts` (yön, altın ışığın
  yeri ve krom sınırı iddiaları **aktif** kalır).
- §7'nin `heroHeight` değeri (280) ve `max(280, ekran × 0.40)` hesabı: küre
  **sabit ölçülü** bir nesnedir, ekran yüksekliğinin oranı değil.
- EK-C hattı zaten uykudaydı: `scripts/measure-hero-contrast.py`,
  `__tests__/hero-text-contrast.test.ts`, `material.heroTextSafety`,
  `material.heroStrip`, `__tests__/hero-strip-contrast.test.ts`.

#### SİLİNENLER (ürün sahibi talimatı, 2026-11-12)

Deneme anahtarının **tüm geçici kodu**: `src/domain-ui/hero-trial.ts`,
`material.heroTrial` token grubu, `src/domain-ui/herb-hero-shadow.json`,
hero'nun `__DEV__` A/B/C düğmesi ve token-gate'teki `hero-trial` istisnası.
`scripts/extract-hero-shadow.py` (ölçüm üreticisi) **uykuda** — çıktısı artık
tüketilmiyor, script silinmedi.

<details>
<summary><strong>TARİHSEL — 2026-09-18'in mor scrim tarifi (GEÇERSİZ)</strong></summary>

Hero koyu/atmosferik bir görsel panelidir: tam genişlik, kenar boşluğu sıfır,
ekranın üst ~%40'ı, köşe yuvarlaması yalnız altta. Cam plaka yok; görselin
üstünde aşağı doğru koyulaşan mor-gece scrim, bitki adı doğrudan scrim üzerinde
büyük beyaz Cormorant, altında italik bilimsel ad açık lila. Scrim iki parçaydı:
(a) atmosfer, şeffaftan orta koyuya (`scrimMid` 0.52); (b) metin bandı, aynı
scrim'in koyu ucu (0.88 → 0.94), panelin yüzdesine değil **ad bloğuna** bağlı,
üstünde 48pt geçiş şeridi. Üst köşeden inen radyal altın ışık ambient katmanla
birleşiyordu. En kötü hâl: ad 11.4:1, bilimsel ad 7.3:1, çip metni 7.3:1.

> **KORUNAN DERS (yön değişti, ders değişmedi):** yüzdeye bağlı tek parça bir
> scrim kontrastı garanti ETMİYORDU — 280pt'lik kısa bir hero'da iki satırlık
> bir ad, opaklığın ~0.58 olduğu bölgeye çıkıyor ve beyaz yazı 3:1 civarına
> düşüyordu. Garanti **konuma değil token'a** bağlanmalı. Yeni yön aynı dersi
> uyguluyor: en kötü hâl atmosferin en koyu durağıdır, metnin ekranın neresinde
> durduğu hesaba girmez.

</details>

### Zemin, kartlar ve ortak dil

> **REVİZYON 2026-11-12 — KAPSAM UYARISI.** Ürün sahibi bu turda **yalnız Ana
> Sayfa'nın** giydirilmesini istedi ("dört ekranı birden yapma; önce bunu
> telefonda göreceğim"). Bu yüzden aşağıdaki iki madde artık **ekran başına
> ayrışır**: Ana Sayfa'nın zemini `HomeAtmosphere`, kartları `lightCard`
> malzemesidir (yukarı bakın); **Keşif / Bahçe / Sohbet aşağıdaki tarifte
> kalır** ve bu turda değişmedi. Dil beğenilirse diğer üç ekrana da aynı
> malzeme uygulanacak — o zaman bu ayrışma kapanır.

- **Zemin (Keşif/Bahçe/Sohbet):** düz krem yerine hafif **lila-krem dikey
  gradient** + **%2-3 doku** (`material.ambientTint` +
  `material.texture.background`). Bu bir TONLAMA'dır, koyulaşma değil — krom
  açık kalır (§3). *Ana Sayfa bunun yerine beş duraklı ortam geçişini kullanır.*
- **Kartlar (Keşif/Bahçe/Sohbet):** hafif şeffaf beyaz (`glass.mist` tint'i) +
  **ince altın hairline** (`borderTone.gold`). Söz kartında **parşömen dokusu
  belirgin**: `texture.parchment` 0.05 → **0.08**. *Ana Sayfa'da kartlar
  `tone="luminous"`: 135° katmanlı gradient + 1px beyaz kenar + 26px köşe +
  yumuşak lila-mor gölge + üst kenar iç parlaklığı. Söz kartı `grain` ile
  parşömen dokusunu KORUR — "her kartta renk geçişi" ile "söz kartında doku
  belirgin" birlikte yaşar.*
- **Keşif / Bahçe / Sohbet aynı görsel dilde.** Üçü de `ScreenShell` + kendi
  ekran sözleşmesi (§7) + `AmbientBackground` kullanır. Keşif'in eski
  `useWidthClass` marjları (20/24/32) kanonla çelişiyordu; ekran spec'e taşındı
  ve bitki kartları `PlantCard` ızgarasına geçti.
- **Boş ekranlar da bu dilde:** Bahçe ve Sohbet'in boş durumu artık kabuğun ve
  zemin tonlamasının ÜSTÜNDE yaşar (`transparent` durum iskeleti);
  **"yakında" etiketi kalır** — ekran boş olduğunu dürüstçe söyler.
- **Eksik asset placeholder ile geçilir, ekranı bekletmez** (kök CLAUDE.md
  "Görünür sonuç kuralı"). EK-D §D.4'ün günün-kartı havuzu kararı (havuz görseli
  olan bitkilerle sınırlı, güvenlik filtresi önce uygulanır) **yürürlükte kalır**
  ve görseller üretildikçe havuz kendiliğinden genişler.

## 16.4 DOKUNULMAZ — bu blokla genişlemedi, genişletilemez

- **Güvenlik notice'ları** (§11 UI etiketi, `components/notices.tsx`)
- **T0 toksik bitki dışlaması** (§11) — envanter, öneri, ritüel, collectible,
  CTA, affiliate: hepsi kapalı
- **Tıbbi iddia / doz yasağı** (§12)
- **Astrolojide kesin öngörü yasağı** (§13)
- **4-tab yapısı** (§2) — beşinci tab yok
- **Reduced-motion davranışı** (§9) — ambient hareketler tamamen durur
- **Bilimsel ad görünürlüğü** (07 §6 · 12 §F) — hiçbir varyantta gizlenmez
- **AA kontrast** (§10) — normal metin 4.5:1, büyük metin 3:1, hedef 44×44
- **Ekran başına ≤2 animasyonlu öğe** (§9)

Animasyon sayımı (kayıt): Ana Sayfa'da **2** öğe vardır — `AmbientBackground`
(paralaks + tek çevresel tepki) ve hero paneli (paralaks + ışık nefesi). Öğe
sayılan şey BİLEŞENDİR; tek bileşenin koordineli iki hareket özelliği taşıması
bütçeyi ikiye katlamaz. Keşif'te 1 (ambient), Bahçe'de 1 (ambient, statik),
Sohbet M0'da 0 hareket vardır.

## 16.5 Uygulandığı yer

`tokens.json` → `material.heroAtmosphere` (uyandı, yeniden tanımlandı) ·
`material.heroChip` · `material.onPanel.gold` · `material.texture.parchment` ·
`typography.displayLetterSpacingEm` · `typeVariant.scientificName` ·
`material.glow.$description` · uykuya alınanlar: `material.heroStrip`,
`material.heroTextSafety` ·
`theme/typography.ts` (aile haritası) · `theme/semantic.ts`
(`text.onPanelGold`, `action.highlight`, `heroAtmosphere`, `heroChip`) ·
`app/_layout.tsx` (font yükleme) ·
`domain-ui/daily-herb-hero.tsx` (katmanlar + çipler) ·
`app/(tabs)/index.tsx` (%40 hero) · `app/(tabs)/kesif.tsx` (retrofit) ·
`app/(tabs)/bahce.tsx` · `app/(tabs)/sohbet.tsx` ·
`components/states/state-scaffold.tsx` (`transparent`) ·
kapılar: `__tests__/hero-scrim-contrast.test.ts`,
`__tests__/typography-role-mapping.test.ts`,
`__tests__/turkish-font-characters.test.ts`.
