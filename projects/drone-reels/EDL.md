# Pelan shot v3 — Drone Reels TikTok 9:16 (55 s, 50 fps)

- **Rumah = subjek wajib dalam setiap shot.**
- Video menegak sahaja (0081 melintang dibuang). Laut (0092, 0093) dibuang. 0091 (bahagian dalam screenshot ustaz) dibuang.
- **Setiap klip dipakai sekali sahaja**, tiada ulangan.
- Speed ramp: laju 2x masuk/keluar setiap transition, ~1x di tengah.
- Transition 0.5 s pada setiap sambungan, cut atas beat, whoosh halus.
- Muzik: "Convergence" — Scott Buckley (CC BY 4.0). Mula di bahagian lembut lagu (53.85 s) + fade-in 1.5 s, naik perlahan ke rancak, **fade-out 4 s** di hujung. Kelantangan: satu gain tetap ke -14 LUFS (build-up lagu tidak diratakan), puncak -1.5 dBTP.
- Tiada teks dalam video (watermark PREVIEW hanya dalam preview).

| # | Masa (s) | Klip @ mula | Apa berlaku | Transition ke shot seterusnya |
|---|---|---|---|---|
| 1 | 0.00–10.66 | 0090 @ 0.5s | HOOK: menara merah-putih dari atas, berpusing; rumah di atas frame lalu ke tengah | Spin (pusing kanan + motion blur) |
| 2 | 10.66–28.00 | 0089 @ 0.0s | Bird's eye condong: turun ke arah rumah, taman perumahan & menara di sekeliling | Zoom menembusi + motion blur |
| 3 | 28.00–32.51 | 0095 @ 4.0s | Spiral dari atas: rumah + deretan bumbung solar | Spin (pusing kiri + motion blur) |
| 4 | 32.51–37.98 | 0094 @ 4.5s | Turun rapat ke bumbung rumah (top-down) | Whip pan + motion blur |
| 5 | 37.98–55.00 | 0096 @ 0.0s | OUTRO: undur & naik tinggi — rumah di tengah taman, hutan & bukit | Fade ke hitam |

Bina semula: `python3 scripts/make_edl.py && python3 scripts/build.py preview` (atau `final` 1080×1920 / `final4k` 2160×3840).
