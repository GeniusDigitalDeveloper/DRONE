#!/bin/bash
# Muat turun footage raw dari folder Google Drive ustaz (dikongsi "anyone with link").
# Guna: bash scripts/download_raw.sh [folder_output]
set -e
out=${1:-footage/raw}; mkdir -p "$out"; cd "$out"
cat <<'IDS' | xargs -P 6 -n 2 sh -c '[ -s "$1" ] || curl -sS -L --retry 4 -o "$1" "https://drive.usercontent.google.com/download?id=$0&export=download&confirm=t" && echo "ok $1"'
1B6qMbnl7GEzbzYgSNYejZgyyQdXwkXNn D0114.mp4
13ycFnLkJ2H4KmVFNJLqi472teIiUwcux D0113.mp4
1fkvx7-1KE463fOmrpEVIT_Ncqz69Suuh D0111.mp4
1u8CaH3VtR9YJkBo0DhuEY0kB8GIWxUO4 D0112.mp4
1-YCPRoNYWKuDkW3sTWZ4RpQPQgs1IMYg M0118.MP4
1gxAtMD532VFiigIEX4IGiE5sOImo5mSJ M0125.MP4
1ddR2SMO5qUPNfNGFcFW7HGPZxH1sI1UT M0119.MP4
1TaviGDs2IZvY_x2qS-J29hHjPtkWlROL M0120.MP4
1Cmv6MvbAXOEtXJ95XVrZO_jvcNf4JRxv M0122.MP4
1LphzT0ofuviIWrn2ipaR5e-clOQQ6urK M0123.MP4
1hVdEvfzapqxymrecl4URjlEqvXgI8VH6 M0121.MP4
1ZBDIG9e8lz3lbdVdstzWfsUWNbT-RMdm M0124.MP4
1Pga6LM96InyptkNrZIrGHyHaKPNSlymk IMG_4225.MOV
1VqSIDwj6rL9XkKgAO_-3ThPgndvj5ts9 IMG_4202.MOV
116GLerltCtpOI_qKn8SaSC4PG1HJHeII IMG_4180.MOV
1ckACuoANgqrw33L0gGwz66RswhUbdd8M IMG_4209.MOV
1Ymz1b5p_cBKXnrMj2zCcEh_xXdJT-Kze IMG_4158.MOV
1TmTGvXuyvP6yON8C5FlHdJQ_rBuZ7SvQ IMG_4207.MOV
17Tj5laebCB8VxyZYfraIiVaUZ5SLI7Hp IMG_4181.MOV
1wQRGEtFkLC4U0KN5RXg_xJPtiQFX6_FJ IMG_4210.MOV
137b6Xo13RuLlt6tOMU65wCWH-dZfIiKZ IMG_4224.MOV
1A-r0OeOSAmGmJN9xkUqwdhiv2ZvErOA6 IMG_4189.MOV
1HAfsw1rWPYsnm_gRnRogdCefW70fGmj_ IMG_4178.MOV
1HgvHEv56Pf2FAR8WxMHN0l73hQV2RrQc IMG_4179.MOV
1QPHTczDUedfIWR88G1eZfrt2uxo4liQp IMG_4222.MOV
1nM7MUzCUEX9OxRG4XvtIcn5gIAp9mke2 IMG_4188.MOV
1EdsnaLLeAAjqofY6pFJewzF8pmykezaK IMG_4214.MOV
110lv8TiCQL5H_9fJaFDEgCCLj1jf5ojw IMG_4220.MOV
15D23blwCvUyDA4mI9--oNmKWeglooDWc IMG_4217.MOV
1-vOtRFYD-L9xHC68FekI4g86XFyXByii IMG_4223.MOV
1gOO8HkpY949FkIVU0zDDIGUTZBoKLFPn IMG_4186.MOV
1d0w7WiE9SGQ1ophQ6VSDBG2FQBlvtC2W IMG_4187.MOV
IDS
# Lagu (Rahmat - Kekasihku) dari Google Drive ustaz
cd - >/dev/null; mkdir -p assets/music
[ -s assets/music/rahmat-kekasihku.mp3 ] || curl -sS -L --retry 4 -o assets/music/rahmat-kekasihku.mp3 "https://drive.usercontent.google.com/download?id=1Uhz48akJujg0Cu2wf7_gbpnyMlt-1EmH&export=download&confirm=t"
