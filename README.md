# DRONE

Kit skill edit video drone (semua alat percuma) + projek edit HyperFrames.

## Skill

| # | Skill | Guna untuk | Alat percuma |
|---|-------|------------|--------------|
| 1 | [`drone-edit-pro`](.claude/skills/drone-edit-pro/SKILL.md) | Skill induk, mula di sini: aliran kerja 7 langkah editor pro | — |
| 2 | [`drone-free-footage`](.claude/skills/drone-free-footage/SKILL.md) | Dapatkan footage bila tiada: stok drone 4K atau prompt siap untuk AI | Pexels, Pixabay, Mixkit, Google Flow, Kling, Wan |
| 3 | [`drone-footage-prep`](.claude/skills/drone-footage-prep/SKILL.md) | Backup, proxy, semak profil D-Log/HLG, pilih klip terbaik | ffmpeg / ffprobe |
| 4 | [`drone-stabilize-and-fix`](.claude/skills/drone-stabilize-and-fix/SKILL.md) | Luruskan horizon, stabilkan, jello, flicker, noise, slow-mo, speed ramp, hyperlapse | ffmpeg vidstab, Gyroflow, DaVinci Resolve |
| 5 | [`drone-color-grading`](.claude/skills/drone-color-grading/SKILL.md) | Tukar log ke Rec.709, padankan warna antara klip, look ikut genre | DaVinci Resolve, LUT rasmi DJI, ffmpeg |
| 6 | [`drone-cinematic-storytelling`](.claude/skills/drone-cinematic-storytelling/SKILL.md) | Jenis shot, struktur video, hook 3 saat, cut ikut beat, templat genre | DaVinci Resolve / CapCut |
| 7 | [`drone-sound-design`](.claude/skills/drone-sound-design/SKILL.md) | Buang bunyi propeller, muzik, bunyi latar, SFX, -14 LUFS | ffmpeg, YouTube Audio Library |
| 8 | [`drone-export-delivery`](.claude/skills/drone-export-delivery/SKILL.md) | Eksport YouTube 4K dan Reels/TikTok 9:16, semakan akhir | ffmpeg |

## Pasang (deploy) skill

- **Claude Code** — automatik: skill dalam `.claude/skills/` dimuatkan bila repo ini dibuka. Untuk semua projek: `cp -r .claude/skills/drone-* ~/.claude/skills/`
- **Claude.ai / Claude app** — Settings → Capabilities → Skills → *Upload skill*, pilih fail ZIP dalam [`dist/`](dist/) satu persatu.

## Projek

- [`projects/dewan-permata-camar`](projects/dewan-permata-camar) — video showcase Dewan Permata Camar (PCM), Kuantan, Pahang. 16:9 1920×1080, HyperFrames.
