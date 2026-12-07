#!/usr/bin/env python3
"""Tulis edl.json: pelan shot ikut beat muzik (110 BPM, mula 20.215 s dalam lagu)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# masa beat dalam video (dari `npx hyperframes beats`, ditolak 20.215 s)
B={0:0.0,4:2.18,8:4.37,12:6.55,16:8.73,20:10.91,24:13.09,28:15.27,32:17.33,36:19.36,40:21.54,44:23.72,48:25.91,52:28.09,56:30.27,60:32.45,65:34.92,73:39.28,77:41.46,81:43.64,85:45.82,89:48.0,97:52.36,104:56.18,111:60.0}
L="0081_video.mp4"
shots=[
 (0,4,"0090_ms.MP4",0.0,1.2,None,"HOOK: top-down menara merah-putih berpusing (vertigo)",{"whip_out":True}),
 (4,8,L,4.3,1.0,0.42,"Drone naik atas bumbung, pokok kelapa + langit senja",{"whip_in":True}),
 (8,12,L,8.0,1.0,0.38,"Terbang ke depan atas lorong, nampak taman perumahan",{}),
 (12,16,L,14.0,2.5,0.30,"Pan taman perumahan, awan senja (dilajukan 2.5x)",{}),
 (16,20,"0089_ms.MP4",1.0,1.6,None,"Bird's eye condong, turun ke arah kampung",{}),
 (20,24,"0089_ms.MP4",12.0,[2.4,0.83],None,"Approach menara: SPEED RAMP laju -> perlahan",{}),
 (24,28,"0090_ms.MP4",3.0,1.6,None,"Menara yang sama dari atas (motion-match), menara keluar frame",{}),
 (28,32,"0091_ms.MP4",1.0,1.45,None,"Top-down berpusing atas hutan & jalan",{"whip_out":True}),
 (32,36,"0094_ms.MP4",0.5,1.6,None,"Top-down turun ke rumah",{"whip_in":True}),
 (36,40,"0095_ms.MP4",3.8,[2.2,1.0],None,"Orbit/spiral top-down, dedah bumbung solar: SPEED RAMP",{}),
 (40,44,"0096_ms.MP4",0.0,1.8,None,"Gerak sisi atas deretan bumbung solar (motion-match)",{}),
 (44,48,"0096_ms.MP4",4.2,1.8,None,"Undur & naik, nampak deretan rumah",{}),
 (48,52,L,22.0,2.2,0.30,"Taman perumahan + awan senja merah jambu",{"whip_out":True}),
 (52,56,L,32.0,1.6,[0.12,0.30],"Pan ke pantai (whip pan)",{"whip_in":True}),
 (56,60,"0089_ms.MP4",5.0,1.6,None,"Bird's eye bergerak ke depan",{}),
 (60,65,L,36.0,1.4,[0.30,0.85],"Menara di depan laut (crop ikut menara)",{"whip_out":True}),
 (65,73,"0092_ms.MP4",1.3,[1.6,0.83],None,"HERO: naik & dongak, dedah pantai, laut, pulau. SPEED RAMP pada lift muzik",{"whip_in":True}),
 (73,77,L,41.0,1.3,0.33,"Teluk & pulau (motion-match pantai)",{}),
 (77,81,L,44.0,1.5,0.50,"Pan dari pantai ke hutan & jalan",{}),
 (81,85,"0091_ms.MP4",5.5,1.6,None,"Top-down berpusing ke rumah",{}),
 (85,89,"0094_ms.MP4",5.0,[1.6,0.83],None,"Top-down turun rapat ke rumah: ramp perlahan",{}),
 (89,97,"0096_ms.MP4",10.5,[1.6,0.83],None,"HERO 2: naik tinggi, nampak bukit & bandar. SPEED RAMP",{}),
 (97,104,"0092_ms.MP4",6.55,0.83,None,"Outro: laut & langit senja merah jambu (slow-mo)",{}),
 (104,111,"0093_ms.MP4",1.0,0.83,None,"Outro: laut tenang, fade ke hitam",{}),
]
out=[]
for b0,b1,c,i,sp,cx,desc,ex in shots:
    d={"start":B[b0],"end":B[b1],"clip":c,"in":i,"speed":sp,"desc":desc}
    if cx is not None: d["cx"]=cx
    d.update(ex); out.append(d)
edl={"duration":60.0,"fps":50,"size":[1080,1920],"bpm":110,
 "music":{"file":"assets/music/newer-wave-kevin-macleod.mp3","title":"Newer Wave","artist":"Kevin MacLeod","license":"CC BY 4.0","in":20.215,"fade_out":3.0},
 "sfx":{"whoosh":"assets/sfx/whoosh-short.mp3","whoosh_gain":-6},"shots":out}
json.dump(edl,open(os.path.join(ROOT,"edl.json"),"w"),indent=1,ensure_ascii=False)
print(len(out),"shot")
