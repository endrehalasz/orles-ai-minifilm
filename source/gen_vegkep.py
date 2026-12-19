import os, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
pr = ("Image 1 is the final frame of a shot: an EXTREME close-up of the white and orange helicopter's fuselage as it tumbles, filling the frame. Image 2 is the misty city street air of the film for the tone. "
      "Keep image 1's composition, the helicopter fuselage with the orange band, the window, the engine cowling, the skid tubes and the camera angle exactly. Change only the atmosphere: add the same soft mist as in a foggy city: a pale teal-grey haze that lifts the blacks and softens the distant glass skyscrapers behind, and make the black-grey engine smoke MUCH larger, thicker and denser: a huge billowing turbulent smoke mass pouring from the engine across the whole upper left and top of the frame and partly in front of the buildings, with real volumetric depth, soft translucent edges, lit by diffuse misty daylight. "
      "Cinematic film still, cool teal-blue grade, heavy visible 35mm film grain, shallow depth of field, gritty realistic detail, not clean CG, a real photograph from a movie.")
t0 = time.time()
req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr, 'image_urls': [b64(OUT + '/jovahagyasra/S2_d.png'), b64(D + '/generalt/S0_utolso_kocka_0-23.png')], 'num_images': 2, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
r = json.load(urllib.request.urlopen(req, timeout=300))
for k, im in enumerate(r['images']): urllib.request.urlretrieve(im['url'], f'{OUT}/S2_d_ko_{"ab"[k]}.png')
print('ok', round(time.time() - t0, 1))
