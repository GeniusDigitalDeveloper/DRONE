# Kekasihku — RMC Monsoon Ride 2026 × Permata Camar (video drone + rakaman)

**Output:** 9:16 menegak, 4K 2160×3840, 30 fps, 1:22.8 · **Status:** siap — versi akhir 1080×1920 60fps (`renders/kekasihku_1080x1920_60fps.mp4`, ~32 Mbps).
**Lagu:** Rahmat — *Kekasihku*, mula 1:11.0 (sejurus sebelum lirik "Di sisi terlenalah setia", vokal 1:12.3) hingga 2:33.8 (fade di hujung instrumental, sebelum korus kedua). Fade in 1.2 s, fade out 6 s, -14 LUFS.

## Struktur (cut atas beat, 73.9 BPM)

Disusun ikut **masa rakaman sebenar** (metadata kamera):

| Masa video | Babak | Klip (masa rakaman) |
|---|---|---|
| 0:00–0:13 | Pembuka + bikers tiba | Drone M0123 + tajuk, IMG_4158 (09:04), 3 bahagian statik berlainan D0114 atas biker (09:51) |
| 0:13–0:31 | Ucapan | IMG_4178, **IMG_4180 satu shot berterusan**, IMG_4181, IMG_4179 (10:26) |
| 0:31–0:42 | Bergambar | IMG_4186–4189 (10:29) |
| 0:42–0:49 | Kompang (sekali sahaja) | IMG_4202 (10:33) |
| 0:49–1:07 | Bikers bersiap balik | IMG_4210–4224 (10:40–10:44) |
| 1:07–1:23 | Keluar pagar (paling akhir) | IMG_4225 satu shot (10:47) + "TERIMA KASIH", fade ke hitam |

Setiap klip telefon digunakan **sekali sahaja** — tiada shot berulang.

Senarai shot penuh: [`edl.json`](edl.json) (dijana oleh [`edl_src.py`](edl_src.py)). Klip yang tak digunakan (atas permintaan ustaz): IMG_4209; IMG_4207 (kompang kedua); drone laut/pantai/jalan (D0111, D0112, M0121, M0122); drone pan ke tepi/senget dan drone kawasan dewan (M0118, M0119, M0120, M0124, M0125, D0113). Bahagian kamera berpusing/pan laju dikesan automatik (`scripts/motion_scan.py`) dan dielakkan.

## Warna — cinematic

Footage: drone DJI 2.7K 10-bit tegak (Rec.709 Normal) + iPhone 1080p tegak. Setiap shot dapat satu LUT 3D 65³ (`work/lut/`, dijana `scripts/grade.py`):
1. **Pembetulan per-shot automatik** — black point (buang kabus drone), white point, exposure (gamma), white balance gray-world separa (neutralkan kuning dalam dewan). Override manual: [`grades.json`](grades.json).
2. **Look cinematic** ([`assets/lut/cinematic.cube`](assets/lut/cinematic.cube)) — kontras filmik toe/shoulder, vibrance terkawal (bumbung merah tak terlebih tepu), hijau neon dikalemkan, shadow teal halus + highlight hangat.
3. Grading dalam RGB 16-bit, upscale lanczos ke 4K + CAS sharpen, vignette lembut, grain filem.

Teks: **pengecualian khas ustaz untuk video ini** — tajuk gaya geng bikers, bukan Poppins biru: Anton tebal (dipilih supaya ejaan MONSOON jelas dibaca; gradien api kuning→oren→merah, outline hitam, animasi hentak masuk) + sari kata Bebas Neue. Dijana sebagai PNG oleh `scripts/title_png.py`.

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
# Versi 1080p 60fps (diminta ustaz): shot diproses semula pada 60fps dari footage asal 50/60fps
python3 scripts/prep_shots.py footage/raw --fps 60
python3 scripts/render.py --final --size 1080x1920 --fps 60   # renders/kekasihku_1080x1920_60fps.mp4
```
