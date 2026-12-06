---
name: drone-sound-design
description: Reka bunyi video drone - buang bunyi propeller, pilih muzik bebas royalti/tanpa tuntutan hak cipta (YouTube Audio Library, Kevin MacLeod CC BY, Pixabay Music), susun build-up ke reveal, SFX whoosh/riser/impact, dan normalkan ke -14 LUFS. Guna ffmpeg loudnorm atau HyperFrames audio.
---

# Sound design drone

## 1. Bunyi asal drone

Bunyi propeller hampir sentiasa dibuang: `-an` pada klip, atau `muted` dalam HyperFrames. Simpan hanya jika ada bunyi ambien bermakna (ombak, azan, orang ramai) — itupun pada -25 dB di bawah muzik.

## 2. Muzik bebas royalti

| Sumber | Lesen | Nota |
|---|---|---|
| YouTube Audio Library (Studio → Audio Library) | Bebas guna di YouTube; ada yang perlu atribusi | Paling selamat untuk YouTube |
| Kevin MacLeod (incompetech.com) | CC BY 4.0 | **Wajib kredit** dalam deskripsi |
| Pixabay Music | Pixabay License | Tiada kredit wajib; muat turun melalui browser |
| Muzik dijana sendiri (MusicGen/Lyria) | Milik pengguna | Kualiti sederhana |

Kredit CC BY (salin ke deskripsi):

```
Music: "<Tajuk>" by Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
```

Muzik "epic" yang baik untuk reveal bangunan: bermula perlahan (piano/strings), build (perkusi), klimaks, ekor tenang. Ukur envelope untuk cari klimaks:

```bash
ffmpeg -i track.mp3 -af "aresample=8000,asetnsamples=16000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null - | grep RMS
```

(Satu nilai = 2 s.) Letak shot reveal pada tetingkap RMS tertinggi.

## 3. Sync dengan beat

```bash
npx hyperframes beats            # tulis beats/<audio>.json
```

Atau `aubio beat track.mp3`. Cut penting pada downbeat; reveal pada hentakan pertama klimaks.

## 4. SFX

- Whoosh pada slide/whip (–12 dB di bawah muzik)
- Riser 1–2 s sebelum reveal
- Impact/boom pada logo atau reveal
- Ambien angin halus untuk shot tinggi

## 5. Loudness

Sasaran: **-14 LUFS integrated, true peak ≤ -1 dBTP** (YouTube, Instagram, TikTok).

```bash
ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=summary -f null -
ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1:LRA=11 -ar 48000 mix_norm.wav
```

Fade in 0.5–1 s di awal, fade out 2–4 s di akhir dengan visual.
