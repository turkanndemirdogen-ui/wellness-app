# 12 — VISUAL QA & ACCEPTANCE CHECKLIST

**Durum:** RELEASE GATE  
**Sürüm:** 1.0

## A. Kimlik

- [ ] Generic pastel wellness dashboard görünmüyor
- [ ] Çocuk peri defteri görünmüyor
- [ ] Dark witchcraft görünmüyor
- [ ] Lila baskın değil
- [ ] Botanik + celestial + editorial denge korunuyor

## B. Renk

- [ ] Rastgele HEX yok
- [ ] Bitki gerçek rengini koruyor
- [ ] Aynı viewportta max 2 accent family
- [ ] Planet colors doğru
- [ ] Night saf siyah değil
- [ ] Kontrast uygun

## C. Tipografi

- [ ] Font rol sistemi doğru (15 §16.2: Cormorant Garamond display · Spectral gövde/ui · Cormorant italik bilimsel ad · Caveat yalnız günün sözü)
- [ ] Scientific name italik
- [ ] Türkçe karakterler doğru
- [ ] Başlık max 2 satır
- [ ] Body okunur
- [ ] Glow/gradient text yok

## D. Surfaces

- [ ] Max 2 real blur
- [ ] Nested blur yok
- [ ] Radius tutarlı
- [ ] List row shadow yok
- [ ] Journal/scientific solid surface
- [ ] Reduce Transparency fallback var

## E. Glyphs

- [ ] Custom SVG astro glyphs
- [ ] Label + accessibility
- [ ] Unicode dependency yok
- [ ] Decorative/data distinction açık

## F. Botanical

- [ ] Common + scientific name
- [ ] Morfoloji doğrulanmış
- [ ] Yanlış generic plant image yok
- [ ] Toxicity doğru işaretlenmiş
- [ ] Asset metadata mevcut

## G. Motion

- [ ] M1/M2/M3 doğru
- [ ] Sürekli dönen tüm gezegenler yok
- [ ] Reduced Motion çalışıyor
- [ ] 60fps
- [ ] Haptic spam yok

## H. Screens

- [ ] Home first viewport güçlü
- [ ] Garden mature
- [ ] Plants scientific
- [ ] Mood calm
- [ ] Journal readable
- [ ] Skin Care clinical enough
- [ ] Cycle clear
- [ ] Ritual focused
- [ ] Astrology data readable

## I. States

- [ ] Loading
- [ ] Empty
- [ ] Error
- [ ] Offline
- [ ] Disabled
- [ ] Focus
- [ ] Success

## J. Device acceptance

- [ ] Small iPhone
- [ ] Current iPhone
- [ ] Low-mid Android
- [ ] Current Android
- [ ] Large text
- [ ] Dusk/night
- [ ] Slow network
- [ ] Offline

## Release rule

Kritik A–G maddelerinden biri başarısızsa ekran kabul edilmez.
