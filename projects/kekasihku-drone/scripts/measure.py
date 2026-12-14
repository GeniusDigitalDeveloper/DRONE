#!/usr/bin/env python3
"""Ukur exposure/WB setiap shot (3 frame) -> work/stats.json, dan simpan still tengah ke work/stills/."""
import json, subprocess, os, numpy as np
edl = json.load(open("edl.json")); stats = {}; os.makedirs("work/stills", exist_ok=True)
for s in edl["shots"]:
    f = f"work/shots/{s['id']}.mp4"; d = s["end"] - s["start"]; acc = []
    for k in (0.2, 0.5, 0.8):
        p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{d*k:.2f}", "-i", f, "-frames:v", "1", "-vf", "scale=270:480,format=rgb48le", "-f", "rawvideo", "-"], capture_output=True)
        acc.append(np.frombuffer(p.stdout, np.uint16).reshape(480, 270, 3) / 65535)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{d*0.5:.2f}", "-i", f, "-frames:v", "1", "-vf", "scale=540:960", "-pix_fmt", "rgb48be", f"work/stills/{s['id']}.png"])
    a = np.concatenate(acc); L = a @ [0.2126, 0.7152, 0.0722]
    stats[s["id"]] = {"mean": a.reshape(-1, 3).mean(0).round(4).tolist(), "Y": round(float(L.mean()), 3),
                      "p02": round(float(np.percentile(L, 2)), 3), "p98": round(float(np.percentile(L, 98)), 3)}
    print(s["id"], stats[s["id"]])
json.dump(stats, open("work/stats.json", "w"))
