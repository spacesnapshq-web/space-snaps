#!/usr/bin/env bash
# Downloads every NASA/ESA/Hubble/Webb source used by build.py into clips/ and clips/img/.
# Safe to re-run: files that already exist are skipped, broken downloads resume.
# Total ~7 GB. NASA SVS is slow and sometimes drops connections; the script keeps retrying.
set -u
cd "$(dirname "$0")"; mkdir -p clips/img; cd clips
S=https://svs.gsfc.nasa.gov/vis
get(){ n=$1; u=$2; [ -s "$n" ] && return; for t in $(seq 1 40); do curl -sfL -C - -Y 20000 -y 30 --max-time 1800 -o "$n.part" "$u"; c=$?; if [ $c = 0 ]; then mv "$n.part" "$n"; echo "OK $n"; return; fi; [ $c = 33 ] && rm -f "$n.part"; echo "retry $n ($c)"; sleep 10; done; echo "FAILED $n"; }

# --- Sun: ESA Solar Orbiter (1080p, media.esa.int)
get so_campfires.mp4     "https://media.esa.int/legacy/delivery/public/videos/2020/07/014/orig-2007_014_AR_EN.mp4?dl"
get so_firstviews.mp4    "https://media.esa.int/legacy/delivery/public/videos/2020/07/013/orig-2007_013_AR_EN.mp4?dl"
get so_zoomcampfire.mp4  "https://media.esa.int/legacy/delivery/public/videos/2021/04/040/orig-2104_040_AR_EN.mp4?dl"
get so_manyfaces.mp4     "https://media.esa.int/legacy/delivery/public/videos/2024/11/016/orig-2411_016_AR_EN.mp4?dl"
get so_southpole.mp4     "https://media.esa.int/legacy/delivery/public/videos/2025/06/006/orig-2506_006_AR_EN.mp4?dl"

# --- Sun: NASA SDO / SVS
get flare_may24.mp4      $S/a010000/a014500/a014592/20240514_AR13664X87_131A_4k.mp4
get flare_oct23.mp4      $S/a010000/a014700/a014709/SDO_X3pt3_10-23-2024_300to430_131-304-171.mp4
get flare_oct26_304.mp4  $S/a010000/a014700/a014710/SDO_10-26-24_0603to0730UT_304.mp4
get flare_oct26_171.mp4  $S/a010000/a014700/a014710/SDO_10-26-24_0603to0730UT_171.mp4
get febflares.mp4        $S/a010000/a014900/a014973/14973_FebFlares_4K_H264.mp4
get eclipse_1080.mp4     $S/a010000/a015000/a015075/2026Eclipse_WB57GoPro_Totality_H264_1080.mp4
get eclipse_wb57.mp4     $S/a010000/a015000/a015075/2026Eclipse_WB57GoPro_Totality_H264-4K.mp4
get iss_aurora_1080.mp4  $S/a030000/a031300/a031375/ISS_20251112_071350-20251112_073549_1080p30.mp4
get iss_aurora.mp4       $S/a030000/a031300/a031375/ISS_20251112_071350-20251112_073549_2160p30.mp4
get parker_orbit.mp4     $S/a000000/a005400/a005428/Sentinels2024.ParkerPerihelionV2.ChaseView.HD1080_p30.mp4
get transit_171.mp4      $S/a000000/a003900/a003940/AIA171A_WholeSun.mp4
get transit_hmi.mp4      $S/a000000/a003900/a003940/HMIintensity_WholeSun.mp4
get img/transit_seq.jpg  $S/a010000/a010900/a010996/171_4k_Transit_Sequence.jpg
get img/transit_hmi.jpg  $S/a010000/a010900/a010996/HMIintensity_WholeSun_20120605T222847.jpg
get img/transit_304.jpg  $S/a010000/a010900/a010996/304_MidTransit_Full.jpg
get img/flare_oct26_multi.jpg $S/a010000/a014700/a014710/Oct_26_X1pt8_Flare_multi_big.jpg

# --- Venus: Magellan topography stills (SVS 3728)
for v in natural aphrodite_terra ishtar_terra beta_regio maat_mons chasmata; do get img/mag_$v.jpg $S/a000000/a003700/a003728/venus_$v.jpg; done

# --- Jupiter: ESA/Hubble + ESA/Webb
for v in heic1914b heic1914c heic2017a heic2113b; do get $v.mp4 https://cdn.esahubble.org/archives/videos/ultra_hd/$v.mp4; done
get heic1613a.mp4 https://cdn.esahubble.org/archives/videos/hd_1080p25_screen/heic1613a.mp4
get weic2510b.mp4 https://cdn.esawebb.org/archives/videos/ultra_hd/weic2510b.mp4
for i in opo9421b opo9433a; do get img/$i.jpg https://cdn.esahubble.org/archives/images/large/$i.jpg; done
for i in jupiter-auroras1 jupiter-auroras2; do get img/$i.jpg https://cdn.esawebb.org/archives/images/large/$i.jpg; done

# --- NASA Photojournal stills (Venus + Jupiter), original size via images-api.nasa.gov
nasa(){ id=$1; [ -s "img/$id.jpg" ] && return; u=$(curl -s --max-time 60 "https://images-assets.nasa.gov/image/$id/collection.json" | python3 -c "
import json,sys
l=json.load(sys.stdin); j=[x for x in l if x.lower().endswith(('.jpg','.jpeg','.png'))]
o=[x for x in j if '~orig' in x] or [x for x in j if '~large' in x] or j
print(o[0].replace('http://','https://').replace(' ','%20'))" 2>/dev/null); [ -n "$u" ] && get "img/$id.jpg" "$u" || echo "FAILED $id"; }
for id in PIA23791 PIA00104 PIA00270 PIA00271 PIA00254 PIA00106 PIA13001 PIA22335 PIA21775 PIA21772 PIA21376 PIA21778 PIA25887 PIA25726 PIA25330 PIA26331 PIA24681 PIA00601 PIA26445 PIA26350 PIA03529; do nasa $id; done
echo "ALL DONE"
