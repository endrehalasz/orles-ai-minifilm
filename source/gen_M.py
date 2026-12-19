import os, json, time, base64, urllib.request
KEY=os.environ['FAL_KEY']; D=os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT=D+'/kulcsok'
b64=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
pr=("Image 1 is a layout plan: keep its exact composition, camera angle, the position and size of the small helicopter, its banked and tilted pose (about 38 degrees) and the placement of the black smoke trail streaming down and behind it. "
"Image 2 is the real film frame whose world, atmosphere and look must be used: the same dense pale teal-grey mist, the same flat pale grey sky, the same glass skyscrapers softened by haze, the same leafy tree at the left and curved street lamp at the right, the same film grain and teal-blue grade, and the same real white and orange helicopter (white fuselage, orange band, orange tail boom and fin, black skids, two-blade rotor). "
"Redraw image 1 in the look of image 2 as a real cinematic photograph: the helicopter small and far away, banked sideways, mid-spin, with the rotor blades smeared by motion blur and a thick dark grey and black smoke trail rolling out of the engine in cauliflower-like billows, streaming down and behind the helicopter and curling slightly. The smoke is medium sized, clearly bigger than a thin wisp, much smaller than a huge mass. Keep the mist heavy over everything. No blue sky, no sun, no cartoon, no clean CG, heavy 35mm film grain.")
t0=time.time()
req=urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit',data=json.dumps({'prompt':pr,'image_urls':[b64(D+'/generalt/previz_t4.png'),b64(D+'/generalt/S0_utolso_kocka_0-23.png')],'num_images':2,'output_format':'png','aspect_ratio':'16:9'}).encode(),headers={'Authorization':'Key '+KEY,'Content-Type':'application/json'})
r=json.load(urllib.request.urlopen(req,timeout=300))
for k,im in enumerate(r['images']): urllib.request.urlretrieve(im['url'],f'{OUT}/M_{"ab"[k]}.png')
print('ok',round(time.time()-t0,1))
