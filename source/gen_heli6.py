import os, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/helikopter6'; os.makedirs(OUT, exist_ok=True)
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
def call(ep, body):
    req = urllib.request.Request('https://fal.run/' + ep, data=json.dumps(body).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=300))
BASE = ("a real, working light single-engine turbine helicopter in the style of an Airbus H125 (AS350 Ecureuil) news helicopter: glossy white fuselage with a bold orange belly and an orange stripe along the tail boom and fin, large curved glass canopy, "
        "three-blade main rotor with real blade grips, pitch links and dampers on the rotor hub, engine deck with intake grilles and exhaust, panel lines and rivets, door hinges and handles, antennas, beacon and landing light, skids with cross-tubes, small paint scuffs and subtle weathering, tail rotor with gearbox, fenestron-free open tail rotor, vertical fin and horizontal stabilizer. Registration letters illegible, no logos, no text. ")
END = " Photorealistic cinematic film still, ARRI Alexa 35, anamorphic lens, cool teal-blue grade, pale overcast sky, soft diffuse light, visible 35mm film grain, extremely sharp and detailed, true-to-life proportions and materials, no smoke. The whole subject fully in frame with generous margins."
V = [
 ('1_elol_harmad', "Front three-quarter view from slightly below, the whole helicopter in flight, nose toward the camera."),
 ('2_oldalnezet', "Full side profile, the ENTIRE helicopter from nose to tail rotor, in flight, level."),
 ('3_hatul_harmad', "Rear three-quarter view from slightly below, showing the whole tail boom, vertical fin, stabilizer, tail rotor and the engine deck."),
 ('4_alulrol', "View from directly below, the belly, skids, tail boom and rotor disc all visible against the sky."),
 ('5_kabin_reszlet', "Close-up of the nose and cockpit: curved canopy glass with reflections, pilot seats, instrument panel and windshield wipers visible, door handle, orange belly edge."),
 ('6_rotorfej_reszlet', "Close-up of the rotor head and engine deck: rotor hub with blade grips and pitch links, mast, air intake grilles, exhaust, panel lines and rivets, part of the white roof and orange trim."),
]
log = []
first = None
for i, (n, v) in enumerate(V):
    t0 = time.time()
    try:
        if first is None:
            r = call('fal-ai/nano-banana', {'prompt': BASE + v + END, 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'})
        else:
            r = call('fal-ai/nano-banana/edit', {'prompt': "This is the SAME helicopter as in image 1 (identical design, colors, proportions, details and weathering). Show it from a different view: " + v + END, 'image_urls': [first], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'})
        urllib.request.urlretrieve(r['images'][0]['url'], f'{OUT}/{n}.png'); ok = True; err = ''
        if first is None: first = b64(f'{OUT}/{n}.png')
    except Exception as e:
        ok = False; err = str(e).replace(KEY, '***')[:200]
    log.append({'id': n, 'ok': ok, 'mp': round(time.time() - t0, 1), 'hiba': err}); print(log[-1], flush=True)
json.dump(log, open(os.path.dirname(os.path.abspath(__file__)) + '/heli6_log.json', 'w'), ensure_ascii=False, indent=1)
