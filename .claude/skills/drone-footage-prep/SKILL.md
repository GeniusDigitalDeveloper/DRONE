---
name: drone-footage-prep
description: Sediakan footage drone mentah sebelum edit - backup, semak metadata dengan ffprobe, kenal pasti profil warna (Normal/Rec.709, D-Log, D-Log M, HLG), buat proxy 1080p H.264, buat contact sheet dan pilih klip terbaik ke dalam EDL. Guna selepas muat turun footage dan sebelum potong.
---

# Prep footage drone

## 1. Backup & susun

```bash
mkdir -p footage/raw footage/proxy footage/thumbs
# salin, jangan pindah; semak saiz selepas salin
rsync -a --info=progress2 /sumber/ footage/raw/
echo "footage/raw/" >> .gitignore
```

Google Drive (folder dikongsi "anyone with link"): `curl -L -o out.MP4 "https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t"` — jalankan beberapa serentak dengan `xargs -P 6`.

## 2. Semak metadata

```bash
for f in footage/raw/*.MP4; do
  ffprobe -v error -select_streams v:0 \
    -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,color_transfer,color_primaries \
    -show_entries format=duration -of csv=p=0 "$f" | tr '\n' ' '; echo " $f"
done
```

Tafsir profil:

| `color_transfer` / rupa | Profil | Tindakan grading |
|---|---|---|
| `bt709`, kontras normal | Normal / Rec.709 | Pembetulan ringan sahaja |
| `bt709` tetapi pudar, kelabu | D-Log / D-Log M | LUT rasmi DJI → Rec.709 dahulu |
| `arib-std-b67` | HLG | Tukar HLG → Rec.709 (tonemap) |
| `smpte2084` | HDR10/PQ | Tonemap ke SDR |

Fail `*_mastershotclip.MP4` (DJI MasterShots) biasanya Normal Rec.709 dan sudah pendek.

## 3. Proxy 1080p (untuk edit pantas & HEVC 10-bit yang berat)

```bash
ffmpeg -i in.MP4 -map 0:v:0 -an -vf "scale=1920:1080:flags=lanczos,format=yuv420p" \
  -c:v libx264 -preset medium -crf 18 -r 30 -movflags +faststart footage/proxy/out.mp4
```

Potong terus segmen yang dipilih (`-ss IN -t DUR` sebelum `-i`) untuk jimat ruang.

## 4. Contact sheet

```bash
ffmpeg -i in.MP4 -vf "fps=1/2,scale=480:-1,tile=6x2" -frames:v 1 footage/thumbs/in.jpg
```

Lihat setiap sheet, kemudian nilai klip: **kestabilan, cahaya, subjek jelas, gerakan bermakna, horizon**.

## 5. EDL

Tulis `EDL.md`:

| # | Klip | In | Out | Gerakan | Arah | Tujuan |
|---|------|----|-----|---------|------|--------|
| 1 | 0038 | 3.0 | 9.0 | pan kanan | → | hook / intro |

Tanda klip terbaik untuk: hook, establishing, reveal, outro. Abaikan klip goyang, terlalu gelap/terang, atau berulang.
