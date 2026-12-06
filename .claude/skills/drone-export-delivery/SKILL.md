---
name: drone-export-delivery
description: Eksport video drone untuk penghantaran - YouTube 16:9 (1080p/4K), Instagram Reels dan TikTok 9:16 dengan crop selamat subjek, thumbnail, dan semakan akhir (loudness, resolusi, bitrate, warna). Guna ffmpeg atau HyperFrames render. Guna bila pengguna minta render final, eksport, atau versi untuk media sosial.
---

# Eksport & penghantaran

**Jangan render final sebelum pengguna luluskan preview.** Preview = resolusi rendah + watermark.

## Tetapan

| Platform | Resolusi | FPS | Codec | Bitrate |
|---|---|---|---|---|
| YouTube 1080p | 1920×1080 | 30/60 | H.264 High, yuv420p | 12–16 Mbps |
| YouTube 4K | 3840×2160 | 30/60 | H.264/H.265 | 45–68 Mbps |
| Reels / TikTok / Shorts | 1080×1920 | 30 | H.264 | 8–12 Mbps |

Audio: AAC 320 kbps, 48 kHz, -14 LUFS.

## Perintah

YouTube 1080p:

```bash
ffmpeg -i master.mov -c:v libx264 -preset slow -crf 17 -profile:v high -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 320k -ar 48000 -movflags +faststart youtube_1080p.mp4
```

HyperFrames: `npx hyperframes render -o renders/final_1080p.mp4` (lihat `npx hyperframes render --help` untuk `--quality`, `--fps`).

9:16 dari master 16:9 (crop tengah; ubah `x` jika subjek bukan di tengah):

```bash
ffmpeg -i youtube_1080p.mp4 -vf "crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920:flags=lanczos" \
  -c:v libx264 -crf 18 -c:a copy reels_1080x1920.mp4
```

Untuk hasil terbaik, buat komposisi 9:16 berasingan dengan `object-position` per shot supaya subjek tidak terpotong, dan susun teks semula (jangan crop teks 16:9).

Thumbnail: `ffmpeg -ss <saat_reveal> -i final.mp4 -frames:v 1 -q:v 2 thumb.jpg`

## Semakan akhir

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,bit_rate -of compact final.mp4
ffmpeg -i final.mp4 -af loudnorm=I=-14:TP=-1:print_format=summary -f null - 2>&1 | tail -12
```

- [ ] Resolusi & FPS betul
- [ ] -14 LUFS ±1, true peak ≤ -1
- [ ] Tiada frame hitam/kosong di awal/akhir (selain fade sengaja)
- [ ] Teks dan logo tidak terpotong dalam 9:16
- [ ] Kredit muzik dalam deskripsi
- [ ] Nama fail: `<projek>_<platform>_<resolusi>_v<no>.mp4`
