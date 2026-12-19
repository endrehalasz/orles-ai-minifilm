import os, json, time, base64, urllib.request
KEY=os.environ['FAL_KEY']; D=os.path.expanduser('~/Downloads/Helikopter-minifilm')
b64=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
pr=("Same image as image 1, only the background must change. Keep the helicopter and the smoke exactly as they are in image 1: same position, same size, same banked attitude, same motion-blurred rotor blades, same smoke shape and density. "
"Replace only the background (sky, buildings, trees, street lamp, mist) with the background of image 2: the leafy dark green tree at the left edge, the tall glass skyscrapers in the same places, the curved street lamp at the lower right, the same dense pale teal-grey mist and flat grey sky, the same camera angle. Do not change anything else: no new objects, same film grain, same colours, same lighting on the helicopter.")
t0=time.time()
req=urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit',data=json.dumps({'prompt':pr,'image_urls':[b64(D+'/kulcsok/M5_a.png'),b64(D+'/generalt/S0_utolso_kocka_0-23.png')],'num_images':2,'output_format':'png','aspect_ratio':'16:9'}).encode(),headers={'Authorization':'Key '+KEY,'Content-Type':'application/json'})
r=json.load(urllib.request.urlopen(req,timeout=300))
for k,im in enumerate(r['images']): urllib.request.urlretrieve(im['url'],f'{D}/kulcsok/M6_{"ab"[k]}.png')
print('ok',round(time.time()-t0,1))
