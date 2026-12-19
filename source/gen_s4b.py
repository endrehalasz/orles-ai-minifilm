import os, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
pr = ("Image 1 is the final frame of a film: an extreme close-up of a white cup being filled with espresso from two thin streams, camera at the cup's rim, a coffee machine behind it. Keep image 1 EXACTLY as it is (cup, both streams, crema, steam, machine, framing, colors, film grain, background bokeh) and change only the blurred background: "
      "about one metre behind the coffee machine, at table height, a slim woman stands close to the machine, seen ONLY from her waist to her hips (no head, no shoulders, no chest, no legs below the hips in frame): a tight fitted black dress hugging her waist and hips, her bare forearms hanging relaxed at her sides, a neutral relaxed standing posture, NOT posing, no hand on hip. "
      "She is placed on the right side of the frame behind the machine's right nozzle area, NOT centred, partly hidden by the machine. She is completely OUT OF FOCUS: only a soft, creamy, heavily blurred dark shape with the black dress and skin-tone arms, in the same shallow depth of field as the rest of the background, with no sharp edges and no readable details. "
      "She must not distract from the cup and the coffee streams. Cinematic film still, cool teal-blue grade, visible 35mm film grain.")
t = time.time()
req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr, 'image_urls': [b64(OUT + '/1080/S4_b.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], OUT + '/S4_b_kulcs_v3.png'); print('ok', round(time.time() - t, 1))
