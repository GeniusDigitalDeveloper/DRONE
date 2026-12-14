#!/usr/bin/env python3
"""Ukur gerakan kamera global (phase correlation) setiap klip pada 10 fps.
Output: work/motion.json {clip: [[t, px_per_s], ...]} - px pada lebar 160. Nilai tinggi = pan/pusing laju."""
import subprocess, sys, os, json, numpy as np
from concurrent.futures import ThreadPoolExecutor
raw = sys.argv[1]; W, H, F = 160, 284, 10
def scan(f):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{raw}/{f}", "-vf", f"fps={F},scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True)
    fr = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W).astype(np.float32)
    win = np.outer(np.hanning(H), np.hanning(W)); out = []
    for i in range(1, len(fr)):
        a = np.fft.fft2((fr[i-1]-fr[i-1].mean())*win); b = np.fft.fft2((fr[i]-fr[i].mean())*win)
        r = a*np.conj(b); r /= np.abs(r)+1e-6; c = np.abs(np.fft.ifft2(r))
        y, x = np.unravel_index(np.argmax(c), c.shape); y = y-H if y > H//2 else y; x = x-W if x > W//2 else x
        out.append([round(i/F, 2), round(float(np.hypot(x, y))*F, 1)])
    return f, out
fs = sorted(os.listdir(raw)); res = {}
with ThreadPoolExecutor(4) as ex:
    for f, o in ex.map(scan, fs): res[f] = o
os.makedirs("work", exist_ok=True); json.dump(res, open("work/motion.json", "w"))
for f, o in res.items():
    v = np.array([m for _, m in o]); 
    bad = [t for t, m in o if m > 60]
    print(f"{f:14s} med {np.median(v):5.1f} p90 {np.percentile(v,90):6.1f}  fast@ {bad[:1]}..{bad[-1:]} n={len(bad)}")
