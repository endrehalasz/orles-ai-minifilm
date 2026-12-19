import os, json, time, base64, urllib.request
KEY=os.environ['FAL_KEY']; D=os.path.expanduser('~/Downloads/Helikopter-minifilm'); H=D+'/helikopter6'
b64=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
pr=("Image 1 is the film frame to edit. KEEP its whole world exactly as it is: same camera angle, same heavy pale teal-grey mist, same leafy tree at the left edge, same street lamp at the right, same glass towers, same film grain and colours. Only change the helicopter and add smoke. "
"The small helicopter in the centre of image 1 becomes about 2.5 times larger and sits slightly right of centre. It is the real helicopter shown in images 3, 4 and 5 (Airbus H125 style: chunky white cabin, curved windshield, orange stripe, stout tapered white tail boom with orange tail fin, black skids with cross tubes, thick rotor mast, two long rotor blades). "
"Its attitude is exactly the one in image 2, the layout plan: strongly banked about 38 degrees, tilted, seen from below, nose pointing to the lower right, tail boom rising to the upper left, spinning fast so the rotor blades are smeared by motion blur. "
"Smoke: dark grey and black rolling cauliflower billows pouring from the engine cowling on the roof behind the rotor mast, medium sized, streaming up and behind it, partly veiled by the mist. Photographic, heavy 35mm film grain, cool teal grade, no cartoon, no toy, no clean CG.")
t0=time.time()
req=urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit',data=json.dumps({'prompt':pr,'image_urls':[b64(D+'/generalt/S0_utolso_kocka_0-23.png'),b64(D+'/generalt/previz_t4.png'),b64(H+'/1_elol_harmad.png'),b64(H+'/4_alulrol.png'),b64(H+'/3_hatul_harmad.png')],'num_images':2,'output_format':'png','aspect_ratio':'16:9'}).encode(),headers={'Authorization':'Key '+KEY,'Content-Type':'application/json'})
r=json.load(urllib.request.urlopen(req,timeout=300))
for k,im in enumerate(r['images']): urllib.request.urlretrieve(im['url'],f'{D}/kulcsok/M5_{"ab"[k]}.png')
print('ok',round(time.time()-t0,1))
