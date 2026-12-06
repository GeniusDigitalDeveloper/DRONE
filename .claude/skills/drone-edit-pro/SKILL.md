---
name: drone-edit-pro
description: Skill induk untuk edit video drone gaya editor pro. Mula di sini untuk apa-apa permintaan edit footage drone (DJI, Mavic, Mini, Air, Avata), video hartanah, bangunan, pelancongan, majlis atau aerial showcase. Memberi aliran kerja 7 langkah dan menunjuk ke skill drone-* yang betul bagi setiap langkah.
---

# Drone Edit Pro — aliran kerja 7 langkah

Semua alat percuma. Ikut urutan; setiap langkah ada skill sendiri.

| # | Langkah | Skill | Hasil |
|---|---------|-------|-------|
| 0 | Tiada footage? | `drone-free-footage` | Stok 4K / prompt AI |
| 1 | Prep & pilih klip | `drone-footage-prep` | Backup, proxy, profil warna, senarai klip terbaik |
| 2 | Betulkan teknikal | `drone-stabilize-and-fix` | Horizon lurus, stabil, tiada jello/flicker |
| 3 | Warna | `drone-color-grading` | Rec.709 neutral, warna sepadan antara klip |
| 4 | Cerita & potong | `drone-cinematic-storytelling` | Susunan shot, hook 3 saat, cut ikut beat |
| 5 | Bunyi | `drone-sound-design` | Muzik bebas royalti, SFX, -14 LUFS |
| 6 | Eksport | `drone-export-delivery` | YouTube 16:9, Reels/TikTok 9:16, semakan akhir |

## Peraturan editor pro

1. **Jangan ubah fail asal.** Kerja atas salinan/proxy; raw kekal di `footage/raw/` (gitignore).
2. **Tanya brief dulu** jika tiada: nisbah (16:9 / 9:16), durasi, tajuk/teks, logo, mood muzik, platform.
3. **Hook 3 saat pertama** = shot paling cantik atau paling dramatik, bukan establishing yang membosankan.
4. **Susunan**: wide establishing → approach → detail → reveal paling kuat → outro tenang.
5. **Panjang shot** 2–5 s (drone perlahan boleh 6 s). Jangan biar satu gerakan berulang dua kali berturut-turut.
6. **Transisi**: cut biasa ialah lalai. Slide/whip hanya bila arah gerakan drone sepadan antara dua shot.
7. **Warna natural**: elak saturasi berlebihan dan teal-orange pekat melainkan diminta.
8. **Preview dulu, render final kemudian.** Tunjuk draf (resolusi rendah + watermark PREVIEW) dan tunggu kelulusan.
9. **Selamat 9:16**: crop 9:16 dari 1920×1080 hanya 608 px lebar (1080×9/16 = 31.6% lebar). Pastikan subjek utama dalam tetingkap itu; jika subjek di tepi, gerakkan crop per shot (reframe track) dan jangan crop teks 16:9 — susun semula teks untuk 9:16.

## Struktur projek cadangan

```
projects/<nama>/
  footage/raw/        # asal (gitignore)
  footage/proxy/      # 1080p H.264 untuk edit
  assets/             # logo, muzik, sfx, LUT
  EDL.md              # senarai shot: klip, in, out, tujuan
  index.html          # komposisi HyperFrames (jika guna HyperFrames)
```

## Alat editor

- **HyperFrames** (`npx hyperframes`) — edit sebagai HTML + GSAP, preview di browser, render deterministik. Sesuai untuk agen AI.
- **DaVinci Resolve** (percuma) — grading & stabilisasi lanjutan.
- **CapCut** — edit pantas untuk Reels/TikTok.
- **ffmpeg/ffprobe** — prep, proxy, analisis, eksport.

## Semakan akhir (sebelum serah)

- [ ] Horizon lurus di setiap shot
- [ ] Tiada flicker / jello ketara
- [ ] Warna sepadan antara klip (langit, rumput, bumbung)
- [ ] Teks dalam title-safe 80%, logo jelas
- [ ] Muzik -14 LUFS integrated, true peak ≤ -1 dBTP, fade out bersih
- [ ] Kredit muzik (jika CC BY) dalam deskripsi
