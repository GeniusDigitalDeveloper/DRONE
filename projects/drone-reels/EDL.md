# Pelan shot v2 — Drone Reels 9:16 (60 s, 50 fps)

**Rumah = subjek wajib dalam setiap shot.** Shot tanpa rumah, shot laut dan shot statik dibuang.
Muzik: "Convergence" — Scott Buckley (CC BY 4.0), 120 BPM, lagu 156.0 s → 216.0 s (lagu tamat semula jadi di hujung video).
Semua cut atas beat. Tiada teks. Video sahaja (foto tidak digunakan).

| # | Masa (s) | Klip @ mula | Kelajuan | Apa berlaku |
|---|---|---|---|---|
| 1 | 0.00–1.82 | 0095 @ 0.0s | 2.0x → 1.0x (ramp) | HOOK: spiral top-down atas rumah (speed ramp) |
| 2 | 1.82–5.34 | 0081 @ 3.4s | 1.0x | Naik dari depan rumah, lepasi bumbung, langit senja + kelapa · whip masuk |
| 3 | 5.34–7.34 | 0089 @ 0.0s | 1.6x | Bird's eye condong, rumah di tengah, taman perumahan di belakang |
| 4 | 7.34–9.34 | 0094 @ 0.0s | 1.6x | Top-down turun ke arah rumah |
| 5 | 9.34–11.66 | 0096 @ 0.0s | 1.8x | Gerak sisi: rumah + deretan bumbung solar |
| 6 | 11.66–14.16 | 0091 @ 4.5s | 1.8x → 1.0x (ramp) | Top-down berpusing ke rumah (speed ramp) |
| 7 | 14.16–16.18 | 0089 @ 3.5s | 1.75x | Bird's eye makin dekat ke rumah |
| 8 | 16.18–18.16 | 0090 @ 3.0s | 1.6x | Menara lalu, rumah di tengah (top-down berpusing) |
| 9 | 18.16–20.66 | 0095 @ 3.2s | 1.3x | Spiral: rumah dengan bumbung solar di belakang |
| 10 | 20.66–23.66 | 0096 @ 4.0s | 1.2x | Undur & naik: rumah + taman perumahan |
| 11 | 23.66–26.16 | 0089 @ 7.0s | 1.8x | Bird's eye ke depan atas rumah · whip masuk |
| 12 | 26.16–28.16 | 0094 @ 3.4s | 1.5x | Top-down rapat ke bumbung rumah |
| 13 | 28.16–30.16 | 0090 @ 6.4s | 1.5x | Top-down berpusing atas rumah |
| 14 | 30.16–32.00 | 0091 @ 9.9s | 0.9x | Top-down: rumah + kebun di sebelah |
| 15 | 32.00–34.50 | 0089 @ 11.5s | 2.0x → 1.2x (ramp) | Approach: menara depan, rumah di tengah (speed ramp) · whip masuk |
| 16 | 34.50–36.50 | 0090 @ 9.4s | 1.25x | Top-down rumah, jalan & pokok kelapa |
| 17 | 36.50–38.50 | 0095 @ 6.5s | 1.4x | Spiral akhir: rumah + taman perumahan |
| 18 | 38.50–40.53 | 0094 @ 6.4s | 0.95x | Top-down rumah (perlahan) |
| 19 | 40.53–45.00 | 0096 @ 7.6s | 1.3x → 0.83x (ramp) | HERO: naik tinggi, rumah + taman + hutan + bukit (speed ramp) · whip masuk |
| 20 | 45.00–47.50 | 0089 @ 15.5s | 0.84x | Slow-mo: rumah di tengah, menara di depan |
| 21 | 47.50–50.16 | 0094 @ 8.3s | 0.83x | Slow-mo top-down bumbung rumah |
| 22 | 50.16–60.00 | 0096 @ 12.4s | 0.52x | OUTRO: rumah kecil di tengah pemandangan luas & bukit, fade ke hitam |

## Dibuang

- 0092, 0093: laut (tiada rumah).
- 0081 0–3.4 s: shot statik depan rumah (nampak plat kereta); 0081 9.5 s ke atas: rumah keluar frame (pan taman, pantai, menara).
- 0091 1–4 s: hutan sahaja. 0090 0–3 s: menara sahaja, rumah terlalu kecil.

## Teknikal

- Semua klip **Normal Rec.709** (bukan D-Log): tiada LUT; kontras diregang automatik per shot, saturasi 1.12, vibrance ringan.
- MasterShots 1512×2688 terus 9:16; 0081 (4K 16:9) di-crop 9:16 ikut rumah.
- Horizon lurus, tiada goyang ketara, tiada propeller dalam frame.
- Outro 0.52x guna optical-flow (minterpolate) supaya slow-mo licin.
- Bina semula: `python3 scripts/make_edl.py && python3 scripts/build.py preview` (atau `final`).
