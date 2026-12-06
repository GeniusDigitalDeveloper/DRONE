#!/bin/bash
# Muat turun klip raw yang digunakan (folder Google Drive dikongsi "anyone with link").
# Guna: bash scripts/download_raw.sh <folder_output>
set -e
out=${1:-footage/raw}; mkdir -p "$out"; cd "$out"
cat <<'IDS' | xargs -P 6 -n 2 sh -c '[ -f "$1.MP4" ] || curl -sS -L --retry 4 -o "$1.MP4" "https://drive.usercontent.google.com/download?id=$0&export=download&confirm=t" && echo "ok $1"'
1oGQWHQlH6_gecIUJgYJraCXz85-iQpdZ 0053
1E8UAjzTZ4zHWiqWohMinTiXKCYlX6keH 0038
1xHWEixQiSI2LUP74LOL8Kc29GIEnZqm9 0040
1-r3LoM0SDJ_1Th3YN_GqJcyYrB0vZ9as 0035
1RQ7FCHUWd6NZUpdgaFQ1bjlO2A9zrqdf 0036
1cpCjq5aN1Iy-GZ8FCUg-zKA6lzhTURiy 0037
1hBQqTHWKG-saDihLmpusrUDzlwSnuJnU 0050
1AqGMgc42uea6ml3C-rtFZYOJTXGYk4_t 0049
1irJaIXgDCZrSMqiL8A-JPJzN15DstIZi 0051
1X9o3yo8oa6NIUl0WqE6DUUKaABjHFJhX 0052
1izGxUBjK4lb6xwviT0HmW_5afEfivRNO 0056
1XhqLAqJe977klu6kP9e5lmUovla_3Wyz 0071
1M6qH05tdLJEGUkXLzJ_mTGnGVWKxQPsA 0068
1SC8CykP6t1Zp5dhLaH4LRD4O5p7Q6U93 0067
1z8TJ9btQICBa_yQRdmodmAYaZ5AeOqlI 0064
IDS
