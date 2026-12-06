---
name: drone-cinematic-storytelling
description: Susun cerita video drone - kenal jenis shot (reveal, orbit, top-down, flyover, pull-back, tracking), struktur video, hook 3 saat, potong ikut beat muzik, transisi ikut arah gerakan, dan templat ikut genre (bangunan/hartanah, travel, wedding, event). Guna DaVinci Resolve, CapCut atau HyperFrames.
---

# Cinematic storytelling drone

## Jenis shot & guna

| Shot | Rupa | Guna terbaik |
|---|---|---|
| Establishing wide | Tinggi, perlahan, lokasi penuh | Buka cerita / outro |
| Forward push / flyover | Terbang ke arah subjek | Bina jangkaan |
| Reveal | Naik dari belakang halangan / tilt up | Klimaks |
| Orbit | Pusing keliling subjek | Tunjuk bentuk bangunan |
| Top-down (bird's eye) | Kamera 90° ke bawah, berputar/naik | Corak, rehat visual |
| Pull-back / rise | Undur & naik dari subjek | Penutup tenang |
| Tracking | Ikut objek bergerak | Aksi |

## Struktur (60–90 s)

1. **Hook 0–3 s**: shot paling cantik (matahari terbit, reveal) + logo/tajuk.
2. **Establishing 3–15 s**: wide, lokasi, konteks (laut, bandar, kampung).
3. **Approach 15–30 s**: semakin dekat ke subjek, top-down, detail sekeliling.
4. **Build 30–45 s**: orbit, flyover, tempo cut makin laju ikut muzik.
5. **Reveal 45–52 s**: shot paling kuat (nama bangunan, fasad depan) tepat pada drop/klimaks muzik.
6. **Outro**: wide tenang, logo, fade out.

## Peraturan potong

- Cut **pada beat** (downbeat/bar) — kesan: `npx hyperframes beats` atau tanda manual di Resolve.
- Panjang shot ikut tenaga: bahagian perlahan 4–6 s, build 2–3 s, klimaks tahan 4–6 s.
- Masuk shot **dalam gerakan**, keluar sebelum drone berhenti/berpusing.
- Jangan letak dua shot dengan gerakan & arah yang sama berturut-turut kecuali sebagai sambungan sengaja.

## Transisi

- Lalai: **cut**.
- **Slide/push** hanya bila arah gerakan dua shot sama (drone bergerak ke kanan → slide ke kiri, iaitu frame baru masuk dari kanan). Hadkan 2–4 dalam 60 s.
- Crossfade/dip-to-black untuk perubahan masa (pagi → petang) atau outro.
- Whip pan: tambah blur gerakan + whoosh.

## Selamat 9:16

Crop 9:16 dari 1920×1080 = tetingkap 608×1080 (31.6% lebar). Subjek mesti dalam tetingkap itu. Untuk shot yang subjeknya di tepi atau bergerak, kesan kedudukan subjek (cth. warna bumbung) setiap 0.5 s dan simpan track x crop per shot; untuk close-up yang subjeknya lebih lebar dari 608 px, pusatkan pada butiran paling penting (nama bangunan, pintu masuk).

## Templat genre

- **Bangunan / dewan / hartanah**: wide kawasan → approach → top-down bumbung → orbit fasad → reveal nama → pull-back.
- **Travel**: hook pemandangan → montage lokasi ikut beat → orang/aktiviti → matahari terbenam.
- **Wedding**: venue reveal → detail → pasangan → wide akhir.
- **Event**: crowd wide → aksi → highlight → logo.
