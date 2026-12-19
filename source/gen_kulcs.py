import os, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'; os.makedirs(OUT, exist_ok=True)
STYLE = " Cinematic film still, ARRI Alexa 35, anamorphic lenses, cool teal-blue grade with soft blue backlight, visible 35mm film grain, shallow depth of field, atmospheric haze, slight halation, rich realistic micro-detail. It must look like a real photograph from a feature film, not a render or illustration."
HEAD = "Image 1 is a rough 3D layout guide (camera angle, framing, position and pose of the subject). Image 2 is the approved reference frame of the SAME shot: reproduce its exact look, subject appearance, colors, materials, location, lighting and film grade. Redraw image 1's framing and subject state as a real cinematic photograph with rich detail. The state of this frame: "
A = D + '/alapkepek/'
J = [
 ('S0_b', 'S0_alapkep_filmes.png', "the smartphone camera is jerking upward fast: strong vertical motion blur, the woman's head and shoulders at the very bottom edge of the frame leaving the shot, blurred street buildings, a small white-and-orange news helicopter just appearing in the upper sky."),
 ('S0_c', 'S0_alapkep_filmes.png', "the camera has steadied pointing up at the sky: exactly one small white-and-orange news helicopter centred in the pale sky between glass towers, a leafy real tree canopy at the left edge, a street lamp at the right. No woman."),
 ('S1_b', 'S1_alapkep_filmes.png', "exactly one white-and-orange news helicopter far away, still hovering but just starting to tilt, a first thin wisp of dark smoke from its engine. Real leafy tree at the left edge, real glass skyscrapers."),
 ('S1_c', 'S1_alapkep_filmes.png', "the white-and-orange helicopter has lost its balance: tilted sideways and spinning, a clear dark smoke trail from its engine, slightly closer. Real leafy tree at the left, real glass skyscrapers."),
 ('S1_d', 'S1_alapkep_filmes.png', "the white-and-orange helicopter is tilted heavily and spinning, thick dark smoke trailing behind it, closer to the camera. Real leafy tree at the left, real glass skyscrapers."),
 ('S2_b', 'S2_alapkep_filmes_b.png', "the white-and-orange helicopter is large and close, tilted nearly horizontal and spinning, thick black smoke from the helicopter only, rotor blades motion-blurred. No smoke from buildings."),
 ('S2_c', 'S2_alapkep_filmes_b.png', "the helicopter is even closer, spinning faster, filling a third of the frame, a long black smoke plume behind it, motion blur on the rotor, glints on the canopy glass."),
 ('S2_d', 'S2_alapkep_filmes_b.png', "extreme close-up: the helicopter's orange-and-white body and canopy fill most of the frame, tumbling toward the camera, rotor blade streaking past, black smoke streaks, glass facades behind, very dramatic."),
 ('S3_b', 'S3_alapkep_filmes_kozel.png', "extreme close-up of glossy dark roasted coffee beans filling the frame behind the clear plastic wall of the grinder's bean hopper, the hopper's right edge at the right side, beans slightly shifted and vibrating, fine scratches on the plastic, blurred cafe behind."),
 ('S4_b', 'S4_alapkep_filmes.png', "the cup is now filled with fresh espresso with golden crema near the rim, two thin streams still pouring from the chrome double spout, droplets on the rim, light steam; the camera at the rim level."),
]
LAY = {'S3_b': H + '/kulcs_be/S3_b.png', 'S4_b': H + '/kulcs_be/S4_b.png'}
def b64(f): return 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
log = []
for i, ref, mom in J:
    t0 = time.time(); lay = LAY.get(i, f'{H}/kulcs_be/{i}.png')
    body = {'prompt': HEAD + mom + STYLE, 'image_urls': [b64(lay), b64(A + ref)], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps(body).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{OUT}/{i}_kulcs.png'); ok = True; err = ''
    except Exception as e:
        ok = False; err = str(e).replace(KEY, '***')[:200]
    log.append({'id': i, 'ok': ok, 'mp': round(time.time() - t0, 1), 'hiba': err}); print(log[-1], flush=True)
json.dump(log, open(H + '/kulcs_log.json', 'w'), ensure_ascii=False, indent=1)
