import os, json, time, base64, urllib.request, sys
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.expanduser('~/Downloads/Helikopter-minifilm/alapkepek'); os.makedirs(OUT, exist_ok=True)
P = {
 'S0': "Photorealistic photograph, keep the exact camera angle, composition, street layout, parked cars and the figure's position and body pose. Replace the grey mannequin with a real, attractive, slim 28-year-old woman with long wavy chestnut-brown hair, wearing a tight fitted black mini dress and black heels, weight on one leg, other leg stretched out to the side, hip pushed out, one hand on her hip, the other arm relaxed, head slightly tilted, smiling at the camera as if posing for a photo. Real city street with tall glass office buildings, natural daylight, shot on a smartphone, sharp, 16:9.",
 'S1': "Photorealistic photograph, keep the exact camera angle and composition. Looking up between real glass skyscrapers in a city street: a white and orange news helicopter hovering far away in the pale blue sky, a leafy tree on the left, a street lamp on the right. Real materials and light, no smoke yet, sharp, 16:9.",
 'S2': "Photorealistic photograph, keep the exact camera angle and composition. The same white and orange news helicopter is tilted and spinning out of control between glass skyscrapers, with thick dark black smoke pouring from the engine. Real metal, glass and rotor blades, realistic motion, dramatic daylight, 16:9.",
 'S3': "Photorealistic macro photograph, keep the exact composition. The transparent plastic bean hopper of a coffee grinder almost full of dark roasted coffee beans, small scratches and scuffs on the clear plastic, beans slightly shifting. No outlines, no line art, real materials, soft light, 16:9.",
 'S4': "Photorealistic extreme close-up photograph, keep the exact composition and camera height at the rim of the cup. Two thin streams of fresh dark espresso pouring from the double spout of a professional espresso machine into a white ceramic cup, small droplets at the rim. No outlines, no line art, real materials, 16:9.",
}
log = []
for n, pr in P.items():
    t0 = time.time()
    img = 'data:image/png;base64,' + base64.b64encode(open(f'{H}/alap_be/{n}.png', 'rb').read()).decode()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr, 'image_urls': [img], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=240)); u = r['images'][0]['url']
        urllib.request.urlretrieve(u, f'{OUT}/{n}_alapkep.png'); ok = True; err = ''
    except Exception as e:
        ok = False; err = str(e)[:200].replace(KEY, '***')
    log.append({'id': n, 'ok': ok, 'mp': round(time.time() - t0, 1), 'hiba': err}); print(log[-1], flush=True)
json.dump(log, open(f'{H}/alap_log.json', 'w'), ensure_ascii=False, indent=1)
