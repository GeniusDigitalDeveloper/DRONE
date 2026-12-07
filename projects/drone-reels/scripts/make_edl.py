#!/usr/bin/env python3
"""Tulis edl.json: pelan shot v2 — rumah wajib dalam SETIAP shot.

Muzik: "Convergence" (Scott Buckley, CC BY 4.0), 120 BPM; video = lagu 156.03 s -> 216.03 s
(lagu tamat secara semula jadi di hujung video). Masa cut di-snap ke beat sebenar.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MUSIC_IN = 156.03
beats = [b - MUSIC_IN for b in json.load(open(os.path.join(
    ROOT, "assets/music/convergence-scott-buckley.beats.json")))["beatTimes"]
         if MUSIC_IN - 0.01 <= b <= MUSIC_IN + 61]
snap = lambda t: 0.0 if t == 0 else (60.0 if t >= 60 else round(min(beats, key=lambda b: abs(b - t)), 2))
L = "0081_video.mp4"
# (mula, tamat, klip, in, kelajuan, cx crop 16:9, keterangan, ekstra)
shots = [
 (0.0, 2.0, "0095_ms.MP4", 0.0, [2.0, 1.0], None, "HOOK: spiral top-down atas rumah (speed ramp)", {"whip_out": True}),
 (2.0, 5.5, L, 3.4, 1.0, [0.48, 0.60], "Naik dari depan rumah, lepasi bumbung, langit senja + kelapa", {"whip_in": True}),
 (5.5, 7.5, "0089_ms.MP4", 0.0, 1.6, None, "Bird's eye condong, rumah di tengah, taman perumahan di belakang", {}),
 (7.5, 9.5, "0094_ms.MP4", 0.0, 1.6, None, "Top-down turun ke arah rumah", {}),
 (9.5, 11.5, "0096_ms.MP4", 0.0, 1.8, None, "Gerak sisi: rumah + deretan bumbung solar", {}),
 (11.5, 14.0, "0091_ms.MP4", 4.5, [1.8, 1.0], None, "Top-down berpusing ke rumah (speed ramp)", {}),
 (14.0, 16.0, "0089_ms.MP4", 3.5, 1.75, None, "Bird's eye makin dekat ke rumah", {}),
 (16.0, 18.0, "0090_ms.MP4", 3.0, 1.6, None, "Menara lalu, rumah di tengah (top-down berpusing)", {}),
 (18.0, 20.5, "0095_ms.MP4", 3.2, 1.3, None, "Spiral: rumah dengan bumbung solar di belakang", {}),
 (20.5, 23.5, "0096_ms.MP4", 4.0, 1.2, None, "Undur & naik: rumah + taman perumahan", {"whip_out": True}),
 (23.5, 26.0, "0089_ms.MP4", 7.0, 1.8, None, "Bird's eye ke depan atas rumah", {"whip_in": True}),
 (26.0, 28.0, "0094_ms.MP4", 3.4, 1.5, None, "Top-down rapat ke bumbung rumah", {}),
 (28.0, 30.0, "0090_ms.MP4", 6.4, 1.5, None, "Top-down berpusing atas rumah", {}),
 (30.0, 32.0, "0091_ms.MP4", 9.9, 0.9, None, "Top-down: rumah + kebun di sebelah", {"whip_out": True}),
 (32.0, 34.5, "0089_ms.MP4", 11.5, [2.0, 1.2], None, "Approach: menara depan, rumah di tengah (speed ramp)", {"whip_in": True}),
 (34.5, 36.5, "0090_ms.MP4", 9.4, 1.25, None, "Top-down rumah, jalan & pokok kelapa", {}),
 (36.5, 38.5, "0095_ms.MP4", 6.5, 1.4, None, "Spiral akhir: rumah + taman perumahan", {}),
 (38.5, 40.5, "0094_ms.MP4", 6.4, 0.95, None, "Top-down rumah (perlahan)", {"whip_out": True}),
 (40.5, 45.0, "0096_ms.MP4", 7.6, [1.3, 0.83], None, "HERO: naik tinggi, rumah + taman + hutan + bukit (speed ramp)", {"whip_in": True}),
 (45.0, 47.5, "0089_ms.MP4", 15.5, 0.84, None, "Slow-mo: rumah di tengah, menara di depan", {}),
 (47.5, 50.0, "0094_ms.MP4", 8.3, 0.83, None, "Slow-mo top-down bumbung rumah", {}),
 (50.0, 60.0, "0096_ms.MP4", 12.4, 0.52, None, "OUTRO: rumah kecil di tengah pemandangan luas & bukit, fade ke hitam", {"interp": True}),
]
out = []
for t0, t1, c, i, sp, cx, desc, ex in shots:
    d = {"start": snap(t0), "end": snap(t1), "clip": c, "in": i, "speed": sp, "desc": desc}
    if cx is not None: d["cx"] = cx
    d.update(ex); out.append(d)
edl = {"duration": 60.0, "fps": 50, "size": [1080, 1920], "bpm": 120,
 "music": {"file": "assets/music/convergence-scott-buckley.mp3", "title": "Convergence",
           "artist": "Scott Buckley", "license": "CC BY 4.0", "in": MUSIC_IN, "fade_out": 2.0},
 "sfx": {"whoosh": "assets/sfx/whoosh-short.mp3", "whoosh_gain": -8}, "shots": out}
json.dump(edl, open(os.path.join(ROOT, "edl.json"), "w"), indent=1, ensure_ascii=False)
print(len(out), "shot:", " ".join(f"{s['start']}" for s in out))
