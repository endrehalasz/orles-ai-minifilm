import os
D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); F = D + '/ORLES_v10_rotor_szin.mp4'
xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE fcpxml>
<fcpxml version="1.9"><resources>
<format id="r1" name="FFVideoFormat1080p24" frameDuration="1/24s" width="1920" height="1080" colorSpace="1-1-1 (Rec. 709)"/>
<asset id="rv0" name="ORLES_v10_rotor_szin" start="0s" duration="312/24s" hasVideo="1" hasAudio="1" format="r1" audioSources="1" audioChannels="2" audioRate="48000"><media-rep kind="original-media" src="file://{F}"/></asset>
</resources><library><event name="HELIKOPTER"><project name="ORLES_v14_rotor"><sequence format="r1" duration="312/24s" tcStart="0s" tcFormat="NDF" audioLayout="stereo" audioRate="48k"><spine>
<asset-clip ref="rv0" offset="0s" start="0s" duration="312/24s" name="ORLES_v10" format="r1" tcFormat="NDF" audioRole="dialogue"/>
</spine></sequence></project></event></library></fcpxml>'''
out = D + '/DaVinci/ORLES_v14_rotor.fcpxml'; open(out, 'w', encoding='utf-8').write(xml); print('done', out)
