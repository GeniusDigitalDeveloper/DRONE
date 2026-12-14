#!/usr/bin/env python3
"""Sumber EDL: setiap shot = (klip, in, rate, beats, peranan). Cut atas beat lagu (73.9 BPM).
Jana edl.json:  python3 edl_src.py"""
import json
BEAT = 0.8115; SONG_IN = 71.04; FPS = 30
SHOTS = [
 # Disusun ikut masa rakaman sebenar (permintaan ustaz): tiba -> ucapan -> bergambar -> kompang -> balik -> keluar pagar.
 # Drone pan ke tepi/senget & drone kawasan dewan dibuang; drone hanya pembuka + drone statik atas biker.
 # --- Pembuka + bikers tiba (09:04-09:51)
 ("M0123.MP4",    3.00, 0.60,  6, "pembuka: approach dewan + TAJUK"),
 ("IMG_4158.MOV", 0.30, 0.80,  4, "bikers tiba di depan dewan"),
 ("D0114.mp4",  124.30, 0.60,  2, "drone statik: biker melintas parkir"),
 ("D0114.mp4",  108.20, 0.60,  2, "drone statik: bikers dekat dewan"),
 ("D0114.mp4",  100.00, 0.60,  2, "drone statik: rider di padang"),
 # --- Ucapan (10:26)
 ("IMG_4178.MOV", 0.20, 1.00,  4, "hadirin mendengar"),
 ("IMG_4180.MOV", 0.50, 1.00,  8, "ucapan"),
 ("IMG_4181.MOV", 0.20, 1.00,  4, "hadirin"),
 ("IMG_4180.MOV", 9.00, 1.00,  6, "ucapan"),
 ("IMG_4179.MOV", 0.20, 0.80,  4, "anak-anak"),
 ("IMG_4180.MOV",15.00, 1.00,  6, "ucapan"),
 ("IMG_4181.MOV", 6.90, 1.00,  4, "hadirin"),
 # --- Bergambar (10:29)
 ("IMG_4186.MOV", 0.30, 0.80,  4, "pan hadirin + banner"),
 ("IMG_4189.MOV", 0.30, 1.00,  4, "semua hadirin"),
 ("IMG_4187.MOV", 3.40, 0.75,  2, "bergambar beramai-ramai"),
 ("IMG_4188.MOV", 0.30, 0.80,  4, "bergambar"),
 # --- Kompang (10:33-10:35)
 ("IMG_4202.MOV", 2.30, 0.80,  6, "kompang"),
 ("IMG_4207.MOV", 0.20, 0.80,  6, "kompang"),
 ("IMG_4202.MOV",14.20, 0.80,  4, "kompang"),
 ("IMG_4207.MOV", 5.50, 0.80,  4, "kompang"),
 # --- Bikers bersiap balik (10:40-10:44)
 ("IMG_4210.MOV", 0.20, 0.80,  4, "bikers bersama anak-anak"),
 ("IMG_4214.MOV", 0.20, 0.75,  2, "barisan motosikal"),
 ("IMG_4217.MOV", 3.60, 0.75,  2, "Harley"),
 ("IMG_4220.MOV", 0.10, 0.75,  2, "motosikal (sebelum kamera berpusing)"),
 ("IMG_4220.MOV", 5.40, 0.75,  2, "motosikal merah-putih (selepas pusing)"),
 ("IMG_4222.MOV", 0.30, 0.75,  6, "motosikal bergerak"),
 ("IMG_4223.MOV", 3.00, 0.75,  2, "kenderaan sokongan"),
 ("IMG_4224.MOV", 1.00, 0.75,  4, "kenderaan sokongan rasmi lalu"),
 # --- Keluar pagar (10:47) - paling akhir
 ("IMG_4225.MOV", 7.00, 0.80,  8, "bikers keluar pagar"),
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
