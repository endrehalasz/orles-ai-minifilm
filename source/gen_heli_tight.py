import os, json, time, base64, urllib.request, sys
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__))
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
pr = ("This image shows a simple toy 3D helicopter. Turn it into a photograph of a REAL Airbus H125-style light helicopter: glossy white fuselage, orange belly, orange tail boom with orange stripe, dark curved glass canopy, ducted fenestron tail rotor, three-blade main rotor, black skids, panel lines, small lights and antennas. "
      "Keep the EXACT same camera angle, pose and silhouette as the toy: the same direction of the nose, the same direction of the tail boom, the same side of the belly, the same tilt and spin of the rotor blades, the same position and the same size in the frame. Do NOT rotate, flip or re-pose it. Keep the plain pale blue-grey background, no smoke. Photorealistic, sharp, subtle film grain.")
EX = {'S2_b': ' IMPORTANT: this is a view from the FRONT and BELOW: the nose points toward the lower right and slightly toward the camera, the long tail boom rises straight UP and away from the belly toward the top of the frame, with the tail rotor disc at its top; the orange belly faces the camera. It is NOT a side view; do not show the helicopter in profile.', 'S1_a': ' IMPORTANT: seen from the front and below, nose toward the camera, level, tail boom pointing up behind it.'}
for i in sys.argv[1:]:
    t0 = time.time()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr + EX.get(i, ''), 'image_urls': [b64(f'{H}/heli_tight/{i}_tight.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{H}/heli_tight/{i}_valodi.png'); print(i, 'ok', round(time.time() - t0, 1), flush=True)
    except Exception as e: print(i, 'hiba', str(e).replace(KEY, '***')[:150], flush=True)
