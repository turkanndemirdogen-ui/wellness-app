#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
extract-hero-shadow.py — UYKUDA (2026-11-12).

DURUM: bu script'in çıktısı (mobile/src/domain-ui/herb-hero-shadow.json) ARTIK
TÜKETİLMİYOR. Hero karartma denemesi (A/B/C) kapandı ve kazanan "Işık Küresi"
yönü oldu: hero'da karartma yok, fotoğrafın rengine hiçbir renk eklenmiyor,
atmosfer arka plan katmanından geliyor (15 §16.3, 2026-11-12 revizyonu).
Deneme kodu ve JSON çıktısı silindi; script KALICI SİLME YASAĞI gereği duruyor
(kök CLAUDE.md) — gölge tabanlı bir yerleşim geri dönerse ölçüm hattı hazır.
Çalıştırmak bugün hiçbir şeyi beslemez.

extract-hero-shadow.py — hero deneme seçeneği B için bitki başına "kendi gölgesi".

NE YAPAR: canlı varlık kaydındaki (content/bitki-gorselleri.json) her görselin
GERÇEK piksellerini okur, fotoğrafın baskın KOYU tonunu çıkarır ve hero'nun alt
karartma geçişinde kullanılacak rengi üretir.

NEDEN BÖYLE: "baskın koyu ton" ortalama değil MEDYAN ile bulunur — ortalama,
tek bir parlak çiçek ya da beyaz zemin yüzünden kolayca kayar. Karanlık %30'luk
bandın medyanı fotoğrafın gerçek gölge rengini verir (lavantada morumsu,
biberiyede yeşilimsi, karahindibada sıcak kahve).

KONTRAST GARANTİSİ: ham medyan doğrudan kullanılamaz — bazı fotoğrafların
"koyu"su yeterince koyu değildir. Ton, RENK ORANI (hue) korunarak en parlak
kanalı MAX_CHANNEL'a inecek şekilde ölçeklenir. Sonra her bitki için metin
kontrastı EN KÖTÜ HÂL üzerinden (bandın altında bembeyaz fotoğraf) hesaplanır
ve AA eşiğini geçmeyen bir ton varsa script HATA ile çıkar.

ÇIKTI: mobile/src/domain-ui/herb-hero-shadow.json — YEREL DOSYA.
Veritabanına YAZMAZ: şema değişikliği ayrı onay ister (ürün sahibi talimatı).

Kullanım:
    python scripts/extract-hero-shadow.py
    python scripts/extract-hero-shadow.py --images <klasör>
