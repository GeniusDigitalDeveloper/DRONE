#!/usr/bin/env python3
"""Sumber EDL: setiap shot = (klip, in, rate, beats, peranan). Cut atas beat lagu (73.9 BPM).
Jana edl.json:  python3 edl_src.py"""
import json
BEAT = 0.8115; SONG_IN = 71.04; FPS = 30
SHOTS = [
 # --- Babak 1: drone aesthetic (laut, pantai, kawasan Permata Camar)
 ("M0121.MP4",   1.40, 0.70, 6, "hook: drone dongak dari darat ke teluk & laut"),
 ("D0111.mp4",  16.00, 0.60, 4, "garis pantai panjang"),
 ("M0122.MP4",   2.00, 0.60, 2, "kilauan laut & ufuk"),
 ("D0112.mp4",   6.00, 0.60, 2, "ombak top-down"),
 ("D0113.mp4",   4.00, 0.60, 4, "wide kampung & langit"),
 ("M0118.MP4",   3.00, 0.60, 2, "top-down dewan"),
 ("M0119.MP4",   6.00, 0.60, 2, "drone bergerak atas dewan"),
 ("M0123.MP4",   3.00, 0.60, 4, "approach dewan + TAJUK"),
 # --- Babak 2: bikers tiba
 ("IMG_4158.MOV", 0.30, 0.75, 2, "motosikal di depan dewan"),
 ("D0114.mp4",  89.00, 0.60, 2, "drone ikut bikers (bahagian tenang, sebelum pusing)"),
 ("IMG_4214.MOV", 0.20, 0.75, 2, "barisan motosikal"),
 ("IMG_4217.MOV", 3.60, 0.75, 2, "Harley diparkir"),
 ("IMG_4220.MOV", 0.00, 0.75, 2, "motosikal (sebelum kamera berpusing)"),
 ("D0114.mp4",  94.00, 0.60, 2, "drone bikers di parkir (bahagian tenang)"),
 ("IMG_4222.MOV", 2.50, 0.75, 2, "motosikal masuk"),
 ("IMG_4223.MOV", 3.00, 0.75, 2, "kenderaan sokongan datang"),
 ("IMG_4224.MOV", 1.60, 0.75, 4, "kenderaan sokongan rasmi lalu"),
 ("IMG_4220.MOV", 5.60, 0.75, 2, "motosikal merah-putih (selepas pusing)"),
 ("IMG_4210.MOV", 4.00, 0.75, 2, "bikers bersama anak-anak"),
 ("D0114.mp4", 100.00, 0.60, 2, "drone: bikers di padang (bahagian tenang)"),
 # --- Babak 3: majlis
 ("M0120.MP4",   4.00, 0.60, 2, "drone kawasan dewan"),
 ("IMG_4181.MOV", 0.00, 0.75, 2, "hadirin"),
 ("IMG_4180.MOV", 6.00, 0.75, 4, "ucapan di bawah banner"),
 ("IMG_4178.MOV", 7.20, 0.75, 2, "hadirin mendengar"),
 ("IMG_4179.MOV", 4.50, 0.75, 2, "anak-anak"),
 ("IMG_4186.MOV", 3.00, 0.75, 4, "pan hadirin + banner"),
 ("IMG_4189.MOV", 2.00, 0.75, 2, "wide semua hadirin"),
 ("IMG_4188.MOV", 0.50, 0.75, 2, "bergambar"),
 ("IMG_4187.MOV", 3.40, 0.75, 2, "bergambar beramai-ramai"),
 ("M0124.MP4",   3.00, 0.60, 2, "drone tolak ke bumbung dewan"),
 ("D0113.mp4",  54.00, 0.60, 2, "drone orbit dewan"),
 ("M0125.MP4",   4.00, 0.60, 4, "drone pull-back"),
 # --- Babak 4: penutup (permintaan ustaz: kompang & bikers keluar pagar paling akhir)
 ("IMG_4202.MOV", 5.30, 0.75, 4, "kompang"),
 ("IMG_4207.MOV", 3.00, 0.75, 4, "kompang"),
 ("IMG_4225.MOV", 8.50, 0.75, 4, "bikers keluar pagar"),
 ("IMG_4225.MOV",24.00, 0.75, 4, "bikers keluar pagar (dekat), fade ke hitam"),
]
beats = 0; shots = []
for i, (clip, tin, rate, nb, role) in enumerate(SHOTS, 1):
    s = round(beats * BEAT * FPS) / FPS; beats += nb; e = round(beats * BEAT * FPS) / FPS
    shots.append({"id": f"s{i:02d}", "clip": clip, "start": s, "end": e, "in": tin, "rate": rate, "role": role})
dur = shots[-1]["end"]
edl = {"_note": "Dijana oleh edl_src.py. start/end = saat video; in = saat dalam klip raw; rate <1 = slow-mo. Cut atas beat lagu.",
       "fps": FPS, "width": 2160, "height": 3840,
       "music": {"src": "assets/music/rahmat-kekasihku.mp3", "title": "Kekasihku", "artist": "Rahmat",
                 "song_in": SONG_IN, "duration": dur, "fade_in": 1.2, "fade_out": 4.5,
                 "note": "Mula sejurus sebelum lirik 'Di sisi terlenalah setia' (vokal 1:12.3), tamat sebelum korus kedua"},
       "titles": [
         {"text": "RMC MONSOON RIDE 2026", "sub": "bersama anak-anak Permata Camar", "start": shots[7]["start"] + 0.3, "end": shots[7]["end"] - 0.1},
         {"text": "Terima kasih", "sub": "", "start": dur - 5.0, "end": dur - 0.6}],
       "shots": shots}
json.dump(edl, open("edl.json", "w"), indent=1)
print(len(shots), "shots,", f"{dur:.2f}s")
