#!/usr/bin/env python3
"""Sumber EDL: setiap shot = (klip, in, rate, beats, peranan). Cut atas beat lagu (73.9 BPM).
Jana edl.json:  python3 edl_src.py"""
import json
BEAT = 0.8115; SONG_IN = 71.04; FPS = 30
SHOTS = [
 # --- Korus 1: pembuka + bikers tiba
 ("M0123.MP4",    3.00, 0.60,  6, "pembuka: approach dewan + TAJUK"),
 ("M0118.MP4",    2.00, 0.60,  4, "drone statik: top-down kompleks dewan"),
 ("IMG_4158.MOV", 0.30, 0.80,  4, "motosikal di depan dewan"),
 ("D0114.mp4",  124.30, 0.60,  2, "drone statik: biker melintas parkir"),
 ("IMG_4214.MOV", 0.20, 0.75,  2, "barisan motosikal"),
 ("IMG_4217.MOV", 3.60, 0.75,  2, "Harley diparkir"),
 ("IMG_4220.MOV", 0.10, 0.75,  2, "motosikal (sebelum kamera berpusing)"),
 ("D0114.mp4",  108.20, 0.60,  2, "drone statik: bikers dekat dewan"),
 ("IMG_4222.MOV", 0.30, 0.75,  4, "motosikal masuk"),
 ("IMG_4223.MOV", 3.00, 0.75,  2, "kenderaan sokongan datang"),
 ("IMG_4224.MOV", 1.00, 0.75,  4, "kenderaan sokongan rasmi lalu"),
 ("IMG_4220.MOV", 5.40, 0.75,  2, "motosikal merah-putih (selepas pusing)"),
 ("D0114.mp4",  100.00, 0.60,  2, "drone statik: rider di padang"),
 ("IMG_4210.MOV", 0.20, 0.80,  4, "bikers bersama anak-anak"),
 # --- Instrumental: drone statik atas kompleks
 ("M0120.MP4",    0.30, 0.60,  4, "drone pan perlahan atas dewan"),
 ("D0114.mp4",   63.80, 0.60,  2, "drone statik: dewan & gelanggang"),
 ("M0119.MP4",    9.40, 0.60,  2, "drone statik"),
 ("D0113.mp4",   65.00, 0.60,  2, "drone statik atas dewan"),
 ("D0114.mp4",   54.50, 0.60,  2, "drone statik top-down"),
 ("M0125.MP4",    9.20, 0.60,  4, "drone statik: pandangan luas"),
 ("D0113.mp4",   46.30, 0.60,  2, "drone statik ke dewan"),
 # --- Majlis & ucapan (kelajuan biasa)
 ("IMG_4181.MOV", 0.20, 1.00,  4, "hadirin"),
 ("IMG_4180.MOV", 0.50, 1.00,  6, "ucapan"),
 ("IMG_4178.MOV", 0.20, 1.00,  4, "hadirin mendengar"),
 ("IMG_4180.MOV",10.50, 1.00,  4, "ucapan"),
 ("IMG_4179.MOV", 0.20, 0.80,  2, "anak-anak"),
 ("IMG_4181.MOV", 6.90, 1.00,  2, "hadirin"),
 ("IMG_4180.MOV",17.00, 1.00,  2, "ucapan"),
 ("IMG_4186.MOV", 0.30, 0.80,  4, "pan hadirin + banner"),
 ("IMG_4189.MOV", 0.30, 1.00,  4, "semua hadirin"),
 ("IMG_4188.MOV", 0.30, 0.80,  4, "bergambar"),
 ("IMG_4187.MOV", 3.40, 0.75,  2, "bergambar beramai-ramai"),
 ("M0124.MP4",    0.50, 0.60,  2, "drone tolak ke bumbung dewan"),
 ("D0113.mp4",   70.00, 0.60,  2, "drone statik atas dewan"),
 # --- Penutup: kompang -> bikers keluar pagar (permintaan ustaz: paling akhir)
 ("IMG_4202.MOV", 2.30, 0.80,  4, "kompang"),
 ("IMG_4207.MOV", 0.20, 0.80,  4, "kompang"),
 ("IMG_4202.MOV",14.20, 0.80,  2, "kompang"),
 ("IMG_4207.MOV", 5.50, 0.80,  2, "kompang"),
 ("IMG_4225.MOV", 7.00, 0.80,  4, "bikers keluar pagar"),
 ("IMG_4225.MOV",24.00, 0.80, 12, "bikers keluar pagar + TERIMA KASIH, fade ke hitam"),
]
beats = 0; shots = []
for i, (clip, tin, rate, nb, role) in enumerate(SHOTS, 1):
    s = round(beats * BEAT * FPS) / FPS; beats += nb; e = round(beats * BEAT * FPS) / FPS
    shots.append({"id": f"s{i:02d}", "clip": clip, "start": s, "end": e, "in": tin, "rate": rate, "role": role})
dur = shots[-1]["end"]
edl = {"_note": "Dijana oleh edl_src.py. start/end = saat video; in = saat dalam klip raw; rate <1 = slow-mo. Cut atas beat lagu.",
       "fps": FPS, "width": 2160, "height": 3840,
       "music": {"src": "assets/music/rahmat-kekasihku.mp3", "title": "Kekasihku", "artist": "Rahmat",
                 "song_in": SONG_IN, "duration": dur, "fade_in": 1.2, "fade_out": 6.0,
                 "note": "Mula sejurus sebelum lirik 'Di sisi terlenalah setia' (vokal 1:12.3), tamat dengan fade selepas '...kekal berpanjangan' (korus kedua)"},
       "titles": [
         {"text": "RMC MONSOON|RIDE 2026", "sub": "bersama anak-anak Permata Camar", "start": shots[0]["start"] + 0.5, "end": shots[0]["end"] - 0.15},
         {"text": "TERIMA KASIH", "sub": "RMC MONSOON RIDE 2026", "start": dur - 7.0, "end": dur - 0.8}],
       "shots": shots}
json.dump(edl, open("edl.json", "w"), indent=1)
print(len(shots), "shots,", f"{dur:.2f}s")
