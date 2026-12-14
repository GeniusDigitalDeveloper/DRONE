#!/usr/bin/env python3
"""Langkah 1: potong setiap shot dari raw, putar ikut metadata, ubah kelajuan (slow-mo), 30 fps,
stabilkan klip iPhone (vidstab 2-pass). Hasil: work/shots/<id>.mp4 (resolusi asal, 10-bit, hampir lossless).
Guna: python3 scripts/prep_shots.py footage/raw [--fps 60]   (fps lain dari edl -> work/shots_<fps>fps/)"""
import json, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
raw = sys.argv[1]; edl = json.load(open("edl.json")); fps = edl["fps"]
if "--fps" in sys.argv: fps = int(sys.argv[sys.argv.index("--fps") + 1])
sdir = "work/shots" if fps == edl["fps"] else f"work/shots_{fps}fps"
os.makedirs(sdir, exist_ok=True)
def run(cmd): subprocess.run(cmd, check=True)
def prep(s):
    out = f"{sdir}/{s['id']}.mp4"
    if os.path.exists(out): return out
    n = round(s["end"] * fps) - round(s["start"] * fps)
    media = n / fps * s["rate"] + 0.3
    tmp = f"{sdir}/{s['id']}_a.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['in']:.3f}", "-t", f"{media:.3f}", "-i", f"{raw}/{s['clip']}", "-an",
         "-vf", f"setpts=(PTS-STARTPTS)/{s['rate']},fps={fps},format=yuv420p10le", "-frames:v", str(n),
         "-c:v", "libx264", "-crf", "8", "-preset", "fast", tmp])
    if s["clip"].startswith("IMG_"):   # handheld -> stabilise
        trf = f"{sdir}/{s['id']}.trf"
        run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-vf", f"vidstabdetect=shakiness=6:accuracy=15:result={trf}", "-f", "null", "-"])
        run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-vf", f"vidstabtransform=input={trf}:smoothing={round(25 * fps / 30)}:optzoom=1:interpol=bicubic,format=yuv420p10le",
             "-c:v", "libx264", "-crf", "8", "-preset", "fast", out])
        os.remove(tmp)
    else:
        os.rename(tmp, out)
    return out
with ThreadPoolExecutor(2) as ex:
    for o in ex.map(prep, edl["shots"]): print("ok", o, flush=True)
