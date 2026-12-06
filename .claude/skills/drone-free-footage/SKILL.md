---
name: drone-free-footage
description: Dapatkan footage drone bila pengguna tiada klip sendiri - cari stok aerial 4K percuma (Pexels, Pixabay, Mixkit) atau tulis prompt siap guna untuk penjana video AI (Google Flow/Veo, Kling, Wan). Guna bila diminta "cari footage drone", "b-roll aerial", "stok drone percuma" atau "prompt AI untuk shot drone".
---

# Footage drone percuma

Guna footage pengguna dahulu. Skill ini hanya bila tiada atau perlu b-roll tambahan.

## 1. Stok percuma (lesen bebas guna komersial)

| Sumber | Lesen | Nota |
|--------|-------|------|
| Pexels Videos (`pexels.com/search/videos/drone`) | Pexels License, tiada atribusi wajib | API percuma: `https://api.pexels.com/videos/search?query=aerial+city&orientation=landscape&size=large` (header `Authorization: <key>`) |
| Pixabay Videos (`pixabay.com/videos/search/drone`) | Pixabay Content License | API: `https://pixabay.com/api/videos/?key=<key>&q=aerial+beach` |
| Mixkit (`mixkit.co/free-stock-video/drone`) | Mixkit Free License | Muat turun terus, tiada akaun |

Kata kunci berguna: `aerial`, `drone`, `bird's eye`, `top down`, `orbit`, `flyover`, `sunrise coast`, `malaysia`, `kampung`, `paddy field`, `mosque aerial`, `city skyline night`.

Semak sebelum guna:
- Resolusi ≥ 3840×2160 untuk output 4K; ≥ 1920×1080 untuk 1080p.
- Frame rate sama dengan projek (25/30/60).
- Tiada logo/jenama/orang yang boleh dikenal pasti tanpa izin.
- Simpan URL sumber + lesen dalam `assets/CREDITS.md`.

## 2. Prompt AI (Google Flow / Veo, Kling, Wan)

Struktur prompt: **[jenis shot] + [subjek] + [lokasi] + [masa/cahaya] + [gerakan kamera] + [gaya] + [teknikal]**.

Templat:

```
Cinematic aerial drone shot, slow forward push over {subjek} in {lokasi},
{golden hour / soft morning light / blue hour}, gentle {orbit / rise / pull-back} camera move,
natural colors, realistic, 4K, 24fps, no text, no watermark, stable horizon.
```

Contoh:
- Reveal: `Drone rises slowly from behind coconut palms to reveal a red-roofed community hall, Kuantan Malaysia, soft morning light, realistic, 4K.`
- Orbit: `Smooth 180-degree drone orbit around a modern two-storey hall with a car park, midday, natural color, 4K.`
- Outro: `Wide calm aerial of a tropical coastline at sunrise, slow pull-back, haze over the sea, 4K.`

Negatif (jika alat sokong): `text, watermark, warped buildings, flicker, fisheye distortion, oversaturated`.

## 3. Selepas dapat

Hantar ke `drone-footage-prep` (proxy + profil warna), dan padankan warna dengan footage asal dalam `drone-color-grading`. Labelkan klip AI dengan jelas dalam EDL.
