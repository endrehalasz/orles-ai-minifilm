import os, json, time, base64, urllib.request, sys
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'
STYLE = " Cinematic film still, ARRI Alexa 35, anamorphic lens, cool teal-blue grade, visible 35mm film grain, atmospheric haze, realistic micro-detail; a real photograph, not a render."
HEAD = ("Image 1 is a 3D previz frame of the shot. Image 2 is the same frame composition with the REAL helicopter already placed at the exact position, size and orientation it must have. "
        "Make image 1 a real photograph keeping the layout identical (every building edge and position, the lamp, the camera view; the green faceted blob at the left is a tree: a real leafy tree canopy in the same place and size). "
        "The helicopter must be the one in image 2, at EXACTLY the same position, the same size and the same orientation as in image 2 (do not enlarge, shrink, rotate or mirror it; keep its parts: two straight parallel skids that never cross, ducted tail rotor, orange tail and belly). Use only the helicopter from image 2, not its background patch. "
        "SMOKE: ")
SM = {
 'S0_c': "none at all. No smoke anywhere.",
 'S1_a': "none at all. No smoke anywhere.",
 'S1_b': "only a very thin, short wisp of grey smoke from the engine, barely visible.",
 'S1_c': "the grey blob in image 1 is the smoke: draw it as a real, dense dark-grey plume, moderate size, rising from the engine above and behind the helicopter at the same place and with the same extent (more than the previous frame).",
 'S1_d': "the grey blob in image 1 is the smoke: draw it as a real dense black-grey billowing plume rising above and behind the helicopter at the same place and extent, larger than before.",
 'S2_a': "the grey mass in image 1 is the smoke: draw it as a real, thick, black-grey billowing plume above and behind the helicopter at the same place and extent, larger than before.",
 'S2_b': "the grey mass in image 1 is the smoke: draw it as real, very thick black-grey turbulent smoke at the same place (upper left behind the helicopter) and extent, at least as large as before.",
 'S2_c': "the grey mass in image 1 is the smoke: draw it as the largest, thickest real black smoke at the same place and extent (upper left behind the helicopter), larger than in every earlier frame.",
}
TAIL = " Smoke is real engine smoke: turbulent, volumetric, soft translucent edges, never a ball or a 3D object. No smoke or fire on buildings."
LAY = {'S0_c': 'kulcs_be/S0_c.png', 'S1_a': 'alap_be/S1.png', 'S1_b': 'kulcs_be/S1_b.png', 'S1_c': 'kulcs_be/S1_c.png', 'S1_d': 'kulcs_be/S1_d.png', 'S2_a': 'alap_be/S2.png', 'S2_b': 'kulcs_be/S2_b.png', 'S2_c': 'kulcs_be/S2_c.png'}
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
for i in (sys.argv[1:] or LAY):
    t0 = time.time()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': HEAD + SM[i] + TAIL + STYLE, 'image_urls': [b64(f'{H}/{LAY[i]}'), b64(f'{H}/kulcs_v8/{i}_poz.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{OUT}/{i}_kulcs_v8.png'); print(i, 'ok', round(time.time() - t0, 1), flush=True)
    except Exception as e: print(i, 'hiba', str(e).replace(KEY, '***')[:150], flush=True)
