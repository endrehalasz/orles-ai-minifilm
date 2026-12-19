import os, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); os.makedirs(D + '/kulcsok', exist_ok=True)
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
pr = ("Character reference sheet of THIS exact helicopter (image 1): same white fuselage with a single orange stripe along the belly and tail boom, same rounded dark glass canopy, same skids, same two-blade main rotor and small tail rotor. "
      "Show it in three views side by side on a neutral light-grey studio backdrop: front three-quarter view from below, side view, and a view from below and behind. Photorealistic, sharp, even soft light, true-to-life proportions and materials, no smoke, no text, no logos. Cinematic film still quality with subtle 35mm grain.")
t = time.time()
req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr, 'image_urls': [b64(D + '/kulcsok/1080/S2_d.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], D + '/kulcsok/helikopter_karakterlap.png'); print('ok', round(time.time() - t, 1))
