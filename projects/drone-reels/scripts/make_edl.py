#!/usr/bin/env python3
"""Tulis edl.json v3 — permintaan ustaz:
- video menegak (TikTok) sahaja: klip 0081 (melintang) dibuang
- rumah wajib dalam setiap shot; laut (0092, 0093) dan 0091 (screenshot ustaz) dibuang
- setiap klip dipakai SEKALI sahaja, tiada ulangan
- transition licin pada setiap sambungan; tempoh ikut footage (tak dipaksa 1 minit)
Muzik "Convergence" (Scott Buckley, CC BY 4.0): mula di bahagian lembut (53.85 s) dengan fade-in,
naik perlahan ke rancak, fade-out 4 s di hujung.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MUSIC_IN = 53.85          # awal bahagian lembut lagu (selepas 53.9 s), naik perlahan ke rancak
HI, R_IN, R_OUT = 2.0, 0.8, 0.6   # speed ramp: laju 2x di tepi transition
# (klip, in, out sumber, transition KE shot seterusnya, keterangan)
clips = [
 ("0090_ms.MP4", 0.5, 11.85, "spin", "HOOK: menara merah-putih dari atas, berpusing; rumah di atas frame lalu ke tengah"),
 ("0089_ms.MP4", 0.0, 18.2, "zoom", "Bird's eye condong: turun ke arah rumah, taman perumahan & menara di sekeliling"),
 ("0095_ms.MP4", 4.0, 9.25, "spinl", "Spiral dari atas: rumah + deretan bumbung solar"),
 ("0094_ms.MP4", 4.5, 10.4, "whip", "Turun rapat ke bumbung rumah (top-down)"),
 ("0096_ms.MP4", 0.0, 17.55, None, "OUTRO: undur & naik tinggi — rumah di tengah taman, hutan & bukit"),
]
n = len(clips)
def ramps(i):
    return (1, 1 if i < n - 1 else 0)   # semua ada ramp masuk (hook juga), ramp keluar kecuali akhir
def dur(i, S, lo):
    a, b = ramps(i)
    return (S - HI * (R_IN / 2 * a + R_OUT / 2 * b)) / lo + R_IN / 2 * a + R_OUT / 2 * b
nom = [dur(i, c[2] - c[1], 1.0) for i, c in enumerate(clips)]
total = round(sum(nom) * 2) / 2
music_in = MUSIC_IN
beats = [b - music_in for b in json.load(open(os.path.join(
    ROOT, "assets/music/convergence-scott-buckley.beats.json")))["beatTimes"] if b >= music_in - 0.01]
cuts, acc = [0.0], 0.0
for d in nom[:-1]:
    acc += d
    cuts.append(round(min(beats, key=lambda b: abs(b - acc)), 3))
cuts.append(total)
shots = []
for i, (clip, a0, a1, tr, desc) in enumerate(clips):
    D, S = cuts[i + 1] - cuts[i], a1 - a0
    ri, ro = ramps(i)
    k_in, k_out = R_IN / 2 * ri + R_OUT / 2 * ro, R_IN / 2 * ri + R_OUT / 2 * ro
    lo = (S - HI * k_in) / (D - k_out)
    assert lo >= 0.83, (clip, lo)
    keys = [(0, HI), (R_IN, lo)] if ri else [(0, lo)]
    keys += [(D - R_OUT, lo), (D, HI)] if ro else [(D, lo)]
    shots.append({"start": cuts[i], "end": cuts[i + 1], "clip": clip, "in": a0,
                  "speed_keys": [[round(t, 4), round(v, 4)] for t, v in keys],
                  "trans_in": clips[i - 1][3] if i else None, "trans_out": tr, "desc": desc})
edl = {"duration": total, "fps": 50, "size": [1080, 1920], "bpm": 120, "transition_half": 0.25,
       "music": {"file": "assets/music/convergence-scott-buckley.mp3", "title": "Convergence",
                 "artist": "Scott Buckley", "license": "CC BY 4.0", "in": music_in, "fade_in": 1.5, "fade_out": 4.0},
       "sfx": {"whoosh": "assets/sfx/whoosh-short.mp3", "whoosh_gain": -8}, "shots": shots}
json.dump(edl, open(os.path.join(ROOT, "edl.json"), "w"), indent=1, ensure_ascii=False)
print("jumlah", total, "s, muzik dari", music_in)
for s in shots:
    print(f"  {s['start']:6.2f}-{s['end']:6.2f}  {s['clip']}  speed {s['speed_keys']}  -> {s['trans_out']}")
