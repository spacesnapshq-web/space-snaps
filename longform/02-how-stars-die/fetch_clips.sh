#!/usr/bin/env bash
# Downloads every ESO / ESA-Hubble / ESA-Webb / NASA source used by build.py into clips/ and clips/img/.
# Safe to re-run: existing files are skipped, broken downloads resume. Total ~3.5 GB.
set -u
cd "$(dirname "$0")"; mkdir -p clips/img; cd clips
get(){ n=$1; u=$2; [ -s "$n" ] && return; for t in $(seq 1 20); do curl -sfL -C - -Y 20000 -y 30 --max-time 1800 -o "$n.part" "$u"; c=$?; if [ $c = 0 ]; then mv "$n.part" "$n"; echo "OK $n"; return; fi; [ $c = 33 ] && rm -f "$n.part"; echo "retry $n ($c)"; sleep 10; done; echo "FAILED $n"; }
H=https://cdn.esahubble.org/archives/videos; WB=https://cdn.esawebb.org/archives/videos; E=https://cdn.eso.org/videos

# --- Part 1: dying stars
get eso2003b.mp4 $E/ultra_hd/eso2003b.mp4               # zoom on Betelgeuse (ESO/VLT)
get eso2003c.mp4 $E/hd_1080p25_screen/eso2003c.mp4      # Betelgeuse before/after dimming (real SPHERE images)
get eso1726b.mp4 $E/ultra_hd/eso1726b.mp4               # zoom on Antares (VLTI image of its surface)
get heic1912b.mp4 $H/ultra_hd/heic1912b.mp4             # zoom on Eta Carinae
get heic1704a.mp4 $H/hd_1080p25_screen/heic1704a.mp4    # time-lapse SN 1987A ring
get weic2311b.mp4 $WB/ultra_hd/weic2311b.mp4            # zoom into Cassiopeia A
get weic2624a.mp4 $WB/ultra_hd/weic2624a.mp4            # pan Cas A (MIRI)
get weic2207a.mp4 $WB/ultra_hd/weic2207a.mp4            # zoom Southern Ring Nebula
get weic2601b.mp4 $WB/ultra_hd/weic2601b.mp4            # pan Helix Nebula
get heic1907b.mp4 $H/ultra_hd/heic1907b.mp4             # zoom Southern Crab Nebula
# --- Part 2: neutron stars
get heic2607b.mp4 $H/ultra_hd/heic2607b.mp4             # pan Crab Nebula (Hubble 2024)
get weic2326a.mp4 $WB/ultra_hd/weic2326a.mp4            # pan Crab (Webb)
get weic2326c.mp4 $WB/ultra_hd/weic2326c.mp4            # zoom into Crab (Webb)
get weic2417a.mp4 $WB/ultra_hd/weic2417a.mp4            # pan Crab (Webb MIRI+NIRCam)
get heic1717b.mp4 $H/ultra_hd/heic1717b.mp4             # neutron star merger animation -> ARTIST'S IMPRESSION
# --- Part 3: black holes
get eso1825c.mp4 $E/ultra_hd/eso1825c.mp4               # zoom into the heart of the Milky Way
get eso2208mwb.mp4 $E/ultra_hd/eso2208-eht-mwb.mp4      # zoom into Sgr A*
get opo1332a.mp4 $H/hd_1080p25_screen/opo1332a.mp4      # zoom into M87 jet (Hubble)
get eso2018a.mp4 $E/ultra_hd/eso2018a.mp4               # ESOcast: spaghettification (only parts without text)
# --- stills
get img/eso1907a.jpg https://cdn.eso.org/images/large/eso1907a.jpg                 # M87* (EHT)
get img/eso2208a.jpg https://cdn.eso.org/images/large/eso2208-eht-mwa.jpg          # Sgr A* (EHT)
get img/eso2003a.jpg https://cdn.eso.org/images/large/eso2003a.jpg                 # Betelgeuse before/after
get img/eso1726a.jpg https://cdn.eso.org/images/large/eso1726a.jpg                 # Antares surface
get img/heic1717a.jpg https://cdn.esahubble.org/archives/images/large/heic1717a.jpg # kilonova in NGC 4993
get img/heic2607a.jpg https://cdn.esahubble.org/archives/images/large/heic2607a.jpg # Crab Nebula 2024
get img/weic2326a.jpg https://cdn.esawebb.org/archives/images/large/weic2326a.jpg  # Crab Webb
get img/heic1704a.jpg https://cdn.esahubble.org/archives/images/large/heic1704a.jpg # SN 1987A
get img/weic2207a.jpg https://cdn.esawebb.org/archives/images/large/weic2207a.jpg  # Southern Ring
echo "ALL DONE"
