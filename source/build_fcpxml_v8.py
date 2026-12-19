import os, re, subprocess, sys
D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); G = D + '/generalt'
src = open(D + '/DaVinci/ORLES_previz_v7.fcpxml', encoding='utf-8').read().split('\n')
audio_assets = [l for l in src if l.startswith('<asset id="ra')]
audio_clips = [l for l in src if l.startswith('<asset-clip ref="ra')]
def frames(f):
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
    return int(round(d * 24))
CLIPS = [('S0', G + '/S0_o3pro_1080.mp4', 0, 24), ('S1', G + '/S1_o3pro_1080.mp4', 24, 72), ('S2', G + '/S2_pro3_crash.mp4', 96, 120), ('S3', G + '/S3_pro3_1.mp4', 216, 36), ('S4', G + '/S4_pro3_1_1080.mp4', 252, 60)]
res = ['<format id="r1" name="FFVideoFormat1080p24" frameDuration="1/24s" width="1920" height="1080" colorSpace="1-1-1 (Rec. 709)"/>']
vids = []
for i, (n, f, off, dur) in enumerate(CLIPS):
    if not os.path.exists(f): sys.exit('hiányzik: ' + f)
    tot = frames(f); dur = min(dur, tot)
    res.append(f'<asset id="rv{i}" name="{n}_{os.path.basename(f)}" start="0s" duration="{tot}/24s" hasVideo="1" format="r1"><media-rep kind="original-media" src="file://{f}"/></asset>')
    vids.append(f'<asset-clip ref="rv{i}" lane="1" offset="{off}/24s" start="0s" duration="{dur}/24s" name="{n}" format="r1" tcFormat="NDF"/>')
xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<!DOCTYPE fcpxml>', '<fcpxml version="1.9"><resources>'] + res + audio_assets + ['</resources><library><event name="HELIKOPTER"><project name="ORLES_v8_generalt"><sequence format="r1" duration="312/24s" tcStart="0s" tcFormat="NDF" audioLayout="stereo" audioRate="48k"><spine>',
       '<gap name="Hang" offset="0s" start="0s" duration="312/24s">'] + vids + audio_clips + ['</gap>', '</spine></sequence></project></event></library></fcpxml>']
out = D + '/DaVinci/ORLES_v8_generalt.fcpxml'; open(out, 'w', encoding='utf-8').write('\n'.join(xml)); print('kész', out)
