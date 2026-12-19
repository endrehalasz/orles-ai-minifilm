import os, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'
def pos(sh, t):
    d = json.load(open(f'{H}/render/{sh}_tervrajz.json')); k = min(d['kepkockak'], key=lambda x: abs(x['t'] - t)); return k['heli_screen_xy']
STYLE = " Cinematic film still, ARRI Alexa 35, anamorphic lenses, cool teal-blue grade with soft blue backlight, visible 35mm film grain, shallow depth of field, atmospheric haze, slight halation, rich realistic micro-detail. It must look like a real photograph from a feature film, not a render or illustration."
HEAD = ("Image 1 is the 3D previz layout: the production MUST match it exactly: same camera angle and framing, same buildings, same position, orientation, tilt and size of the helicopter. "
        "Image 2 is the approved reference frame of this shot for the environment look, light and film grade. Image 3 is the helicopter character sheet: the helicopter must look EXACTLY like it (white fuselage, one orange stripe on the belly and tail boom, dark rounded canopy, skids), never red, never dark, never a different model. "
        "Redraw image 1 as a real cinematic photograph. ")
NOTE = " Ignore any dark round blob in image 1: it is NOT part of the scene; draw the smoke as a real thin elongated plume streaming behind the helicopter, never a ball. No smoke or fire from any building. Rotor blades with soft natural motion blur, no concentric rings."
def where(sh, t, w): x, y = pos(sh, t); return f" The helicopter is centred at about {round(x*100)}% from the left and {round(y*100)}% from the top, and its rotor span is about {w}% of the frame width (it must never be smaller than in the earlier frames of this shot)."
J = [
 ('S0_c', 'S0_alapkep_filmes.png', 'kulcs_be/S0_c.png', "Camera steadied, pointing up at the sky between glass towers, a leafy tree canopy at the left edge, a street lamp at the right. No smoke, no woman." + where('S0', 0.92, 6)),
 ('S1_a', 'S1_alapkep_filmes.png', 'alap_be/S1.png', "The helicopter hovers far away, perfectly level, no smoke yet." + where('S1', 0.0, 6) + NOTE),
 ('S1_b', 'S1_alapkep_filmes.png', 'kulcs_be/S1_b.png', "The helicopter has just started to tilt; the very first, barely visible thin wisp of grey smoke from the engine (smoke level 1 of 5)." + where('S1', 1.2, 6) + NOTE),
 ('S1_c', 'S1_alapkep_filmes.png', 'kulcs_be/S1_c.png', "The helicopter has lost its balance: tilted sideways and starting to spin; a clear grey-black smoke trail behind it (smoke level 2 of 5, thicker than the previous frame)." + where('S1', 2.4, 7) + NOTE),
 ('S1_d', 'S1_alapkep_filmes.png', 'kulcs_be/S1_d.png', "The helicopter is tilted heavily and spinning; a long, darker and thicker black smoke trail behind it (smoke level 3 of 5, thicker than the previous frame)." + where('S1', 3.3, 8) + NOTE),
 ('S2_a', 'S2_alapkep_filmes_b.png', 'alap_be/S2.png', "The helicopter is tilted and spinning, thick black smoke streaming from the engine (smoke level 4 of 5, thicker than any frame of the previous shot)." + where('S2', 3.0, 12) + NOTE),
 ('S2_b', 'S2_alapkep_filmes_b.png', 'kulcs_be/S2_b.png', "The helicopter is tilted nearly horizontal and spinning faster, very thick black smoke plume (smoke level 4 of 5, at least as thick as the previous frame)." + where('S2', 4.5, 13) + NOTE),
 ('S2_c', 'S2_alapkep_filmes_b.png', 'kulcs_be/S2_c.png', "The helicopter is closer and spinning fast, the thickest and longest black smoke plume (smoke level 5 of 5)." + where('S2', 6.0, 17) + NOTE),
]
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
log = []
for i, ref, lay, mom in J:
    t0 = time.time()
    body = {'prompt': HEAD + mom + STYLE, 'image_urls': [b64(f'{H}/{lay}'), b64(f'{D}/alapkepek/{ref}'), b64(D + '/kulcsok/helikopter_karakterlap.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps(body).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{OUT}/{i}_kulcs_v3.png'); ok = True; err = ''
    except Exception as e:
        ok = False; err = str(e).replace(KEY, '***')[:200]
    log.append({'id': i, 'ok': ok, 'mp': round(time.time() - t0, 1), 'hiba': err}); print(log[-1], flush=True)
json.dump(log, open(H + '/kulcs_log_v3.json', 'w'), ensure_ascii=False, indent=1)
