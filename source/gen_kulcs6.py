import os, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'; HV = D + '/helikopter6/'
STYLE = " Style: cinematic film still, ARRI Alexa 35, anamorphic lenses, cool teal-blue grade with soft blue backlight, visible 35mm film grain, shallow depth of field, atmospheric haze, slight halation, rich realistic micro-detail; a real photograph from a feature film, not a render or illustration."
HEAD = ("Image 1 is the 3D previz of this shot. Turn image 1 into a real photograph while keeping ALL geometry identical to image 1: every building edge and position, the lamp and the tree, and above all the helicopter's exact position in the frame, size, orientation, bank and pitch angle, the direction of its nose and tail boom and rotor, and the direction and volume of the smoke. "
        "Images 2 to 4 show the REAL helicopter (white fuselage, orange belly and orange tail, dark glass canopy, ducted tail rotor, detailed rotor head): the helicopter in the photograph must be exactly this real aircraft with all its real detail, seen from the angle that image 1 shows. "
        "SMOKE: the dark mass in image 1 is the smoke; draw it as REAL smoke from a failing engine: dense black-grey billowing smoke with natural turbulence and volumetric depth, soft translucent wisps at its edges, lit by daylight, streaming from the engine along the flight path; it looks like real footage, never like a 3D object, ball or sphere. "
        "Replace only the surfaces and details with real ones: real glass facades with reflections, real leaves, real metal, real light. No smoke or fire on buildings. Rotor blades with natural motion blur. This frame: ")
def where(sh, t, w):
    d = json.load(open(f'{H}/render/{sh}_tervrajz.json')); k = min(d['kepkockak'], key=lambda x: abs(x['t'] - t)); x, y = k['heli_screen_xy']
    return f" The helicopter is centred at about {round(x*100)}% from the left and {round(y*100)}% from the top, its main rotor span is about {w}% of the frame width (never smaller than in the earlier frames of this shot)."
J = [
 ('S0_c', 'kulcs_be/S0_c.png', "Camera steadied pointing up at the sky between glass towers, a leafy tree canopy at the left edge, a street lamp at the right; the helicopter hovers far away, level, nose toward the camera. No smoke, no woman." + where('S0', 0.92, 6)),
 ('S1_a', 'alap_be/S1.png', "the helicopter hovers far away, perfectly level, nose toward the camera, centred; NO smoke at all." + where('S1', 0.0, 6)),
 ('S1_b', 'kulcs_be/S1_b.png', "the helicopter hovers far away, centred, just starting to tilt; the very first thin wisp of grey smoke from the engine (smoke level 1 of 5, short)." + where('S1', 1.2, 6)),
 ('S1_c', 'kulcs_be/S1_c.png', "the helicopter is seen from the side, nose pointing right and slightly down, tail boom up-left, banked about 20 degrees; a clear dark smoke trail behind it (smoke level 2 of 5, more than the previous frame)." + where('S1', 2.4, 7)),
 ('S1_d', 'kulcs_be/S1_d.png', "the helicopter is seen from the front and below, pitched strongly nose-down toward the lower left, banked; a larger dark smoke mass rising above and behind it (smoke level 3 of 5, more than the previous frame)." + where('S1', 3.3, 8)),
 ('S2_a', 'alap_be/S2.png', "the helicopter is seen from the front and below, nose pointing to the lower right toward the camera, tail boom up to the upper left, banked and spinning; a big thick black smoke mass above and behind it (smoke level 4 of 5)." + where('S2', 3.0, 12)),
 ('S2_b', 'kulcs_be/S2_b.png', "seen from below: nose pointing to the lower right, tail boom pointing up to the upper left at about 60 degrees, orange belly visible, spinning; thick black smoke behind it at the upper left (smoke level 4 of 5, at least as much as the previous frame)." + where('S2', 4.5, 13)),
 ('S2_c', 'kulcs_be/S2_c.png', "seen from directly below and large: the orange belly faces the camera, the tail boom points to the upper right, the rotor blades tilted and crossing the frame diagonally; the thickest, largest black smoke behind it at the upper left (smoke level 5 of 5)." + where('S2', 6.0, 17)),
]
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
def run(i, imgs, prompt, suf):
    t0 = time.time()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': prompt, 'image_urls': imgs, 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{OUT}/{i}_kulcs_{suf}.png'); ok = True; err = ''
    except Exception as e:
        ok = False; err = str(e).replace(KEY, '***')[:200]
    print({'id': i, 'ok': ok, 'mp': round(time.time() - t0, 1), 'hiba': err}, flush=True)
heli = [b64(HV + '1_elol_harmad.png'), b64(HV + '2_oldalnezet.png'), b64(HV + '4_alulrol.png')]
for i, lay, mom in J: run(i, [b64(f'{H}/{lay}')] + heli, HEAD + mom + STYLE, 'v6')
# S4_b: fókuszon kívüli nő a háttérben, ugyanabban a ruhában
run('S4_b', [b64(OUT + '/1080/S4_b.png'), b64(D + '/alapkepek/S0_alapkep_filmes.png')],
    "Image 1 is the final frame of the film: an extreme close-up of a white cup being filled with espresso from two thin streams, camera at the cup's rim. Keep image 1 EXACTLY as it is (cup, streams, crema, steam, machine, framing, colors, film grain) and add ONE thing: far behind the cup, in the background and completely OUT OF FOCUS (a soft creamy bokeh blur), the figure of a slim woman is visible from mid-thigh up to about chest height (her head is out of frame), wearing the same tight fitted black mini dress as the woman in image 2, standing relaxed with one hand on her hip, a few meters behind the machine. She is only a soft blurred silhouette-like shape with the dress's black colour and her bare arms; no face visible. She must not distract from the cup." + STYLE, 'v2')