"""

import argparse
import json
import os
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit('Pillow gerekli: python -m pip install Pillow')

# Windows konsolu cp1254'te; ok/ayrac karakterleri icin UTF-8'e cevir.
try:
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
except Exception:
    pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSET_JSON = os.path.join(ROOT, 'content', 'bitki-gorselleri.json')
OUT_JSON = os.path.join(ROOT, 'mobile', 'src', 'domain-ui', 'herb-hero-shadow.json')
DEFAULT_IMAGES = os.path.join(
    os.path.expanduser('~'), 'OneDrive', 'Desktop', 'Yedekler', 'wellness-assets',
    'bucket-upload', 'botanicals',
)

# --- Ayarlar -----------------------------------------------------------------
# Örnekleme için küçültme genişliği (hız; ton medyanı bundan etkilenmez).
SAMPLE_WIDTH = 240
# "Koyu" sayılan piksel dilimi: parlaklığa göre en karanlık %30.
DARK_QUANTILE = 0.30
# Ölçekleme hedefi: en parlak kanal bu değere iner (mor-gece tonuyla aynı band).
MAX_CHANNEL = 52
# Bandın üst ve alt opaklıkları — tokens.json heroTrial ile AYNI olmalı.
BAND_TOP_ALPHA = 0.88
BAND_BOTTOM_ALPHA = 0.94
# Metin renkleri (tokens.json material.onPanel) ve AA eşiği.
TEXT_PRIMARY = '#F3F1EC'
TEXT_LILAC = '#CBBEDA'
AA_NORMAL = 4.5


def hex_rgb(value):
    raw = value.lstrip('#')
    return tuple(int(raw[i:i + 2], 16) for i in (0, 2, 4))


def channel(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(rgb):
    r, g, b = (channel(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = (la, lb) if la >= lb else (lb, la)
    return (hi + 0.05) / (lo + 0.05)


def over(layer_rgb, alpha, base_rgb):
    """Kaynak-üstü bileşikleme; taban opak."""
    return tuple(alpha * layer_rgb[i] + (1 - alpha) * base_rgb[i] for i in range(3))


def dominant_dark(image):
    """Fotoğrafın baskın koyu tonu — karanlık dilimin kanal medyanı."""
    img = image.convert('RGB')
    if img.width > SAMPLE_WIDTH:
        height = max(1, round(img.height * SAMPLE_WIDTH / img.width))
        img = img.resize((SAMPLE_WIDTH, height), Image.BILINEAR)

    pixels = list(img.getdata())
    # Parlaklığa göre sırala, en karanlık dilimi al.
    ranked = sorted(pixels, key=lambda p: luminance(p))
    cut = max(1, int(len(ranked) * DARK_QUANTILE))
    dark = ranked[:cut]

    # Kanal başına MEDYAN: tek bir aykırı piksel tonu kaydıramaz.
    mid = len(dark) // 2
    return tuple(sorted(p[i] for p in dark)[mid] for i in range(3))


def normalize(rgb):
    """Rengi hue'sunu koruyarak bandın koyuluk seviyesine indirir."""
    peak = max(rgb)
    if peak == 0:
        return (MAX_CHANNEL // 3, MAX_CHANNEL // 3, MAX_CHANNEL // 2)
    if peak <= MAX_CHANNEL:
        return tuple(int(round(v)) for v in rgb)
    scale = MAX_CHANNEL / peak
    return tuple(int(round(v * scale)) for v in rgb)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--images', default=DEFAULT_IMAGES)
    args = parser.parse_args()

    with open(ASSET_JSON, encoding='utf-8') as handle:
        records = json.load(handle)['gorseller']

    white = (255, 255, 255)  # en kötü hâl: bandın altında bembeyaz fotoğraf
    text_primary = hex_rgb(TEXT_PRIMARY)
    text_lilac = hex_rgb(TEXT_LILAC)

    shadows = {}
    failures = []
    missing = []

    print('Bitki başına baskın koyu ton (%d görsel):' % len(records))
    for record in records:
        herb_id = record['herb_id']
        path = os.path.join(args.images, record['path'].replace('/', os.sep))
        if not os.path.exists(path):
            missing.append((herb_id, path))
            print('  %-14s GÖRSEL BULUNAMADI' % herb_id)
            continue

        with Image.open(path) as image:
            raw = dominant_dark(image)
        tone = normalize(raw)

        ground = over(tone, BAND_TOP_ALPHA, white)
        ratio_name = contrast(text_primary, ground)
        ratio_sci = contrast(text_lilac, ground)

        shadows[herb_id] = {
            'rgb': list(tone),
            'hamRgb': list(raw),
            'kontrast': {
                'ad': round(ratio_name, 2),
                'bilimselAd': round(ratio_sci, 2),
            },
        }

        flag = '' if min(ratio_name, ratio_sci) >= AA_NORMAL else '  ← AA ALTINDA'
        if flag:
            failures.append(herb_id)
        print('  %-14s ham%-16s → %-14s ad %5.2f:1 · bilimsel %5.2f:1%s' % (
            herb_id, str(raw), str(tone), ratio_name, ratio_sci, flag,
        ))

    if missing:
        sys.exit('\nHATA: %d görsel bulunamadı (--images yolunu kontrol et).' % len(missing))
    if failures:
        sys.exit('\nHATA: AA eşiğini geçmeyen ton(lar): %s' % ', '.join(failures))

    payload = {
        '_meta': {
            'aciklama': (
                'Hero deneme seçeneği B — bitki başına "kendi gölgesi". Görsellerin '
                'GERÇEK piksellerinden çıkarıldı: en karanlık %%%d dilimin kanal '
                'medyanı, hue korunarak en parlak kanal %d olacak şekilde ölçeklendi. '
                'Kontrast en kötü hâl (bandın altında bembeyaz fotoğraf) üzerinden '
                'hesaplandı ve hepsi AA üstünde. GEÇİCİ: hero deneme anahtarı '
                'kaldırıldığında bu dosya da gider. VERİTABANINA YAZILMAZ — şema '
                'değişikliği ayrı onay ister.'
            ) % (int(DARK_QUANTILE * 100), MAX_CHANNEL),
            'uretenScript': 'scripts/extract-hero-shadow.py',
            'bandTopAlpha': BAND_TOP_ALPHA,
            'bandBottomAlpha': BAND_BOTTOM_ALPHA,
            'aaEsigi': AA_NORMAL,
            'gorselSayisi': len(shadows),
        },
        'golgeler': shadows,
    }

    with open(OUT_JSON, 'w', encoding='utf-8', newline='\n') as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write('\n')

    print('\nYazıldı: %s (%d bitki)' % (OUT_JSON, len(shadows)))


if __name__ == '__main__':
    main()
