#!/bin/bash
# usage: comp3.sh out_raw.mp4 result.mp4   (base = original v6 film, new audio from v8_hangfix; window starts at film frame 10)
cd /private/tmp/claude-501/s/902644987572/scratchpad/rot
V=~/Downloads/Helikopter-minifilm/ORLES_VEGLEGES_v6.mp4; A=~/Downloads/Helikopter-minifilm/ORLES_v8_hangfix.mp4
ffmpeg -v error -y -i $V -i src2.mp4 -i $1 -i mask2.mp4 -i $A -filter_complex "\
[3:v]format=gray,fade=t=in:s=2:n=3,fade=t=out:s=40:n=8,gblur=sigma=2[m];\
[1:v]format=yuv444p,split[s1][s2];\
[s2]gblur=sigma=14[sb];\
[2:v]format=yuv444p[oo];\
[oo][sb]blend=c0_expr='A':c1_expr='0.03*A+0.97*B':c2_expr='0.03*A+0.97*B'[o];\
[s1]format=gbrp[s];[o]format=gbrp[og];[m]format=gray[mm];\
[s][og][mm]maskedmerge,format=yuv420p,setpts=PTS+10/24/TB[crop];\
[0:v][crop]overlay=544:270:eof_action=pass,format=yuv420p[v]" -map "[v]" -map 4:a -c:v libx264 -crf 12 -preset slow -c:a copy -shortest $2
