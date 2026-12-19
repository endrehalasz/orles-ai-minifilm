import os, json, time, base64, urllib.request, sys
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'
STYLE = (" Style: cinematic film still from a feature film, ARRI Alexa 35, anamorphic lenses, cool teal-blue grade with soft blue backlight, heavy visible 35mm film grain, shallow depth of field, atmospheric haze, slight halation, gritty realistic micro-detail, imperfect real-world lighting; a real photograph from a movie, not a render, not clean or sterile.")
SMOKE = (" SMOKE: very large, thick, dense black-grey smoke from the failing engine, turbulent and billowing with real volumetric depth, soft translucent wisps at its edges, lit by daylight; it looks like real footage, never like a 3D object or ball; it is bigger than in any earlier frame. No smoke on buildings.")
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
J = {
 'S2_d': ([H + '/kulcs_be/S2_d.png', D + '/helikopter6/5_kabin_reszlet.png'],
   "Image 1 is only a rough 3D layout of the final shot, image 2 shows the REAL helicopter close up. Make a REAL photograph, NOT a copy of image 1's faceted polygons and flat shapes: an EXTREME close-up, arm's length from the camera, of the real Airbus H125-style helicopter's body as it tumbles and falls, filling the whole frame, shot from below at an angle. Composition from image 1: the white fuselage side fills the frame with a curved orange stripe along its left part, a dark side window in the upper centre, the engine cowling and rotor mount at the right, thin black skid tubes crossing at the left, edges out of focus; thick black smoke boiling at the top left; a glass building blurred behind. "
   "The surfaces are real: smooth glossy white painted aluminium with panel lines, rivets, door seams, scuffs and soot streaks, curved glass reflecting the sky, real rubber and metal fittings, exactly the aircraft of image 2 (same orange and white). Motion blur in the tumble." + SMOKE + STYLE),
}
for i, (imgs, pr) in J.items():
    t0 = time.time()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr, 'image_urls': [b64(f) for f in imgs], 'num_images': 2, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300))
        for k, im in enumerate(r['images']): urllib.request.urlretrieve(im['url'], f'{OUT}/{i}_kulcs_v10{"ab"[k]}.png')
        print(i, 'ok', len(r['images']), round(time.time() - t0, 1), flush=True)
    except Exception as e: print(i, 'hiba', str(e).replace(KEY, '***')[:150], flush=True)
