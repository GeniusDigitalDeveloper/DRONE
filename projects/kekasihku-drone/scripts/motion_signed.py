#!/usr/bin/env python3
"""Gerakan kamera bertanda (dx, dy) + perubahan skala (zoom) bagi klip drone, 10 fps.
dy>0 = imej bergerak ke bawah (kamera dongak/naik), dy<0 = kamera tunduk/turun.
Output: work/motion_signed.json {clip: [[t, dx, dy, zoom], ...]}"""
import subprocess, sys, os, json, numpy as np
from concurrent.futures import ThreadPoolExecutor
raw = sys.argv[1]; clips = sys.argv[2:]; W, H, F = 160, 284, 10
def pc(a, b):
    win = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    A = np.fft.fft2((a-a.mean())*win); B = np.fft.fft2((b-b.mean())*win); r = A*np.conj(B); r /= np.abs(r)+1e-6
    c = np.abs(np.fft.ifft2(r)); y, x = np.unravel_index(np.argmax(c), c.shape)
    return (x - a.shape[1] if x > a.shape[1]//2 else x), (y - a.shape[0] if y > a.shape[0]//2 else y)
def scan(f):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{raw}/{f}", "-vf", f"fps={F},scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True)
    fr = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W).astype(np.float32); out = []
    for i in range(1, len(fr)):
        dx, dy = pc(fr[i-1], fr[i])
        # zoom: beza gerakan menegak separuh atas vs separuh bawah (push-in -> atas naik, bawah turun)
        _, dyt = pc(fr[i-1][:H//2], fr[i][:H//2]); _, dyb = pc(fr[i-1][H//2:], fr[i][H//2:])
        out.append([round(i/F, 1), int(-dx*F), int(-dy*F), int((dyb-dyt)*F)])
    return f, out
res = {}
with ThreadPoolExecutor(4) as ex:
    for f, o in ex.map(scan, clips): res[f] = o
json.dump(res, open("work/motion_signed.json", "w"))
