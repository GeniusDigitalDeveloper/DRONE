# Pelan shot — Drone Reels 9:16 (60 s, 50 fps)

Muzik: "Newer Wave" — Kevin MacLeod (CC BY 4.0), 110 BPM, mula pada 20.2 s lagu.
Semua cut atas beat. Bahagian muzik: 0 s hook · 17.3 s build · **34.9 s lift (hero)** · 52.4 s outro.
Tiada teks dalam video. Gambar (foto) tidak digunakan, video sahaja.

| # | Masa (s) | Klip @ mula | Kelajuan | Apa berlaku |
|---|---|---|---|---|
| 1 | 0.00–2.18 | 0090 @ 0.0s | 1.2x | HOOK: top-down menara merah-putih berpusing (vertigo) |
| 2 | 2.18–4.37 | 0081 @ 4.3s | 1.0x | Drone naik atas bumbung, pokok kelapa + langit senja · whip masuk |
| 3 | 4.37–6.55 | 0081 @ 8.0s | 1.0x | Terbang ke depan atas lorong, nampak taman perumahan |
| 4 | 6.55–8.73 | 0081 @ 14.0s | 2.5x | Pan taman perumahan, awan senja (dilajukan 2.5x) |
| 5 | 8.73–10.91 | 0089 @ 1.0s | 1.6x | Bird's eye condong, turun ke arah kampung |
| 6 | 10.91–13.09 | 0089 @ 12.0s | 2.4x → 0.83x (ramp) | Approach menara: SPEED RAMP laju -> perlahan |
| 7 | 13.09–15.27 | 0090 @ 3.0s | 1.6x | Menara yang sama dari atas (motion-match), menara keluar frame |
| 8 | 15.27–17.33 | 0091 @ 1.0s | 1.45x | Top-down berpusing atas hutan & jalan |
| 9 | 17.33–19.36 | 0094 @ 0.5s | 1.6x | Top-down turun ke rumah · whip masuk |
| 10 | 19.36–21.54 | 0095 @ 3.8s | 2.2x → 1.0x (ramp) | Orbit/spiral top-down, dedah bumbung solar: SPEED RAMP |
| 11 | 21.54–23.72 | 0096 @ 0.0s | 1.8x | Gerak sisi atas deretan bumbung solar (motion-match) |
| 12 | 23.72–25.91 | 0096 @ 4.2s | 1.8x | Undur & naik, nampak deretan rumah |
| 13 | 25.91–28.09 | 0081 @ 22.0s | 2.2x | Taman perumahan + awan senja merah jambu |
| 14 | 28.09–30.27 | 0081 @ 32.0s | 1.6x | Pan ke pantai (whip pan) · whip masuk |
| 15 | 30.27–32.45 | 0089 @ 5.0s | 1.6x | Bird's eye bergerak ke depan |
| 16 | 32.45–34.92 | 0081 @ 36.0s | 1.4x | Menara di depan laut (crop ikut menara) |
| 17 | 34.92–39.28 | 0092 @ 1.3s | 1.6x → 0.83x (ramp) | HERO: naik & dongak, dedah pantai, laut, pulau. SPEED RAMP pada lift muzik · whip masuk |
| 18 | 39.28–41.46 | 0081 @ 41.0s | 1.3x | Teluk & pulau (motion-match pantai) |
| 19 | 41.46–43.64 | 0081 @ 44.0s | 1.5x | Pan dari pantai ke hutan & jalan |
| 20 | 43.64–45.82 | 0091 @ 5.5s | 1.6x | Top-down berpusing ke rumah |
| 21 | 45.82–48.00 | 0094 @ 5.0s | 1.6x → 0.83x (ramp) | Top-down turun rapat ke rumah: ramp perlahan |
| 22 | 48.00–52.36 | 0096 @ 10.5s | 1.6x → 0.83x (ramp) | HERO 2: naik tinggi, nampak bukit & bandar. SPEED RAMP |
| 23 | 52.36–56.18 | 0092 @ 6.55s | 0.83x | Outro: laut & langit senja merah jambu (slow-mo) |
| 24 | 56.18–60.00 | 0093 @ 1.0s | 0.83x | Outro: laut tenang, fade ke hitam |

## Klip dibuang / tidak dipakai

- 0081 0–4 s: drone masih di tanah depan rumah (nampak plat kereta).
- 0092 0–1.2 s: kabur (gerakan terlalu laju).
- Semua foto JPG: ustaz minta video sahaja.

## Teknikal

- Semua klip profil **Normal Rec.709** (bukan D-Log), jadi tiada LUT; kontras diregang automatik per shot + saturasi 1.12 + vibrance ringan.
- MasterShots (0089–0096) asal menegak 1512×2688, terus 9:16. Klip 0081 (4K 16:9) di-crop 9:16 ikut subjek (`cx` dalam edl.json).
- Horizon semua klip lurus, tiada goyang ketara (gimbal + MasterShots); tiada propeller dalam frame.
- Bina semula: `python3 scripts/make_edl.py && python3 scripts/build.py preview` (atau `final`).
