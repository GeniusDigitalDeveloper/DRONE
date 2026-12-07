#!/usr/bin/env python3
"""Bina video drone 9:16 (1080x1920, 50 fps) dari footage/raw dengan ffmpeg.

  python3 scripts/build.py preview   # 540x960, watermark PREVIEW, pantas
  python3 scripts/build.py final     # 1080x1920 H.264, tanpa teks

Semua shot, masa (ikut beat 110 BPM) dan kelajuan ada dalam edl.json.
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "footage", "raw")
MODE = sys.argv[1] if len(sys.argv) > 1 else "preview"
W, H = (540, 960) if MODE == "preview" else (1080, 1920)
FPS = 50
OUT = os.path.join(ROOT, "renders", MODE)
os.makedirs(OUT, exist_ok=True)
EDL = json.load(open(os.path.join(ROOT, "edl.json")))
WHIP = 0.2          # tempoh separuh whip (s)
ZOOM = 1.15         # ruang untuk geseran whip


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-3000:])
    return r


def measure(src, t):
    """YLOW/YHIGH (persentil 10/90) pada satu frame -> parameter eq."""
    r = run(["ffmpeg", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf",
             "scale=640:-2,format=yuv420p,signalstats,metadata=print:file=-",
             "-f", "null", "-"])
    v = {}
    for line in r.stdout.splitlines():
        for k in ("YLOW", "YHIGH", "YAVG"):
            if f"signalstats.{k}=" in line:
                v[k] = float(line.split("=")[1])
    return v


def grade(v):
    # regang kontras: persentil 10 -> 32, persentil 90 -> 202 (had 1.25x)
    c = min(1.25, (202 - 32) / max(1, v["YHIGH"] - v["YLOW"]))
    mid_in = (v["YHIGH"] + v["YLOW"]) / 2
    b = (117 - 128 - (mid_in - 128) * c) / 255
    return f"eq=contrast={c:.3f}:brightness={b:.3f}:saturation=1.12,vibrance=0.15"


def timemap(s1, s2, D):
    """setpts: masa sumber T -> masa output, kelajuan linear s1->s2."""
    if abs(s2 - s1) < 1e-6:
        return f"T/{s1}"
    a = (s2 - s1) / D
    return f"(-{s1}+sqrt({s1*s1}+2*({a})*T))/({a})"


def shot(i, s):
    src = os.path.join(RAW, s["clip"])
    D = round(s["end"] - s["start"], 3)
    s1, s2 = s["speed"] if isinstance(s["speed"], list) else (s["speed"], s["speed"])
    S = D * (s1 + s2) / 2
    v = measure(src, s["in"] + S / 2)
    whip_in, whip_out = s.get("whip_in", False), s.get("whip_out", False)
    z = ZOOM if (whip_in or whip_out) else 1.0
    zw, zh = int(W * z) // 2 * 2, int(H * z) // 2 * 2
    f = [f"trim=duration={S + 0.1:.3f}", "setpts=PTS-STARTPTS",
         f"setpts=({timemap(s1, s2, D)})/TB", f"fps={FPS}",
         f"trim=duration={D}", "setpts=PTS-STARTPTS"]
    if s.get("interp"):   # slow-mo < 0.83x: jana frame tengah (optical flow) dahulu
        f = [f"scale={zw}:{zh}:flags=lanczos",
             "minterpolate=fps=120:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"] + f
    if s.get("cx") is not None:   # klip landskap 16:9 -> crop 9:16
        cx = s["cx"]
        xexpr = f"(iw*({cx[0]}+({cx[1]}-{cx[0]})*t/{D})-ih*9/32)" if isinstance(cx, list) \
            else f"(iw*{cx}-ih*9/32)"
        f.append(f"crop=ih*9/16:ih:'max(0,min(iw-ih*9/16,{xexpr}))':0")
    if s.get("rotate"):
        f.append(f"rotate={s['rotate']}*PI/180:c=none,scale=iw*1.05:-2,crop=iw/1.05:ih/1.05")
    f.append(f"scale={zw}:{zh}:flags=lanczos")
    f.append(grade(v))
    if z > 1:
        mx = zw - W
        cxm = mx // 2
        e_in = f"if(lt(t,{WHIP}),{cxm}*(1-pow(1-t/{WHIP},3))+0,{cxm})" if whip_in else f"{cxm}"
        if whip_out:
            e = f"if(gt(t,{D - WHIP}),{cxm}+{cxm}*pow((t-{D - WHIP})/{WHIP},3),{e_in})"
        else:
            e = e_in
        f.append(f"crop={W}:{H}:'{e}':{(zh - H) // 2}")
        r = int(W * 0.06)
        en = []
        if whip_in:
            en.append(f"lt(t,{WHIP * 0.8})")
        if whip_out:
            en.append(f"gt(t,{D - WHIP * 0.8})")
        f.append(f"dblur=angle=0:radius={r}:enable='{'+'.join(en)}'")
    f.append("format=yuv420p")
    out = os.path.join(OUT, f"s{i:02d}.mp4")
    run(["ffmpeg", "-y", "-ss", str(s["in"]), "-t", f"{S + 0.6:.3f}", "-i", src, "-an", "-vf", ",".join(f),
         "-c:v", "libx264", "-preset", "veryfast" if MODE == "preview" else "slow",
         "-crf", "23" if MODE == "preview" else "14", "-r", str(FPS), out])
    return out


def main():
    segs = []
    for i, s in enumerate(EDL["shots"]):
        print(f"shot {i+1:2d}/{len(EDL['shots'])}  {s['clip']}  {s['start']:.2f}-{s['end']:.2f}", flush=True)
        segs.append(shot(i, s))
    lst = os.path.join(OUT, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    video = os.path.join(OUT, "video.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video])

    total = EDL["duration"]
    m = EDL["music"]
    wh = os.path.join(ROOT, EDL["sfx"]["whoosh"])
    whips = [s["start"] for s in EDL["shots"] if s.get("whip_in")]
    inputs = ["-i", video, "-ss", str(m["in"]), "-t", str(total), "-i", os.path.join(ROOT, m["file"])]
    for _ in whips:
        inputs += ["-i", wh]
    af = [f"[1:a]afade=t=in:d=0.05,afade=t=out:st={total - m['fade_out']}:d={m['fade_out']}[mus]"]
    mix = ["[mus]"]
    for k, t in enumerate(whips):
        d = int(max(0, t - 0.3) * 1000)
        af.append(f"[{k + 2}:a]volume={EDL['sfx']['whoosh_gain']}dB,adelay={d}|{d}[w{k}]")
        mix.append(f"[w{k}]")
    af.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.85:level=false[a]")
    vf = f"[0:v]fade=t=out:st={total - 1.5}:d=1.5"
    if MODE == "preview":
        font = os.path.join(ROOT, "assets", "fonts", "Poppins-Bold.ttf")
        vf += (f",drawtext=fontfile={font}:text='PREVIEW':fontcolor=0x4FC3F7@0.55:"
               f"fontsize={int(H * 0.028)}:x=w-tw-{int(W * 0.04)}:y={int(H * 0.03)}")
    vf += "[v]"
    final = os.path.join(ROOT, "renders",
                         "drone-reels_preview_540x960.mp4" if MODE == "preview"
                         else "drone-reels_reels_1080x1920_v1.mp4")
    run(["ffmpeg", "-y", *inputs, "-filter_complex", vf + ";" + ";".join(af),
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
         "-preset", "veryfast" if MODE == "preview" else "slow",
         "-crf", "24" if MODE == "preview" else "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-r", str(FPS), "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
         "-t", str(total), "-movflags", "+faststart", final])
    print("SIAP:", final)


if __name__ == "__main__":
    main()
