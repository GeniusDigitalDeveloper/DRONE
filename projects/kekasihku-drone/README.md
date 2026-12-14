# Kekasihku — RMC Monsoon Ride 2026 × Permata Camar (video drone + rakaman)

**Output:** 9:16 menegak, 4K 2160×3840, 30 fps, 79.5 s · **Status:** PREVIEW (1080×1920) — menunggu kelulusan ustaz untuk render 4K.
**Lagu:** Rahmat — *Kekasihku*, mula 1:11.0 (sejurus sebelum lirik "Di sisi terlenalah setia", vokal 1:12.3) hingga 2:30.6 (sebelum korus kedua). Fade in 1.2 s, fade out 4.5 s, -14 LUFS.

## Struktur (cut atas beat, 73.9 BPM)

| Masa | Babak | Isi |
|---|---|---|
| 0:00–0:21 | Drone aesthetic | Drone dongak ke teluk & laut → pantai → kilauan laut → ombak → kampung → approach dewan + tajuk |
| 0:21–0:42 | Bikers tiba | Motosikal, drone ikut bikers (D0114 dipecah 3 bahagian tenang, bahagian berpusing laju dibuang), kenderaan sokongan |
| 0:42–1:01 | Majlis | Ucapan, hadirin, anak-anak, bergambar beramai-ramai |
| 1:01–1:07 | Drone | Push-in bumbung, orbit dewan, pull-back |
| 1:07–1:20 | Penutup | Kompang → bikers keluar pagar, fade ke hitam ("Terima kasih") |

Senarai shot penuh: [`edl.json`](edl.json) (dijana oleh [`edl_src.py`](edl_src.py)). Semua 31 klip video digunakan kecuali IMG_4209 (dibuang atas permintaan). Bahagian kamera berpusing/pan laju dikesan automatik (`scripts/motion_scan.py`) dan dielakkan.

## Warna — cinematic

Footage: drone DJI 2.7K 10-bit tegak (Rec.709 Normal) + iPhone 1080p tegak. Setiap shot dapat satu LUT 3D 65³ (`work/lut/`, dijana `scripts/grade.py`):
1. **Pembetulan per-shot automatik** — black point (buang kabus drone), white point, exposure (gamma), white balance gray-world separa (neutralkan kuning dalam dewan). Override manual: [`grades.json`](grades.json).
2. **Look cinematic** ([`assets/lut/cinematic.cube`](assets/lut/cinematic.cube)) — kontras filmik toe/shoulder, vibrance terkawal (bumbung merah tak terlebih tepu), hijau neon dikalemkan, shadow teal halus + highlight hangat.
3. Grading dalam RGB 16-bit, upscale lanczos ke 4K + CAS sharpen, vignette lembut, grain filem.

Teks: Poppins Bold, biru air `#4FC3F7` (ikut gaya tetap ustaz).

## Bina semula

```bash
bash scripts/download_raw.sh footage/raw        # ~3.5 GB dari Google Drive
python3 scripts/motion_scan.py footage/raw      # kesan pan/pusing laju
python3 edl_src.py                              # jana edl.json
python3 scripts/prep_shots.py footage/raw       # potong, slow-mo, stabilkan (vidstab)
python3 scripts/measure.py                      # ukur exposure/WB -> work/stats.json
python3 scripts/grade.py                        # LUT per-shot (perlu work/stats.json)
python3 scripts/render.py --preview             # renders/preview_1080x1920.mp4
python3 scripts/render.py --final               # renders/kekasihku_4K_2160x3840.mp4
```
