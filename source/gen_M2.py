import os, json, time, base64, urllib.request
KEY=os.environ['FAL_KEY']; D=os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT=D+'/kulcsok'; H=D+'/helikopter6'
b64=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
pr=("Image 1 is the film frame to edit: keep EVERYTHING in it exactly: the camera angle, the heavy pale teal-grey mist, the tree, the street lamp, the glass towers, the film grain, the helicopter's position, size and its banked, tilted attitude (about 38 degrees, nose pointing to the lower right, seen from below at an angle), and the smoke trail streaming out behind and above it. "
"ONLY replace the toy-like helicopter itself with the real helicopter shown in images 2, 3 and 4 (a real Airbus H125 style light helicopter: chunky white cabin with large curved windshield, orange stripe along the fuselage, a stout tapered white tail boom ending in an orange tail fin with a small tail rotor, black skid landing gear with cross tubes, a thick rotor mast with a real rotor head and two long main rotor blades). Draw it in exactly the same attitude and place as the helicopter in image 1, with the main rotor blades smeared by motion blur because it is spinning fast. "
"The smoke: dark grey and black, rolling cauliflower-like billows pouring from the engine cowling on the roof behind the rotor mast, medium sized, streaming back and curling, partly lit by diffuse mist light. Realistic photographic detail, heavy 35mm film grain, no cartoon, no toy, no clean CG.")
t0=time.time()
req=urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit',data=json.dumps({'prompt':pr,'image_urls':[b64(OUT+'/M_a.png'),b64(H+'/1_elol_harmad.png'),b64(H+'/4_alulrol.png'),b64(H+'/3_hatul_harmad.png')],'num_images':2,'output_format':'png','aspect_ratio':'16:9'}).encode(),headers={'Authorization':'Key '+KEY,'Content-Type':'application/json'})
r=json.load(urllib.request.urlopen(req,timeout=300))
for k,im in enumerate(r['images']): urllib.request.urlretrieve(im['url'],f'{OUT}/M2_{"ab"[k]}.png')
print('ok',round(time.time()-t0,1))
