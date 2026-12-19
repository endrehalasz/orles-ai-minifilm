import os, json, time, base64, urllib.request
KEY=os.environ['FAL_KEY']; D=os.path.expanduser('~/Downloads/Helikopter-minifilm')
b64=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
pr=("Edit image 1 and change only one thing: replace the tiny far-away helicopter in the centre of image 1 with the large helicopter and its smoke from image 2. "
"Image 1 stays exactly as it is everywhere else: the big dark green tree filling the left edge, the tall glass towers with lit windows, the curved street lamp at the lower right, the dense pale teal-grey mist, the grey sky, the same camera angle and framing. "
"Copy the helicopter from image 2 exactly: the same real orange and white helicopter, the same banked attitude (nose to the lower right, tail fin up at the upper left), the same motion-blurred rotor blades, the same black smoke trail streaming out behind it; place it in the centre-right of the frame at the same size as in image 2. Remove the tiny old helicopter completely. No other change at all.")
t0=time.time()
req=urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit',data=json.dumps({'prompt':pr,'image_urls':[b64(D+'/generalt/S0_utolso_kocka_0-23.png'),b64(D+'/kulcsok/M5_a.png')],'num_images':2,'output_format':'png','aspect_ratio':'16:9'}).encode(),headers={'Authorization':'Key '+KEY,'Content-Type':'application/json'})
r=json.load(urllib.request.urlopen(req,timeout=300))
for k,im in enumerate(r['images']): urllib.request.urlretrieve(im['url'],f'{D}/kulcsok/M7_{"ab"[k]}.png')
print('ok',round(time.time()-t0,1))
