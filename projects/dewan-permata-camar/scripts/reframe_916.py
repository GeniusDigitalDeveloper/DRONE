#!/usr/bin/env python3
"""Find the hall (largest red-roof blob) in each shot and compute a 9:16 crop track.
Writes reframe916.json: per shot, crop-center x (in 1920-wide frame) every 0.5 s, plus whether
the hall's bounding box fits inside the 608 px wide (1080*9/16) crop window."""
import json, subprocess, numpy as np
from collections import deque
edl = json.load(open("edl.json")); H = edl["handle"]
W, Hh, S = 1920, 1080, 10           # analyse at 192x108
CW = 1080 * 9 / 16                   # 607.5 px

def frame(path, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1",
        "-vf", f"scale={W//S}:{Hh//S}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(Hh // S, W // S, 3).astype(int)

def hall_box(img):
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    m = (r > 140) & (r - g > 45) & (r - b > 25)
    seen = np.zeros_like(m); best = None
    for y0, x0 in zip(*np.nonzero(m)):
        if seen[y0, x0]: continue
        q = deque([(y0, x0)]); seen[y0, x0] = True; pts = []
        while q:
            y, x = q.popleft(); pts.append((y, x))
            for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                ny, nx = y+dy, x+dx
                if 0 <= ny < m.shape[0] and 0 <= nx < m.shape[1] and m[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True; q.append((ny, nx))
        if best is None or len(pts) > len(best): best = pts
    if not best or len(best) < 20: return None
    ys, xs = zip(*best)
    return (min(xs)*S, max(xs)*S + S, min(ys)*S, max(ys)*S + S, float(np.mean(xs))*S + S/2)

out = {}
FIXED = {"s01": 960}  # sunrise + centred logo
# manual nudges after visual review: s10 close facade -> keep the entrance porch in frame
OFFSET = {"s09": -60, "s10": -380}
for s in edl["shots"]:
    p = f"assets/footage/{s['id']}_{s['clip']}.mp4"
    L = s["end"] - s["start"]; track = []
    for k in range(int(L / 0.5) + 1):
        t = min(k * 0.5, L - 0.05)
        bx = hall_box(frame(p, H + t * s["rate"]))
        if bx is None: track.append({"t": round(t, 2), "x": None, "fits": None}); continue
        x0, x1, _, _, cx = bx
        c = min(max((x0 + x1) / 2, CW / 2), W - CW / 2)
        track.append({"t": round(t, 2), "x": int(round(c)), "hallW": int(x1 - x0), "fits": bool((x1 - x0) <= CW)})
    if s["id"] in FIXED:  # shots whose subject is a centred graphic (logo), not the hall
        track = [{"t": p_["t"], "x": FIXED[s["id"]], "fits": None} for p_ in track]
    xs = [p["x"] for p in track if p["x"] is not None]
    default = round(float(np.median(xs))) if xs else W // 2
    for p_ in track:
        if p_["x"] is None: p_["x"] = default
    # smooth
    arr = np.array([p_["x"] for p_ in track], float)
    if len(arr) > 2: arr = np.convolve(np.pad(arr, 1, mode="edge"), [0.25, 0.5, 0.25], "valid")
    for p_, v in zip(track, arr): p_["x"] = int(round(min(max(v + OFFSET.get(s["id"], 0), CW / 2), W - CW / 2)))
    fits = [p_["fits"] for p_ in track if p_["fits"] is not None]
    out[s["id"]] = {"clip": s["clip"], "start": s["start"], "track": track,
                    "hallFitsAll": all(fits) if fits else None, "hallDetected": len(fits)}
    print(s["id"], s["clip"], "x:", [p_["x"] for p_ in track], "fits:", out[s["id"]]["hallFitsAll"], f"({len(fits)}/{len(track)})")
json.dump(out, open("reframe916.json", "w"), indent=1)
