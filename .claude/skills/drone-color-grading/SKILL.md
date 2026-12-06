---
name: drone-color-grading
description: Gred warna footage drone - tukar D-Log/D-Log M/HLG ke Rec.709 dengan LUT rasmi DJI, betulkan exposure dan white balance, jaga detail langit, cerahkan shadow, padankan warna antara klip berlainan waktu, dan pilih look ikut genre (travel, real estate, wedding, malam). Guna DaVinci Resolve, ffmpeg atau HyperFrames media-treatment.
---

# Color grading drone

Urutan: **teknikal (log→709) → pembetulan (exposure, WB) → padanan antara klip → look kreatif (ringan)**.

## 1. Log → Rec.709

- D-Log M / D-Log: muat turun LUT rasmi DJI (laman produk DJI → Downloads → "D-Log M to Rec.709 vivid LUT").
- ffmpeg: `-vf "lut3d=DJI_DLogM_to_Rec709.cube"`
- HLG: `-vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"`
- Footage Normal/MasterShots sudah Rec.709 — langkau.

## 2. Ukur sebelum ubah

```bash
ffmpeg -ss 5 -i in.mp4 -frames:v 1 -vf "signalstats,metadata=print" -f null - 2>&1 | grep -E "YAVG|UAVG|VAVG|YHIGH|YLOW"
```

- `YAVG` sasaran ~100–120 (8-bit) untuk siang.
- `UAVG`/`VAVG` ≈ 128 = neutral. U>128 = kebiruan, V>128 = kemerahan.
- `YHIGH` hampir 235 = langit hampir clip → jangan naikkan exposure global; angkat shadow sahaja.

## 3. Pembetulan (ffmpeg)

```bash
# angkat shadow, jaga highlight (langit), sedikit kontras
-vf "curves=master='0/0.02 0.25/0.29 0.5/0.52 0.8/0.81 1/0.98'"
# white balance: kurangkan biru/naikkan merah
-vf "colorbalance=rs=0.02:bs=-0.03:rm=0.01:bm=-0.02"
# saturasi neutral (1.0 = asal)
-vf "eq=saturation=0.95:gamma=1.03"
```

HyperFrames: gunakan `npx hyperframes media-treatment --selector '#v1' --analyze --json` untuk cadangan, kemudian `--grading '{...}' --apply`. Jangan guna CSS filter.

## 4. Padankan antara klip

1. Pilih **klip rujukan** (cahaya paling neutral, biasanya tengah hari tanpa cast).
2. Ukur `YAVG/UAVG/VAVG` setiap klip pada frame wakil.
3. Laraskan klip lain sehingga U/V dalam ±3 dan Y dalam ±10 dari rujukan.
4. Elemen penanda: **warna bumbung, rumput, langit**. Bumbung merah yang sama mesti nampak sama.
5. Shot matahari terbit/terbenam boleh kekal hangat — itu niat, tetapi jangan biar ia "memerahkan" bangunan dalam shot sebelahnya.

## 5. Look ikut genre (ringan, intensiti 0.3–0.6)

| Genre | Look |
|---|---|
| Real estate / bangunan | Neutral, putih bersih, langit biru natural, sat 0.95–1.05 |
| Travel | Sedikit hangat, kontras sederhana, hijau lebih kaya |
| Wedding | Lembut, highlight hangat, kontras rendah |
| Malam | Hitam dalam, lampu hangat, noise dikawal, langit biru gelap |

Elak: teal-orange pekat, saturasi > 1.2, langit cyan, kulit/bumbung oren.

## 6. Semak

- Bandingkan semua klip dalam satu grid (`tile`) — mesti nampak satu filem.
- Langit tidak clip, shadow tidak hitam legam.
