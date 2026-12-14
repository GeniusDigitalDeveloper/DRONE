#!/usr/bin/env python3
"""Colour grading: pembetulan per-shot (levels, exposure, white balance) + look cinematic,
digabung jadi satu LUT 3D 65^3 bagi setiap shot -> work/lut/<id>.cube
Parameter pembetulan dikira automatik dari work/stats.json; override manual dalam grades.json.
Guna: python3 scripts/grade.py            (semua shot)
      python3 scripts/grade.py --look-only  (assets/lut/cinematic.cube sahaja)"""
import json, os, sys, numpy as np
N = 65
LUMA = np.array([0.2126, 0.7152, 0.0722])

def look(rgb):
    """Look cinematic: kontras filmik, vibrance terkawal, hijau dikalemkan, split-tone halus."""
    def tone(x, p=0.42, k=1.16):
        y = np.where(x < p, p * (np.clip(x, 0, 1) / p) ** k, 1 - (1 - p) * (np.clip(1 - x, 0, 1) / (1 - p)) ** k)
        return 0.018 + y * (0.972 - 0.018)
    L = (rgb @ LUMA)[:, None]; c = rgb - L
    mx = rgb.max(1, keepdims=True); mn = rgb.min(1, keepdims=True); sat = (mx - mn) / (mx + 1e-4)
    c = c * (1.10 - 0.20 * sat)                                   # vibrance, lindung warna tepu (bumbung merah)
    green = np.clip((rgb[:, 1:2] - np.maximum(rgb[:, 0:1], rgb[:, 2:3])) * 3, 0, 1)
    c = c * (1 - 0.12 * green)                                     # hijau neon -> hijau dalam
    Lt = tone(L); out = Lt + c
    out = tone(np.clip(out, 0, 1)) * 0.3 + out * 0.7
    ws = np.clip(1 - Lt / 0.40, 0, 1) ** 1.6; wh = np.clip((Lt - 0.55) / 0.45, 0, 1) ** 1.2
    out = out + ws * np.array([-0.008, 0.002, 0.012]) + wh * np.array([0.016, 0.006, -0.014])
    return np.clip(out, 0, 1)

def correct(rgb, p):
    x = (rgb - p["bp"]) / (p["wp"] - p["bp"])
    x = np.clip(x * np.array(p["gain"]), 0, None)
    x = x / (1 + np.maximum(x - 1, 0) * 0)                           # (tiada soft-clip tambahan)
    x = np.clip(x, 0, 1) ** p["gamma"]
    return x

def auto_params(st, clip):
    drone = not clip.startswith("IMG_")
    m = np.array(st["mean"]); Y = st["Y"]
    bp = max(0.0, st["p02"] - (0.035 if drone else 0.025)) * 0.85
    wp = float(np.clip(st["p98"] + 0.07, 0.93, 1.0))
    s = 0.15 if drone else 0.35                                   # kekuatan gray-world
    gain = np.clip((Y / m) ** s, 0.94, 1.06); gain = gain / (gain @ LUMA)
    Yc = (Y - bp) / (wp - bp)
    target = 0.47 if drone else 0.46
    gamma = float(np.clip(np.log(target) / np.log(max(Yc, 1e-3)), 0.85, 1.18))
    return {"bp": round(bp, 4), "wp": round(wp, 4), "gain": [round(float(g), 4) for g in gain], "gamma": round(gamma, 3)}

def write_cube(path, fn):
    g = np.linspace(0, 1, N); b, gg, r = np.meshgrid(g, g, g, indexing="ij")
    rgb = np.stack([r, gg, b], -1).reshape(-1, 3); out = fn(rgb)
    with open(path, "w") as f:
        f.write(f'LUT_3D_SIZE {N}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n'); np.savetxt(f, out, fmt="%.5f")

if __name__ == "__main__":
    os.makedirs("assets/lut", exist_ok=True); write_cube("assets/lut/cinematic.cube", look)
    if "--look-only" in sys.argv: sys.exit()
    edl = json.load(open("edl.json")); stats = json.load(open("work/stats.json"))
    over = json.load(open("grades.json")) if os.path.exists("grades.json") else {}
    os.makedirs("work/lut", exist_ok=True); allp = {}
    for s in edl["shots"]:
        p = auto_params(stats[s["id"]], s["clip"]); p.update(over.get(s["id"], {})); allp[s["id"]] = p
        write_cube(f"work/lut/{s['id']}.cube", lambda rgb, p=p: look(correct(rgb, p)))
        print(s["id"], p)
    json.dump(allp, open("work/grade_params.json", "w"), indent=1)
