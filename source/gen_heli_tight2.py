import os, json, time, base64, urllib.request, sys
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); DES = D + '/helikopter6/2_oldalnezet.png'
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
pr = ("Image 1 is a toy 3D helicopter that defines the POSE; image 2 is the real helicopter design reference (use image 2 ONLY for the design and parts, never for the pose). "
      "Turn image 1 into a photograph of exactly the helicopter in image 2 (white fuselage, orange belly, orange tail boom with stripe and fin, ducted tail rotor, dark canopy glass, three-blade rotor). "
      "POSE from image 1, exactly: the same direction of the nose, tail boom, belly and rotor tilt, same position and size in the frame; do not rotate, mirror or enlarge it. "
      "PARTS must be anatomically correct and identical to image 2: two skids, one on each side of the belly, each a single straight tube running parallel to the fuselage, front to back, held by two short curved struts each; the skids never cross each other, no X shapes, no extra tubes. The tail rotor is at the top of the fin, the main rotor sits on top of the fuselage on its mast, the rotor blades are not bent. "
      "Plain pale blue-grey background, no smoke, photorealistic, sharp, subtle film grain.")
EX = {'S2_b': ' View from the FRONT and BELOW: nose to the lower right, tail boom rising UP toward the top of the frame, belly toward the camera; not a side view.', 'S1_a': ' Seen from the front and below, level, nose toward the camera, tail boom rising up behind it.',
      'S1_d': ' Side view slightly from the front: the nose points to the RIGHT, the tail boom points to the LEFT and slightly up (do not mirror).'}
for i in sys.argv[1:]:
    t0 = time.time()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr + EX.get(i, ''), 'image_urls': [b64(f'{H}/heli_tight/{i}_tight.png'), b64(DES)], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{H}/heli_tight/{i}_valodi2.png'); print(i, 'ok', round(time.time() - t0, 1), flush=True)
    except Exception as e: print(i, 'hiba', str(e).replace(KEY, '***')[:150], flush=True)
