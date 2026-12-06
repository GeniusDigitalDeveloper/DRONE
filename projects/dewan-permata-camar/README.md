# Dewan Permata Camar — video drone (HyperFrames)

**Klien:** Permata Cahaya Makmur Sdn. Bhd. · **Lokasi:** Kuantan, Pahang
**Output:** 16:9, 1920×1080, 30 fps, 60.9 s · **Status:** PREVIEW (belum render final)

## Struktur cerita — "sehari di Dewan Permata Camar"

| Masa | Babak | Isi |
|---|---|---|
| 0:00–0:03.5 | Hook | Matahari terbit atas Laut China Selatan (shot paling cantik) + animasi logo PCM |
| 0:03.5–0:08 | Hook bangunan | Orbit dewan cahaya pagi + tajuk slide-in, kemudian fade out |
| 0:08–0:17 | Pagi | Wide kampung → approach top-down → turun ke bumbung |
| 0:17–0:27 | Tengah hari | Wide pantai → orbit dewan penuh kereta → terbang dari laut (build) |
| 0:27.2 | **Drop muzik** | Reveal dari pokok kelapa ke dewan |
| 0:27–0:40 | Tengah hari | Fasad depan, top-down bumbung, low pass |
| 0:40–0:44.6 | Petang | Top-down berputar, approach |
| 0:44.6–0:50.4 | **Reveal paling kuat** | Push-in ke tulisan "DEWAN PERMATA CAMAR" di bumbung, pada puncak muzik |
| 0:50.4–0:60.9 | Outro | Pull-back tenang ke laut & bukit, logo muncul, fade ke hitam (tanpa teks) |

Senarai shot penuh (klip, in, out, tujuan): [`edl.json`](edl.json). Cut diletak atas beat muzik (114 BPM, `npx hyperframes beats`).

## Transisi

Cut biasa sebagai lalai. Slide hanya di 4 cut yang arah gerakan drone sepadan (diukur dengan phase correlation):
3.54 s ← (pan kanan matahari terbit → dewan), 14.45 s ↓ (drone ke depan), 37.77 s ↑, 40.40 s → (tengah hari → petang). Dissolve 0.8 s ke outro. Whoosh halus pada setiap slide.

## Warna

Footage DJI MasterShots = Rec.709 Normal (bukan D-Log), 4K HEVC 10-bit. Pembetulan neutral per shot dalam [`grades.json`](grades.json) (diaplikasi dengan `npx hyperframes media-treatment`):
- Pagi: exposure +0.12–0.16, hitam berkabus diturunkan, shadow +0.12, sejuk sedikit (-0.04) untuk neutralkan cast hangat.
- Tengah hari: highlights -0.2 untuk jaga detail langit, shadow +0.12, pembetulan biru pada shot pantai.
- Petang mendung: exposure +0.16–0.24, shadow +0.15.
- Tiada LUT kreatif, tiada teal-orange; saturasi dikurangkan sedikit pada bumbung merah yang memenuhi frame.

## 9:16 (Reels/TikTok)

[`reframe916.json`](reframe916.json): kedudukan bumbung dewan dikesan setiap 0.5 s → track x crop 608×1080 per shot. Dewan muat penuh dalam crop untuk semua shot wide/medium; untuk close-up bumbung (lebih lebar dari 608 px) crop dipusatkan pada dewan supaya tulisan nama kekal dalam frame. Teks tajuk perlu disusun semula untuk versi 9:16 (jangan crop teks 16:9).

## Bina semula

```bash
bash scripts/download_raw.sh ../../footage/raw          # 15 klip raw dari Google Drive (~3.4 GB)
python3 scripts/prep_segments.py ../../footage/raw      # potong segmen 1080p ke assets/footage/
python3 scripts/build_index.py && bash scripts/apply_grades.sh
npx hyperframes check
npx hyperframes preview --background                    # Studio
npx hyperframes render -q delivery -o renders/final.mp4 # FINAL — hanya selepas preview diluluskan
```

Kredit muzik: lihat [`CREDITS.md`](CREDITS.md).
