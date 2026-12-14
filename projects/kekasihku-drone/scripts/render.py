#!/usr/bin/env python3
"""Render video akhir.
  python3 scripts/render.py --preview   -> renders/preview_1080x1920.mp4 (watermark PREVIEW)
  python3 scripts/render.py --final     -> renders/kekasihku_4K_2160x3840.mp4
Langkah: setiap shot di-scale (lanczos) -> RGB 16-bit -> LUT grade per-shot (work/lut) -> 10-bit;
kemudian himpun (cut atas beat), vignette, grain filem, tajuk Poppins Bold biru air, fade, lagu."""
import json, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
final = "--final" in sys.argv
edl = json.load(open("edl.json")); fps = edl["fps"]
W, H = (edl["width"], edl["height"]) if final else (1080, 1920)
tag = f"{W}x{H}"; gdir = f"work/graded_{tag}"; os.makedirs(gdir, exist_ok=True); os.makedirs("renders", exist_ok=True)
FONT = "assets/fonts/Poppins-Bold.ttf"; AQUA = "0x4FC3F7"
def run(cmd): subprocess.run(cmd, check=True)

def grade(s):
    out = f"{gdir}/{s['id']}.mp4"
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(f"work/lut/{s['id']}.cube"): return out
    vf = (f"scale={W}:{H}:flags=lanczos+accurate_rnd+full_chroma_int:in_color_matrix=bt709:in_range=tv,format=gbrp16le,"
          f"lut3d=work/lut/{s['id']}.cube:interp=tetrahedral,"
          + ("cas=strength=0.35," if final else "") +
          "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p10le")
    run(["ffmpeg", "-v", "error", "-y", "-i", f"work/shots/{s['id']}.mp4", "-vf", vf, "-an",
         "-c:v", "libx264", "-preset", "veryfast" if final else "ultrafast", "-crf", "8" if final else "14",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out])
    return out

with ThreadPoolExecutor(2 if final else 4) as ex:
    for o in ex.map(grade, edl["shots"]): print("graded", o, flush=True)

with open(f"{gdir}/list.txt", "w") as f:
    for s in edl["shots"]: f.write(f"file '{s['id']}.mp4'\n")

dur = edl["shots"][-1]["end"]; mu = edl["music"]
def esc(t): return t.replace(":", r"\:").replace("'", r"\'")
def text(t, size, y, a, b, fade=0.7):
    al = f"if(lt(t,{a}),0,if(lt(t,{a+fade}),(t-{a})/{fade},if(lt(t,{b-fade}),1,if(lt(t,{b}),({b}-t)/{fade},0))))"
    sh = max(2, round(H * 0.0012))
    return (f"drawtext=fontfile={FONT}:text='{esc(t)}':fontsize={round(H*size)}:fontcolor={AQUA}:"
            f"x=(w-text_w)/2:y={y}:alpha='{al}':shadowcolor=black@0.55:shadowx={sh}:shadowy={sh}:borderw={sh}:bordercolor=black@0.35")
vf = [f"format=yuv420p", "vignette=angle=PI/5.5", f"noise=c0s={5 if final else 4}:c0f=t"]
for ti in edl["titles"]:
    vf.append(text(ti["text"], 0.030, f"h*0.30", ti["start"], ti["end"]))
    if ti["sub"]: vf.append(text(ti["sub"], 0.0195, f"h*0.30+{round(H*0.046)}", ti["start"] + 0.25, ti["end"]))
if not final:
    vf.append(f"drawtext=fontfile={FONT}:text='PREVIEW':fontsize={round(H*0.022)}:fontcolor={AQUA}@0.55:x=w-text_w-{round(W*0.05)}:y={round(H*0.04)}")
vf.append(f"fade=t=in:st=0:d=0.8,fade=t=out:st={dur-1.6:.2f}:d=1.6")
af = (f"atrim=start={mu['song_in']}:duration={dur},asetpts=PTS-STARTPTS,"
      f"afade=t=in:st=0:d={mu['fade_in']}:curve=qsin,afade=t=out:st={dur-mu['fade_out']:.2f}:d={mu['fade_out']}:curve=qsin")
# loudness: ukur dulu, kemudian loudnorm linear ke -14 LUFS / -1.5 dBTP
meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", mu["src"], "-af", af + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                      capture_output=True, text=True).stderr
j = json.loads(meas[meas.rfind("{"):meas.rfind("}") + 1])
af += (f",loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
       f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
out = f"renders/kekasihku_4K_{tag}.mp4" if final else f"renders/preview_{tag}.mp4"
venc = (["-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-level:v", "5.2", "-x264-params", "aq-mode=3"]
        if final else ["-c:v", "libx264", "-preset", "veryfast", "-crf", "22"])
run(["ffmpeg", "-v", "error", "-stats", "-y", "-f", "concat", "-safe", "0", "-i", f"{gdir}/list.txt", "-i", mu["src"],
     "-filter_complex", f"[0:v]{','.join(vf)}[v];[1:a]{af}[a]", "-map", "[v]", "-map", "[a]",
     *venc, "-pix_fmt", "yuv420p", "-r", str(fps), "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
     "-c:a", "aac", "-b:a", "320k", "-t", f"{dur:.3f}", "-movflags", "+faststart", out])
print("OK", out)
