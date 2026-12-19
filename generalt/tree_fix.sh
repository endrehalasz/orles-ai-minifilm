#!/bin/bash
# tree canopy brightness hold: usage tree.sh out.mp4 [target]
D=~/Downloads/Helikopter-minifilm; IN=$D/ORLES_v10_rotor_szin.mp4; TG=${2:-70}
# n = frame number. meas(n): 70 until 28, ->90 at 52, ~89 afterwards. target: TG until 52 then ->89 at 110
G="if(lt(N,28),1,if(lt(N,52),$TG/(70+20*(N-28)/24),if(lt(N,110),($TG+(89-$TG)*(N-52)/58)/89,1)))"
ffmpeg -v error -y -i $IN -filter_complex "[0:v]split[a][b];[b]crop=640:1080:0:0,format=yuv420p,geq=lum='lum(X,Y)*(1-clip((140-lum(X,Y))/30,0,1)*(1-($G)))':cb='cb(X,Y)':cr='cr(X,Y)'[t];[a][t]overlay=0:0:format=yuv420,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -crf 12 -preset slow -c:a copy $1
