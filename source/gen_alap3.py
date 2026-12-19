import os, json, time, base64, urllib.request, sys
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.expanduser('~/Downloads/Helikopter-minifilm/alapkepek'); os.makedirs(OUT, exist_ok=True)
STYLE = " Cinematic film still, shot on an ARRI Alexa 35 with anamorphic lenses, cool teal-blue color grade with soft blue backlight and rim light, subtle warm skin highlights, visible 35mm film grain, shallow depth of field, soft atmospheric haze, slight lens halation and bloom, rich realistic textures and micro-detail, natural high dynamic range, moody overcast afternoon light. Not a render, not a 3D model, not an illustration: it must look like a real photograph from a feature film."
LAYOUT = "Use the input image ONLY as a rough layout guide for camera angle, framing and the position of the subject; completely redraw everything else with real-world richness and detail. "
P = {
 'S0': LAYOUT + "A real, busy modern downtown street seen from eye level: shop windows with reflections and signage, real parked cars of different makes and colors, blurred pedestrians in the distance, street trees, traffic signs, overhead tram wires, slightly wet asphalt with reflections, tall glass office towers. In the centre stands a real, attractive, slim 28-year-old woman with long wavy chestnut-brown hair, wearing a tight fitted black mini dress and black heels, posing for a photo: weight on one leg, the other leg stretched far out to the side, hip pushed out, one hand on her hip, the other arm relaxed, head slightly tilted, smiling at the camera. Full body visible." + STYLE,
 'S1': LAYOUT + "Looking up from a real city street between tall glass skyscrapers whose facades reflect clouds and sky, with dense urban detail: balconies, antennas, street lamp on the right, a few leafy branches at the left edge only. EXACTLY ONE small white and orange news helicopter hovers far away in the pale sky near the centre-right, no smoke yet. Nothing else flying." + STYLE,
 'S2': LAYOUT + "Looking up between real glass skyscrapers with cloud reflections. EXACTLY ONE white and orange news helicopter, close, tilted and spinning out of control, thick black smoke pouring only from the helicopter's engine and trailing behind it in a long plume, rotor blades motion-blurred, glints on the metal and canopy glass. No smoke from any building." + STYLE,
 'S3': LAYOUT + "Macro shot of the transparent plastic bean hopper of a professional coffee grinder, almost full of glossy dark roasted coffee beans with oily highlights, fine scratches, scuffs and fingerprints on the clear plastic, beans slightly shifting, blue rim light on the plastic edge and warm highlights on the beans, a blurred modern cafe in the background. Extreme close-up." + STYLE,
 'S4': LAYOUT + "Extreme close-up at the rim level of a white ceramic cup: two thin streams of fresh dark espresso with golden crema pouring from the double spout of a professional chrome espresso machine, tiny splashes and droplets on the rim, light steam, a blurred modern cafe with cool blue ambient light in the background and a warm highlight on the coffee." + STYLE,
}
log = []
P['S2'] = P['S2'].replace('Nothing else.','') .replace('No smoke from any building.', 'The helicopter is large and close, filling about 40 percent of the frame width. Smoke comes from the helicopter ONLY: no smoke, fire or haze rising from any building or from the ground.')
for n, pr in [(k, v) for k, v in P.items() if k in os.environ.get('ONLY', 'S0 S1 S2 S3 S4').split()]:
    t0 = time.time()
    img = 'data:image/png;base64,' + base64.b64encode(open(f'{H}/alap_be/{n}.png', 'rb').read()).decode()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr, 'image_urls': [img], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=240)); u = r['images'][0]['url']
        urllib.request.urlretrieve(u, f"{OUT}/{n}_alapkep_filmes{os.environ.get('SUF','')}.png"); ok = True; err = ''
    except Exception as e:
        ok = False; err = str(e)[:200].replace(KEY, '***')
    log.append({'id': n, 'ok': ok, 'mp': round(time.time() - t0, 1), 'hiba': err}); print(log[-1], flush=True)
json.dump(log, open(H + '/alap_log_filmes' + os.environ.get('SUF', '') + '.json', 'w'), ensure_ascii=False, indent=1)
