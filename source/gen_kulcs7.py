import os, json, time, base64, urllib.request, sys
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'; HV = D + '/helikopter6/'
STYLE = " Cinematic film still, ARRI Alexa 35, anamorphic lens, cool teal-blue grade, visible 35mm film grain, atmospheric haze, realistic micro-detail; a real photograph, not a render."
HEAD = ("Image 1 is a 3D previz frame. Make it a real photograph, changing ONLY the surfaces, not the layout: keep every building, the lamp and the camera view exactly where they are (the green faceted blob at the left is a tree: make it a real leafy tree canopy in the same place and size). "
        "REPLACE the small white toy helicopter in image 1 with the real helicopter shown in image 2 (white body, orange belly and orange tail, dark glass canopy, ducted tail rotor, three-blade rotor, skids): it must occupy EXACTLY the same position, the same size (same apparent length, do not enlarge it), and the same orientation, nose direction, bank and tilt as the toy helicopter in image 1. "
        "REPLACE the grey blob in image 1 (if any) with real engine smoke at the same place, same direction and similar size: dense black-grey turbulent billowing smoke with volumetric depth and soft translucent edges, as in real footage, never a ball. If image 1 has no grey blob, there is no smoke at all. No smoke or fire on buildings. Rotor with natural motion blur. ")
J = [
 ('S1_b', 'kulcs_be/S1_b.png', '2_oldalnezet', "Extra: only a very thin short wisp of grey smoke from the engine."),
 ('S1_c', 'kulcs_be/S1_c.png', '2_oldalnezet', "Extra: the smoke is the medium grey blob above and behind the helicopter; keep the helicopter SMALL, like the toy in image 1."),
 ('S2_a', 'alap_be/S2.png', '1_elol_harmad', "Extra: the helicopter is seen from the front and below, tail boom pointing to the upper left."),
 ('S2_b', 'kulcs_be/S2_b.png', '3_hatul_harmad', "Extra: the helicopter is seen from below, nose to the lower right, tail boom pointing up to the upper left, orange belly visible; thick smoke where the grey mass is."),
 ('S2_c', 'kulcs_be/S2_c.png', '4_alulrol', "Extra: the helicopter is seen from directly below and is large; the orange belly faces the camera, the tail boom points to the UPPER RIGHT, the rotor blades cross the frame diagonally; thick smoke where the grey mass is, above and behind it at the upper left."),
]
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
only = sys.argv[1:] 
for i, lay, hv, mom in J:
    if only and i not in only: continue
    t0 = time.time()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': HEAD + mom + STYLE, 'image_urls': [b64(f'{H}/{lay}'), b64(HV + hv + '.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{OUT}/{i}_kulcs_v7.png'); print(i, 'ok', round(time.time() - t0, 1), flush=True)
    except Exception as e: print(i, 'hiba', str(e).replace(KEY, '***')[:150], flush=True)
