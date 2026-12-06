---
name: drone-stabilize-and-fix
description: Betulkan masalah teknikal footage drone - horizon senget, goyang, jello (rolling shutter), flicker (lampu/propeller shadow), noise malam, slow-motion, speed ramp dan hyperlapse - dengan ffmpeg (vidstab, deflicker, hqdn3d, minterpolate), Gyroflow atau DaVinci Resolve. Guna bila klip senget, goyang, berkelip, bising atau perlu ubah kelajuan.
---

# Stabilkan & betulkan

Buat pada proxy/segmen yang dipilih sahaja. Sentiasa banding sebelum/selepas.

## Horizon senget

Ukur sudut pada satu frame (cth. 1.2° ikut jam), kemudian:

```bash
ffmpeg -i in.mp4 -vf "rotate=-1.2*PI/180:ow=iw:oh=ih:c=none,scale=iw*1.04:-1,crop=1920:1080" out.mp4
```

Zoom 3–5% untuk sembunyi tepi hitam.

## Goyang (vidstab, 2 laluan)

```bash
ffmpeg -i in.mp4 -vf vidstabdetect=shakiness=5:accuracy=15:result=t.trf -f null -
ffmpeg -i in.mp4 -vf "vidstabtransform=input=t.trf:smoothing=30:zoom=3:optzoom=0,unsharp=5:5:0.6" out.mp4
```

Gyroflow (percuma) lebih tepat jika ada data gyro (DJI Avata/O3/O4).

## Jello / rolling shutter

Tiada pembetulan sempurna dalam ffmpeg. Pilihan: potong bahagian bergetar; Resolve Studio "Rolling Shutter" ; atau vidstab dengan `smoothing=10`. Pencegahan: ND filter, propeller seimbang.

## Flicker

```bash
ffmpeg -i in.mp4 -vf "deflicker=mode=pm:size=10" out.mp4
```

Untuk timelapse/hyperlapse guna `size=20`.

## Noise (malam / ISO tinggi)

```bash
ffmpeg -i in.mp4 -vf "hqdn3d=3:3:6:6" out.mp4          # ringan, pantas
ffmpeg -i in.mp4 -vf "nlmeans=s=3:p=7:r=15" out.mp4     # kualiti, perlahan
```

## Kelajuan

| Kesan | Perintah |
|---|---|
| Slow-mo dari 60p ke 30p (bersih) | `-vf "setpts=2*PTS" -r 30` |
| Slow-mo dari 30p (interpolasi) | `-vf "minterpolate=fps=60:mi_mode=mci,setpts=2*PTS"` |
| Laju 2× | `-vf "setpts=0.5*PTS"` |
| Hyperlapse (8×) | `-vf "setpts=PTS/8,deflicker" -r 30` |

Speed ramp: potong kepada 3 segmen (normal → laju → normal) atau dalam HyperFrames guna `data-playback-rate` per klip; letak bahagian laju pada transisi/whip.

## Semakan

- Tepi hitam tiada selepas rotate/stab
- Tiada "warping" pada bangunan selepas stabilisasi
- Kelajuan konsisten dengan beat muzik
