import os, json, time, base64, urllib.request
KEY=os.environ['FAL_KEY']; D=os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT=D+'/kulcsok'; H=D+'/helikopter6'
b64=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
pr=("Image 1 is a crop of a film frame in heavy pale teal-grey mist with a toy-like helicopter banked sideways mid-spin and a smoke cloud above it. Redraw ONLY the helicopter and its smoke as real: keep the crop's framing, the misty background tones at all edges, and the helicopter's exact position, size and banked attitude (nose to the lower right, seen from below at an angle, about 38 degrees of bank, tail boom pointing to the left; the old toy tail boom with the round tail disc must disappear completely). "
"The helicopter must be the real one from images 2, 3 and 4 (Airbus H125 style: chunky white cabin, large curved windshield, orange stripe along the fuselage, stout tapered white tail boom ending in an orange tail fin with a tail rotor, black skids with cross tubes, thick rotor mast and rotor head, two long main rotor blades smeared by motion blur because it spins fast). "
"The smoke: dark grey and black rolling cauliflower billows pouring from the engine cowling on the roof behind the rotor mast, medium sized, streaming up and behind. Do not change the mist at the crop edges. Photographic, heavy 35mm film grain, cool teal grade, no cartoon, no toy, no clean CG.")
t0=time.time()
req=urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit',data=json.dumps({'prompt':pr,'image_urls':[b64(D+'/generalt/M_crop2.png'),b64(H+'/1_elol_harmad.png'),b64(H+'/4_alulrol.png'),b64(H+'/3_hatul_harmad.png')],'num_images':2,'output_format':'png','aspect_ratio':'4:3'}).encode(),headers={'Authorization':'Key '+KEY,'Content-Type':'application/json'})
r=json.load(urllib.request.urlopen(req,timeout=300))
for k,im in enumerate(r['images']): urllib.request.urlretrieve(im['url'],f'{D}/generalt/M4_crop_{"ab"[k]}.png')
print('ok',round(time.time()-t0,1))
