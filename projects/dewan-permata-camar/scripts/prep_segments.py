#!/usr/bin/env python3
"""Cut each EDL shot from the 4K raw clip into a 1080p H.264 segment with handles.
Usage: python3 scripts/prep_segments.py <raw_dir>   (run from project dir)
Raw clips: Google Drive folder 1JOJ_S3azfGxumgK-mMAwlTMddd_oyOIS, named by their 4-digit DJI index (e.g. 0038.MP4)."""
import json, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
raw = sys.argv[1]
edl = json.load(open("edl.json"))
h = edl["handle"]; os.makedirs("assets/footage", exist_ok=True)
def cut(s):
    media_len = (s["end"] - s["start"]) * s["rate"]
    ss = max(0.0, s["in"] - h); dur = media_len + (s["in"] - ss) + h
    out = f"assets/footage/{s['id']}_{s['clip']}.mp4"
    if os.path.exists(out): return out
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", f"{raw}/{s['clip']}.MP4", "-t", f"{dur:.3f}",
        "-map", "0:v:0", "-an", "-vf", "scale=1920:1080:flags=lanczos,fps=30,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", "15", "-movflags", "+faststart",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
    return out
with ThreadPoolExecutor(3) as ex:
    for o in ex.map(cut, edl["shots"]): print("ok", o)
