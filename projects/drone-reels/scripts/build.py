#!/usr/bin/env python3
"""Bina video drone 9:16 dengan ffmpeg dari edl.json.

  python3 scripts/build.py preview   # 540x960, watermark PREVIEW
  python3 scripts/build.py final     # 1080x1920 (TikTok), tanpa teks
  python3 scripts/build.py final4k   # 2160x3840, tanpa teks

Setiap klip dipakai sekali. Transition (zoom / spin / whip) dibuat dengan transform
per-frame pada 200 fps + tmix (motion blur sebenar), cut tepat atas beat.
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "footage", "raw")
MODE = sys.argv[1] if len(sys.argv) > 1 else "preview"
W, H = {"preview": (540, 960), "final": (1080, 1920), "final4k": (2160, 3840)}[MODE]
FPS = 50
OUT = os.path.join(ROOT, "renders", MODE)
os.makedirs(OUT, exist_ok=True)
EDL = json.load(open(os.path.join(ROOT, "edl.json")))
TH = EDL["transition_half"]      # separuh tempoh transition (s)
FAST = MODE == "preview"


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(" ".join(cmd)[:2000] + "\n" + r.stderr[-3000:])
    return r


def measure(src, t):
    r = run(["ffmpeg", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf",
             "scale=640:-2,format=yuv420p,signalstats,metadata=print:file=-", "-f", "null", "-"])
    v = {}
    for line in r.stdout.splitlines():
        for k in ("YLOW", "YHIGH"):
            if f"signalstats.{k}=" in line:
                v[k] = float(line.split("=")[1])
    return v


def grade(v):
    c = min(1.25, (202 - 32) / max(1, v["YHIGH"] - v["YLOW"]))
    b = (117 - 128 - ((v["YHIGH"] + v["YLOW"]) / 2 - 128) * c) / 255
    return f"eq=contrast={c:.3f}:brightness={b:.3f}:saturation=1.12,vibrance=0.15"


def timemap(keys):
    """keys: [(t_out, speed), ...] linear antara titik. Pulang ungkapan masa-output(T sumber)."""
    S = [0.0]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        S.append(S[-1] + (v0 + v1) / 2 * (t1 - t0))
    expr = None
    for k in range(len(keys) - 2, -1, -1):
        (t0, v0), (t1, v1) = keys[k], keys[k + 1]
        a = (v1 - v0) / (t1 - t0)
        dT = f"(T-{S[k]:.6f})"
        seg = (f"({t0:.6f}+{dT}/{v0:.6f})" if abs(a) < 1e-9 else
               f"({t0:.6f}+(-{v0:.6f}+sqrt(max(0,{v0 * v0:.6f}+2*({a:.6f})*{dT})))/({a:.6f}))")
        expr = seg if expr is None else f"if(lt(T,{S[k + 1]:.6f}),{seg},{expr})"
    return expr, S[-1]


def transform(kind, side):
    """Penapis transform untuk tetingkap kepala/ekor (sudah 200 fps). e=0 normal, e=1 pada cut."""
    p = f"(1-t/{TH})" if side == "in" else f"(t/{TH})"
    e = f"pow(min(1,max(0,{p})),3)"
    sgn = 1 if side == "out" else -1
    if kind == "zoom":            # zoom menembusi: keluar zoom in, masuk dari zoom besar
        z = f"(1+1.3*{e})"
        return [f"scale=w='2*trunc({W}*{z}/2)':h='2*trunc({H}*{z}/2)':eval=frame:flags=bicubic",
                f"crop={W}:{H}:(iw-{W})/2:(ih-{H})/2"]
    if kind in ("spin", "spinl"):  # pusing + zoom cukup untuk tutup bucu
        d = 1 if kind == "spin" else -1
        th = f"({sgn * d}*0.75*{e})"   # radian (~43 darjah)
        z = f"(cos(abs({th}))+{H / W:.4f}*sin(abs({th}))+0.12*{e})"
        return [f"scale=w='2*trunc({W}*{z}/2)':h='2*trunc({H}*{z}/2)':eval=frame:flags=bicubic",
                f"rotate=a='{th}':ow={W}:oh={H}:c=black"]
    if kind in ("whip", "whipl"):  # whip pan mendatar atas kanvas cermin
        d = 1 if kind == "whip" else -1
        sh = f"({sgn * d}*0.9*{W}*{e})"
        return [f"pad={3 * W}:{H}:{W}:0", f"fillborders=left={W}:right={W}:mode=mirror",
                f"crop={W}:{H}:'{W}+{sh}':0"]
    raise ValueError(kind)


def shot(i, s):
    src = os.path.join(RAW, s["clip"])
    D = s["end"] - s["start"]
    expr, S = timemap(s["speed_keys"])
    v = measure(src, s["in"] + S / 2)
    tin, tout = s.get("trans_in"), s.get("trans_out")
    base = [f"trim=duration={S + 0.1:.3f}", "setpts=PTS-STARTPTS", f"setpts='({expr})/TB'",
            f"fps={FPS}", f"trim=duration={D:.4f}", "setpts=PTS-STARTPTS",
            f"scale={W}:{H}:flags=lanczos+accurate_rnd+full_chroma_int"]
    if not FAST:   # final: buang noise ringan, kemudian tajamkan (tanpa halo)
        base.append("hqdn3d=1.2:1.2:2.5:2.5")
    base.append(grade(v))
    if not FAST:
        base.append("cas=strength=0.6")
    base.append("format=yuv420p")
    g = [f"[0:v]{','.join(base)}[b]"]
    hi = "fps=200"
    blur = "tmix=frames=8"
    parts = (["h"] if tin else []) + ["m"] + (["t"] if tout else [])
    if len(parts) == 1:
        g.append("[b]null[v]")
    else:
        g.append(f"[b]split={len(parts)}" + "".join(f"[{p}0]" for p in parts))
        lab = []
        if tin:
            g.append(f"[h0]trim=0:{TH},setpts=PTS-STARTPTS,{hi},"
                     f"{','.join(transform(tin, 'in'))},{blur},fps={FPS},format=yuv420p[h1]")
            lab.append("[h1]")
        m0, m1 = (TH if tin else 0), (D - TH if tout else D)
        g.append(f"[m0]trim={m0:.4f}:{m1:.4f},setpts=PTS-STARTPTS[m1]")
        lab.append("[m1]")
        if tout:
            g.append(f"[t0]trim={D - TH:.4f}:{D:.4f},setpts=PTS-STARTPTS,{hi},"
                     f"{','.join(transform(tout, 'out'))},{blur},fps={FPS},format=yuv420p[t1]")
            lab.append("[t1]")
        g.append(f"{''.join(lab)}concat=n={len(lab)}:v=1:a=0[v]")
    out = os.path.join(OUT, f"s{i:02d}.mp4")
    run(["ffmpeg", "-y", "-ss", str(s["in"]), "-t", f"{S + 0.6:.3f}", "-i", src, "-an",
         "-filter_complex", ";".join(g), "-map", "[v]", "-frames:v", str(round(D * FPS)),
         "-c:v", "libx264", "-preset", "veryfast" if FAST else "slow",
         "-crf", "22" if FAST else "8", "-r", str(FPS), out])
    return out


def main():
    segs = []
    for i, s in enumerate(EDL["shots"]):
        print(f"shot {i + 1}/{len(EDL['shots'])}  {s['clip']}  {s['start']:.2f}-{s['end']:.2f}", flush=True)
        segs.append(shot(i, s))
    lst = os.path.join(OUT, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    video = os.path.join(OUT, "video.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video])

    total = EDL["duration"]
    m = EDL["music"]
    wh = os.path.join(ROOT, EDL["sfx"]["whoosh"])
    cuts = [s["start"] for s in EDL["shots"] if s.get("trans_in")]
    # 1) campur muzik + whoosh (tanpa normalisasi dinamik supaya build-up lagu kekal)
    ain = ["-ss", str(m["in"]), "-t", str(total), "-i", os.path.join(ROOT, m["file"])]
    for _ in cuts:
        ain += ["-i", wh]
    af = [f"[0:a]afade=t=in:d={m['fade_in']},afade=t=out:st={total - m['fade_out']}:d={m['fade_out']}[mus]"]
    mix = ["[mus]"]
    for k, t in enumerate(cuts):
        d = int(max(0, t - 0.3) * 1000)
        af.append(f"[{k + 1}:a]volume={EDL['sfx']['whoosh_gain']}dB,adelay={d}|{d}[w{k}]")
        mix.append(f"[w{k}]")
    af.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0,aresample=48000[a]")
    mixwav = os.path.join(OUT, "mix.wav")
    run(["ffmpeg", "-y", *ain, "-filter_complex", ";".join(af), "-map", "[a]", "-t", str(total), mixwav])
    # 2) ukur loudness, 3) satu gain tetap ke -14 LUFS + limiter puncak -1.5 dBTP
    r = run(["ffmpeg", "-i", mixwav, "-af", "ebur128=peak=true", "-f", "null", "-"])
    I = float([l for l in r.stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])
    gain = -14.0 - I
    print(f"loudness campuran {I:.1f} LUFS -> gain {gain:+.1f} dB", flush=True)
    inputs = ["-i", video, "-i", mixwav]
    af = [f"[1:a]volume={gain:.2f}dB,alimiter=limit=0.84:attack=2:release=60:level=false[a]"]
    vf = f"[0:v]fade=t=out:st={total - 2.5}:d=2.5"
    if MODE == "preview":
        font = os.path.join(ROOT, "assets", "fonts", "Poppins-Bold.ttf")
        vf += (f",drawtext=fontfile={font}:text='PREVIEW':fontcolor=0x4FC3F7@0.55:"
               f"fontsize={int(H * 0.028)}:x=w-tw-{int(W * 0.04)}:y={int(H * 0.03)}")
    vf += "[v]"
    name = {"preview": "drone-reels_preview_540x960.mp4",
            "final": "drone-reels_tiktok_1080x1920_v2.mp4",
            "final4k": "drone-reels_tiktok_2160x3840_v2.mp4"}[MODE]
    final = os.path.join(ROOT, "renders", name)
    run(["ffmpeg", "-y", *inputs, "-filter_complex", vf + ";" + ";".join(af),
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast" if FAST else "slow",
         "-crf", "23" if FAST else "17", "-profile:v", "high", "-pix_fmt", "yuv420p",
         *([] if FAST else ["-tune", "film", "-x264-params", "aq-mode=3:aq-strength=0.9",
                            "-maxrate", "24M" if MODE == "final" else "60M",
                            "-bufsize", "48M" if MODE == "final" else "120M"]),
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-r", str(FPS), "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
         "-t", str(total), "-movflags", "+faststart", final])
    print("SIAP:", final)


if __name__ == "__main__":
    main()
