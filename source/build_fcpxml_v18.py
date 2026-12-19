import os, urllib.parse
D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); V = D + '/generalt/ORLES_v13_csak_kep.mp4'
src = open(D + '/DaVinci/ORLES_previz_v7.fcpxml', encoding='utf-8').read().split('\n')
audio_assets = [l for l in src if l.startswith('<asset id="ra')]
audio_clips = [l for l in src if l.startswith('<asset-clip ref="ra')]
new = [('R14', 'R14 korai rotor, halkan indul és erősödik', 'R14_korai_rotor_elo.wav'), ('R15', 'R15 korai motor-kattogás (a gyulladás előtt)', 'R15_korai_motor_kattogas.wav'), ('R16', 'R16 gyulladás: kis motorrobbanás', 'R16_gyulladas_robbanas.wav')]
for i, (n, name, f) in enumerate(new):
    p = urllib.parse.quote(D + '/DaVinci/hang_savok_v5/' + f)
    audio_assets.append(f'<asset id="rb{i}" name="{n}" start="0s" duration="312/24s" hasAudio="1" audioSources="1" audioChannels="2" audioRate="48000"><media-rep kind="original-media" src="file://{p}"/></asset>')
    audio_clips.append(f'<asset-clip ref="rb{i}" lane="-{len(audio_clips)+1}" offset="0s" start="0s" duration="312/24s" name="{name}" audioRole="dialogue.{n}"/>')
xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<!DOCTYPE fcpxml>', '<fcpxml version="1.9"><resources>',
 '<format id="r1" name="FFVideoFormat1080p24" frameDuration="1/24s" width="1920" height="1080" colorSpace="1-1-1 (Rec. 709)"/>',
 f'<asset id="rv0" name="ORLES_v13_csak_kep" start="0s" duration="312/24s" hasVideo="1" format="r1"><media-rep kind="original-media" src="file://{urllib.parse.quote(V)}"/></asset>'] + audio_assets + [
 '</resources><library><event name="HELIKOPTER"><project name="ORLES_v18_rotor_folyamatos"><sequence format="r1" duration="312/24s" tcStart="0s" tcFormat="NDF" audioLayout="stereo" audioRate="48k"><spine>',
 '<gap name="Hang" offset="0s" start="0s" duration="312/24s">', '<asset-clip ref="rv0" lane="1" offset="0s" start="0s" duration="312/24s" name="ORLES_v13 kép" format="r1" tcFormat="NDF"/>'] + audio_clips + ['</gap>', '</spine></sequence></project></event></library></fcpxml>']
out = D + '/DaVinci/ORLES_v18_rotor_folyamatos.fcpxml'; open(out, 'w', encoding='utf-8').write('\n'.join(xml)); print('done', len(audio_clips), out)
