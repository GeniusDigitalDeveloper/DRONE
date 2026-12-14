#!/usr/bin/env python3
"""Render video akhir.
  python3 scripts/render.py --preview   -> renders/preview_1080x1920.mp4 (watermark PREVIEW)
  python3 scripts/render.py --final     -> renders/kekasihku_4K_2160x3840.mp4
  python3 scripts/render.py --final --size 1080x1920 --fps 60 -> renders/kekasihku_1080x1920_60fps.mp4
  (--fps selain edl perlu: python3 scripts/prep_shots.py footage/raw --fps 60)
Langkah: setiap shot di-scale (lanczos) -> RGB 16-bit -> LUT grade per-shot (work/lut) -> 10-bit;
kemudian himpun (cut atas beat), vignette, grain filem, tajuk Poppins Bold biru air, fade, lagu."""
import json, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
final = "--final" in sys.argv
edl = json.load(open("edl.json")); fps = edl["fps"]
def opt(k): return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
if opt("--fps"): fps = int(opt("--fps"))
W, H = (edl["width"], edl["height"]) if final else (1080, 1920)
if opt("--size"): W, H = map(int, opt("--size").split("x"))
sdir = "work/shots" if fps == edl["fps"] else f"work/shots_{fps}fps"
tag = f"{W}x{H}" + ("" if fps == edl["fps"] else f"_{fps}fps"); gdir = f"work/graded_{tag}"; os.makedirs(gdir, exist_ok=True); os.makedirs("renders", exist_ok=True)
FONT = "assets/fonts/Poppins-Bold.ttf"; AQUA = "0x4FC3F7"
def run(cmd): subprocess.run(cmd, check=True)

def grade(s):
    out = f"{gdir}/{s['id']}.mp4"
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(f"work/lut/{s['id']}.cube"): return out
    vf = (f"scale={W}:{H}:flags=lanczos+accurate_rnd+full_chroma_int:in_color_matrix=bt709:in_range=tv,format=gbrp16le,"
          f"lut3d=work/lut/{s['id']}.cube:interp=tetrahedral,"
          + ("cas=strength=0.35," if final else "") +
          "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p10le")
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{sdir}/{s['id']}.mp4", "-vf", vf, "-an",
         "-c:v", "libx264", "-preset", "veryfast" if final else "ultrafast", "-crf", "8" if final else "14",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out])
    return out

with ThreadPoolExecutor(2 if final else 4) as ex:
    for o in ex.map(grade, edl["shots"]): print("graded", o, flush=True)

with open(f"{gdir}/list.txt", "w") as f:
    for s in edl["shots"]: f.write(f"file '{s['id']}.mp4'\n")

dur = edl["shots"][-1]["end"]; mu = edl["music"]
# Tajuk gaya bikers (permintaan ustaz: tak formal, warna gempak): Anton tebal (jelas dibaca) + gradien api, outline hitam.
sys.path.insert(0, "scripts"); from title_png import render as title_img
from PIL import Image
TFONT, SFONT = "assets/fonts/Anton-Regular.ttf", "assets/fonts/BebasNeue-Regular.ttf"
tin = []
for k, ti in enumerate(edl["titles"]):
    lines = [title_img(TFONT, ln, 220, stroke=14) for ln in ti["text"].split("|")]
    main = Image.new("RGBA", (max(l.width for l in lines), sum(l.height for l in lines) - 40 * (len(lines) - 1)), (0, 0, 0, 0)); y = 0
    for l in lines: main.alpha_composite(l, ((main.width - l.width) // 2, y)); y += l.height - 40
    if ti["sub"]:
        sub = title_img(SFONT, ti["sub"].upper(), 120, grad=((255, 255, 255), (255, 238, 210), (255, 196, 110)))
        Wd = max(main.width, sub.width); c = Image.new("RGBA", (Wd, main.height + sub.height - 30), (0, 0, 0, 0))
        c.alpha_composite(main, ((Wd - main.width) // 2, 0)); c.alpha_composite(sub, ((Wd - sub.width) // 2, main.height - 30)); main = c
    tw = round(W * 0.88); th = round(main.height * tw / main.width)
    if th > H * 0.24: th = round(H * 0.24); tw = round(main.width * th / main.height)
    main.resize((tw, th), Image.LANCZOS).save(f"work/title{k}_{tag}.png"); tin.append((f"work/title{k}_{tag}.png", ti))
vf = [f"format=yuv420p", "vignette=angle=PI/5.5", f"noise=c0s={5 if final else 4}:c0f=t"]
if not final:
    vf.append(f"drawtext=fontfile={FONT}:text='PREVIEW':fontsize={round(H*0.022)}:fontcolor=white@0.5:x=w-text_w-{round(W*0.05)}:y={round(H*0.04)}")
vf.append(f"fade=t=in:st=0:d=0.8,fade=t=out:st={dur-1.6:.2f}:d=1.6")
af = (f"atrim=start={mu['song_in']}:duration={dur},asetpts=PTS-STARTPTS,"
      f"afade=t=in:st=0:d={mu['fade_in']}:curve=qsin,afade=t=out:st={dur-mu['fade_out']:.2f}:d={mu['fade_out']}:curve=qsin")
# loudness: ukur dulu, kemudian loudnorm linear ke -14 LUFS / -1.5 dBTP
meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", mu["src"], "-af", af + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                      capture_output=True, text=True).stderr
j = json.loads(meas[meas.rfind("{"):meas.rfind("}") + 1])
af += (f",loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
       f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
out = (f"renders/kekasihku_4K_{tag}.mp4" if W >= 2160 else f"renders/kekasihku_{tag}.mp4") if final else f"renders/preview_{tag}.mp4"
venc = (["-c:v", "libx264", "-preset", "slow", "-crf", "16" if W >= 2160 else "17", "-profile:v", "high", "-level:v", "5.2" if W >= 2160 else "4.2",
         "-maxrate", "100M" if W >= 2160 else "32M", "-bufsize", "200M" if W >= 2160 else "64M", "-x264-params", "aq-mode=3"]
        if final else ["-c:v", "libx264", "-preset", "veryfast", "-crf", "22"])
fc = f"[0:v]{','.join(vf)}[v0];[1:a]{af}[a]"; ins = []
for k, (png, ti) in enumerate(tin):
    a0, b0 = ti["start"], ti["end"]; ins += ["-loop", "1", "-framerate", str(fps), "-t", f"{dur:.3f}", "-i", png]
    fc += (f";[{k+2}:v]format=rgba,scale=w='iw*(1+0.35*pow(clip(1-(t-{a0})/0.4,0,1),2))':h=-1:eval=frame,"
           f"fade=t=in:st={a0}:d=0.3:alpha=1,fade=t=out:st={b0-0.5:.2f}:d=0.5:alpha=1[t{k}];"
           f"[v{k}][t{k}]overlay=x=(W-w)/2:y=H*0.27-h/2:eval=frame:enable='between(t,{a0},{b0})'[v{k+1}]")
fc += f";[v{len(tin)}]null[v]"
run(["ffmpeg", "-v", "error", "-stats", "-y", "-f", "concat", "-safe", "0", "-i", f"{gdir}/list.txt", "-i", mu["src"], *ins,
     "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
     *venc, "-pix_fmt", "yuv420p", "-r", str(fps), "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
     "-c:a", "aac", "-b:a", "320k", "-t", f"{dur:.3f}", "-movflags", "+faststart", out])
print("OK", out)
