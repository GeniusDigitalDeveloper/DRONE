#!/usr/bin/env python3
"""Generate index.html (root composition) from edl.json.

Shots are <video class="clip"> elements, each inside an untimed wrapper <div class="shot">
that GSAP moves for slide/dissolve transitions (the timed <video> itself is never transformed).
Grades are added afterwards with `npx hyperframes media-treatment` (see scripts/apply_grades.sh),
so this script keeps any data-color-grading already present in index.html.
"""
import json, re, os

edl = json.load(open("edl.json"))
H = edl["handle"]
shots = edl["shots"]
TOTAL = shots[-1]["end"]

# Transitions at a cut (keyed by incoming shot id). Chosen only where the drone's motion
# direction on both sides matches (measured with phase correlation, see README).
#   dir: direction the frame travels. "left" = new shot enters from the right.
TRANS = {
    "s02": {"type": "slide", "dir": "left", "dur": 0.6},   # 0038 pans right -> content moves left
    "s05": {"type": "slide", "dir": "down", "dur": 0.6},   # 0036 flies forward -> content moves down
    "s12": {"type": "slide", "dir": "up", "dur": 0.6},     # 0053 / 0056 content moves up
    "s13": {"type": "slide", "dir": "right", "dur": 0.6},  # 0056 / 0071 content moves right
    "s16": {"type": "dissolve", "dur": 0.8},               # calm outro
}

old = open("index.html").read() if os.path.exists("index.html") else ""
def kept_grade(vid):
    m = re.search(rf'id="{vid}"[^>]*?data-color-grading=\'([^\']*)\'', old)
    return f" data-color-grading='{m.group(1)}'" if m else ""

videos, tweens = [], []
for i, s in enumerate(shots):
    start, end, rate = s["start"], s["end"], s["rate"]
    t_in = TRANS.get(s["id"])
    t_out = TRANS.get(shots[i + 1]["id"]) if i + 1 < len(shots) else None
    pre = t_in["dur"] / 2 if t_in else 0.0
    post = t_out["dur"] / 2 if t_out else 0.0
    v_start = start - pre
    v_dur = (end + post) - v_start
    media_start = H - pre * rate
    vid = f"v{s['id'][1:]}"
    src = f"assets/footage/{s['id']}_{s['clip']}.mp4"
    rate_attr = f' data-playback-rate="{rate}"' if rate != 1.0 else ""
    videos.append(
        f'      <!-- {s["id"]} | {s["clip"]} | {s["act"]} | {s["role"]} -->\n'
        f'      <div class="shot" id="w{s["id"][1:]}" style="z-index: {i + 1}">\n'
        f'        <video id="{vid}" class="clip" src="{src}" data-start="{v_start:.2f}" '
        f'data-duration="{v_dur:.2f}" data-media-start="{media_start:.2f}"{rate_attr} '
        f'data-track-index="{i % 2}" muted playsinline{kept_grade(vid)}></video>\n'
        f'      </div>'
    )
    if t_in:
        T, d = start - t_in["dur"] / 2, t_in["dur"]
        prev_w = f"#w{shots[i - 1]['id'][1:]}"
        cur_w = f"#w{s['id'][1:]}"
        if t_in["type"] == "slide":
            axis, sign = {"left": ("x", -1), "right": ("x", 1), "up": ("y", -1), "down": ("y", 1)}[t_in["dir"]]
            size = 1920 if axis == "x" else 1080
            tweens.append(f'      tl.fromTo("{prev_w}", {{ {axis}: 0 }}, {{ {axis}: {sign * size}, duration: {d}, ease: "power2.inOut" }}, {T:.2f});')
            tweens.append(f'      tl.fromTo("{cur_w}", {{ {axis}: {-sign * size} }}, {{ {axis}: 0, duration: {d}, ease: "power2.inOut" }}, {T:.2f});')
        else:
            tweens.append(f'      tl.fromTo("{cur_w}", {{ opacity: 0 }}, {{ opacity: 1, duration: {d}, ease: "sine.inOut" }}, {T:.2f});')

sfx = []
for k, (sid, t) in enumerate([(sid, None) for sid, tr in TRANS.items() if tr["type"] == "slide"]):
    s = next(x for x in shots if x["id"] == sid)
    sfx.append(f'    <audio id="sfx-whoosh-{k + 1}" class="clip" src="assets/sfx/whoosh-short.mp3" '
               f'data-start="{s["start"] - 0.32:.2f}" data-duration="0.57" data-track-index="11" data-volume="0.28"></audio>')

html = f"""<!doctype html>
<html lang="ms" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <title>Dewan Permata Camar — PCM</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; }}
      #ground {{ position: absolute; inset: 0; background: #000; }}
      .shot {{ position: absolute; inset: 0; }}
      .shot video {{ position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; object-fit: cover; }}
      #fade {{ position: absolute; inset: 0; background: #000; z-index: 90; pointer-events: none; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1920" data-height="1080">
      <div id="ground"></div>

{chr(10).join(videos)}

      <!-- grafik: logo intro, tajuk, outro -->
      <div id="intro-logo" data-composition-id="intro-logo" data-composition-src="compositions/intro-logo.html"
        data-start="0" data-duration="3.70" data-track-index="2" data-track-kind="graphics"
        data-width="1920" data-height="1080" style="z-index: 60"></div>
      <div id="title" data-composition-id="title" data-composition-src="compositions/title.html"
        data-start="3.54" data-duration="4.50" data-track-index="2" data-track-kind="graphics"
        data-width="1920" data-height="1080" style="z-index: 60"></div>
      <div id="outro" data-composition-id="outro" data-composition-src="compositions/outro.html"
        data-start="52.50" data-duration="{TOTAL - 52.5:.2f}" data-track-index="2" data-track-kind="graphics"
        data-width="1920" data-height="1080" style="z-index: 60"></div>

    <!-- muzik: "{edl['music']['title']}" oleh {edl['music']['artist']}, {edl['music']['license']} -->
    <audio id="music" class="clip" src="{edl['music']['src']}" data-start="0" data-duration="{TOTAL:.2f}"
      data-track-index="10" data-volume="0.8" data-fade-out="2.5"></audio>
    <audio id="sfx-logo" class="clip" src="assets/sfx/sparkle.mp3" data-start="0.55" data-duration="1.80" data-track-index="11" data-volume="0.22"></audio>
{chr(10).join(sfx)}

      <div id="fade"></div>
    </div>

    <script>
      const tl = gsap.timeline({{ paused: true }});
      // fade dari hitam di awal, fade ke hitam di akhir
      tl.fromTo("#fade", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.8, ease: "sine.out" }}, 0);
      tl.to("#fade", {{ opacity: 1, duration: 1.6, ease: "sine.in" }}, {TOTAL - 1.7:.2f});
      // transisi (slide ikut arah gerakan drone, dissolve ke outro)
{chr(10).join(tweens)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open("index.html", "w").write(html)
print("index.html written:", len(shots), "shots,", TOTAL, "s")
