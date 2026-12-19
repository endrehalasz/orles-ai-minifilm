import os, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'
STYLE = " Style: cinematic film still, ARRI Alexa 35, anamorphic lenses, cool teal-blue grade with soft blue backlight, visible 35mm film grain, shallow depth of field, atmospheric haze, slight halation, rich realistic micro-detail; a real photograph from a feature film, not a render or illustration."
HEAD = ("Image 1 is the 3D previz of this shot. Turn image 1 into a real photograph while keeping ALL geometry identical to image 1: every building edge and the position of every building, the lamp and the tree, "
        "and above all the helicopter's exact position in the frame, size, orientation, bank and pitch angle, the direction of its nose and tail boom and rotor, and the direction and volume of the smoke (the dark mass in image 1 is the smoke: draw it as realistic billowing black smoke in the same place, same direction and similar size, with real volumetric texture, never a ball). "
        "Image 2 is the helicopter character sheet: the helicopter must look exactly like it (white fuselage, one orange stripe on the belly and tail boom, dark rounded canopy, skids), seen from the angle that image 1 shows. "
        "Replace only the surfaces and details with real ones: real glass facades with reflections and windows, real leaves, real metal, real light. Do not add any smoke or fire to buildings. Rotor blades with soft natural motion blur, no concentric rings. This frame: ")
J = [
 ('S1_c', 'kulcs_be/S1_c.png', "the helicopter is seen from the side, nose pointing right and slightly down, tail boom pointing up-left, banked about 20 degrees; a thin dark smoke trail from behind it (smoke level 2 of 5)."),
 ('S1_d', 'kulcs_be/S1_d.png', "the helicopter is seen from the front and below, pitched strongly nose-down toward the lower left, banked; a thicker dark smoke mass rising above and behind it (smoke level 3 of 5, thicker than the previous frame)."),
 ('S2_a', 'alap_be/S2.png', "the helicopter is seen from the front and below, tail boom pointing up to the upper right, banked and spinning; a big thick black smoke mass above and behind it (smoke level 4 of 5)."),
 ('S2_b', 'kulcs_be/S2_b.png', "the helicopter is seen from below: nose pointing to the lower right, tail boom pointing up to the upper left at about 60 degrees, orange belly visible, spinning; thick black smoke behind it at the upper left (smoke level 4 of 5)."),
 ('S2_c', 'kulcs_be/S2_c.png', "the helicopter is seen from directly below and is large: the orange belly faces the camera, the tail boom points to the upper right, the main rotor blades are tilted and cross the frame diagonally; thick black smoke behind it at the upper left (smoke level 5 of 5)."),
]
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
log = []
for i, lay, mom in J:
    t0 = time.time()
    body = {'prompt': HEAD + mom + STYLE, 'image_urls': [b64(f'{H}/{lay}'), b64(D + '/kulcsok/helikopter_karakterlap.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps(body).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{OUT}/{i}_kulcs_v4.png'); ok = True; err = ''
    except Exception as e:
        ok = False; err = str(e).replace(KEY, '***')[:200]
    log.append({'id': i, 'ok': ok, 'mp': round(time.time() - t0, 1), 'hiba': err}); print(log[-1], flush=True)
json.dump(log, open(H + '/kulcs_log_v4.json', 'w'), ensure_ascii=False, indent=1)
