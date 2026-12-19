import os, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'
STYLE = " Style: cinematic film still, ARRI Alexa 35, anamorphic lenses, cool teal-blue grade with soft blue backlight, visible 35mm film grain, shallow depth of field, atmospheric haze, slight halation, rich realistic micro-detail; a real photograph from a feature film, not a render or illustration."
HEAD = ("Image 1 is the 3D previz of this shot. Turn image 1 into a real photograph while keeping ALL geometry identical to image 1: every building edge and the position of every building, the lamp and the tree, "
        "and above all the helicopter's exact position in the frame, size, orientation, bank and pitch angle, the direction of its nose and tail boom and rotor, and the direction and volume of the smoke (the dark mass in image 1 is the smoke: draw it as realistic billowing black smoke in the same place, same direction and similar size, with real volumetric texture, never a ball). "
        "Image 2 is the helicopter character sheet: the helicopter must look exactly like it (white fuselage, one orange stripe on the belly and tail boom, dark rounded canopy, skids), seen from the angle that image 1 shows. "
        "Replace only the surfaces and details with real ones: real glass facades with reflections and windows, real leaves, real metal, real light. Do not add any smoke or fire to buildings. Rotor blades with soft natural motion blur, no concentric rings. This frame: ")
J = [
 ('S1_a', 'alap_be/S1.png', "the helicopter hovers far away, perfectly level, nose toward the camera, centred in the frame; NO smoke at all."),
 ('S1_b', 'kulcs_be/S1_b.png', "the helicopter hovers far away, centred, just starting to tilt; the very first barely visible thin wisp of grey smoke from the engine (smoke level 1 of 5)."),
 ('S2_a', 'alap_be/S2.png', "the helicopter is seen from the front and below, nose pointing to the lower right toward the camera, tail boom pointing up to the upper left, banked and spinning; a big thick black smoke mass above and behind it (smoke level 4 of 5)."),
]
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
log = []
for i, lay, mom in J:
    t0 = time.time()
    body = {'prompt': HEAD + mom + STYLE, 'image_urls': [b64(f'{H}/{lay}'), b64(D + '/kulcsok/helikopter_karakterlap.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps(body).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{OUT}/{i}_kulcs_v5.png'); ok = True; err = ''
    except Exception as e:
        ok = False; err = str(e).replace(KEY, '***')[:200]
    log.append({'id': i, 'ok': ok, 'mp': round(time.time() - t0, 1), 'hiba': err}); print(log[-1], flush=True)
json.dump(log, open(H + '/kulcs_log_v5.json', 'w'), ensure_ascii=False, indent=1)
