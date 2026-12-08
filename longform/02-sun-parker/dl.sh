cd "$(dirname "$0")/clips"
get(){ [ -s "$1" ] || curl -s -L --retry 3 -o "$1.part" "$2" && mv "$1.part" "$1"; echo "done $1"; }
get wispr.mp4 http://svs.gsfc.nasa.gov/vis/a010000/a014800/a014865/14865_ParkerWISPR_H264_4K.mp4 &
get peri.mp4 http://svs.gsfc.nasa.gov/vis/a000000/a005400/a005428/Sentinels2024.ParkerPerihelionV2.HAE.AU.clockSlate.UHD3840_2160p30.mp4 &
get chase.mp4 http://svs.gsfc.nasa.gov/vis/a000000/a005400/a005428/Sentinels2024.ParkerPerihelionV2.ChaseView.HD1080_p30.mp4 &
wait
get tour.mp4 http://svs.gsfc.nasa.gov/vis/a000000/a005500/a005534/ParkerSPExtended.TourView1.HAE.AU.clockSlate_EarthTarget.UHD3840_2160p30.mp4 &
get febflares.mp4 https://svs.gsfc.nasa.gov/vis/a010000/a014900/a014973/14973_FebFlares_4K_H264.mp4 &
get eclipse.mp4 https://svs.gsfc.nasa.gov/vis/a010000/a015000/a015075/2026Eclipse_WB57GoPro_Totality_H264-4K.mp4 &
wait
get iss-aurora.mp4 http://svs.gsfc.nasa.gov/vis/a030000/a031300/a031375/ISS_20251112_071350-20251112_073549_2160p30.mp4 &
get parker-visit.mp4 http://svs.gsfc.nasa.gov/vis/a010000/a012900/a012953/EugeneParkerVisitsPSPSC_March10_2017.mp4 &
get heatshield.mp4 http://svs.gsfc.nasa.gov/vis/a010000/a012900/a012992/18-06-27_PSP_Flight_TPS_Installation_B-Roll_UHD_V2_Short_18-00001.mp4 &
wait
get touches.mp4 http://svs.gsfc.nasa.gov/vis/a010000/a014000/a014045/14045_ParkerTouchesSun_H264.mp4 &
get switchback-res.mp4 http://svs.gsfc.nasa.gov/vis/a020000/a020300/a020354/Parker_SP_new_results_4K_h264.mp4 &
get swind.mp4 http://svs.gsfc.nasa.gov/vis/a020000/a020200/a020299/SWind_Texture_h264_4k_60fps.mp4 &
get switchback-sun.mp4 http://svs.gsfc.nasa.gov/vis/a020000/a020200/a020299/SwitchbackSun_h264_4k_60fps.mp4 &
wait
echo ALLDONE
get parker-portrait.jpg http://svs.gsfc.nasa.gov/vis/a010000/a013000/a013008/20170518_Parker_3024.jpg
get parker-portrait2.jpg http://svs.gsfc.nasa.gov/vis/a010000/a013000/a013008/20170518_Parker_3080.jpg
echo ALLDONE2
