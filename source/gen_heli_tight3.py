import os, json, time, base64, urllib.request, sys
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); DES = D + '/helikopter6/2_oldalnezet.png'
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
pr = ("This image shows a simple toy 3D helicopter. Turn it into a photograph of a REAL Airbus H125-style light helicopter: glossy white fuselage, orange belly, orange tail boom with orange stripe and fin, dark curved glass canopy, ducted fenestron tail rotor at the top of the fin, three-blade main rotor on its mast, panel lines, small lights. "
      "Keep the EXACT same camera angle, pose and silhouette as the toy: the same direction of the nose, tail boom and belly, the same rotor tilt, the same position and size in the frame. Do NOT rotate, flip or re-pose it. "
      "PARTS must be anatomically correct: exactly two black skids, one on each side of the belly, each one a single straight tube parallel to the fuselage held by two short struts; the skids NEVER cross each other, no X shapes, no extra tubes. Rotor blades straight. "
      "Plain pale blue-grey background, no smoke, photorealistic, sharp, subtle film grain.")
EX = {'S2_b': ' View from the FRONT and BELOW: nose to the lower right, tail boom rising UP toward the top of the frame, belly toward the camera; not a side view.', 'S1_a': ' Seen from the front and below, level, nose toward the camera, tail boom rising up behind it.',
      'S1_d': ' Side view slightly from the front: the nose points to the RIGHT, the tail boom points to the LEFT and slightly up (do not mirror).'}
for i in sys.argv[1:]:
    t0 = time.time()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr + EX.get(i, ''), 'image_urls': [b64(f'{H}/heli_tight/{i}_tight.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{H}/heli_tight/{i}_valodi3.png'); print(i, 'ok', round(time.time() - t0, 1), flush=True)
    except Exception as e: print(i, 'hiba', str(e).replace(KEY, '***')[:150], flush=True)
