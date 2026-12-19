import os, json, time, base64, urllib.request, sys
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); OUT = D + '/kulcsok'
STYLE = (" Style: cinematic film still from a feature film, ARRI Alexa 35, anamorphic lenses, cool teal-blue grade with soft blue backlight, heavy visible 35mm film grain, shallow depth of field, atmospheric haze, slight halation, gritty realistic micro-detail, imperfect real-world lighting; a real photograph from a movie, not a render, not clean or sterile.")
SMOKE = (" SMOKE: very large, thick, dense black-grey smoke from the failing engine, turbulent and billowing with real volumetric depth, soft translucent wisps at its edges, lit by daylight; it looks like real footage, never like a 3D object or ball; it is bigger than in any earlier frame. No smoke on buildings.")
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
J = {
 'S2_c': ([H + '/kulcs_be/S2_c.png', H + '/kulcs_v8/S2_c_poz.png'],
   "Image 1 is the 3D previz of this shot, image 2 is the same frame with the REAL helicopter placed at the exact position, size and orientation it must have. Make image 1 a real photograph keeping the layout identical (buildings, lamp, camera view; the green faceted blob at the left is a leafy tree). "
   "The helicopter must be exactly the one in image 2: same position, same size, same orientation (seen from below at an angle, the long tail boom pointing to the UPPER RIGHT, the main rotor blades crossing the frame diagonally, nose toward the lower left); do not rotate, mirror or shrink it; two straight parallel skids that never cross, ducted tail rotor, white body, orange belly and tail. Use only the helicopter of image 2, not its background patch. The helicopter is large in the frame." + SMOKE + " The smoke mass is behind and above the helicopter at the upper left, as the grey mass in image 1." + STYLE),
 'S2_d': ([H + '/kulcs_be/S2_d.png', H + '/heli_valodi/S2_d_lapos.png'],
   "Image 1 is the 3D previz of the final shot: an EXTREME close-up of the helicopter's body as it tumbles, filling the whole frame. Make it a real photograph with identical composition: the huge white fuselage side fills the frame, a curved orange band along its left edge (the orange belly line), a dark window cut-out near the top centre, the engine cowling block at the right with a round exhaust/rotor mount, landing skid tubes crossing the left side, parts out of focus at the edges. "
   "It is the real Airbus H125-style helicopter: glossy white paint with panel lines, rivets, scuffs and soot streaks, real glass, real metal fittings, as seen an arm's length from the camera. A building facade with glass is blurred at the right and left behind it, and thick black smoke boils at the top left as in the dark spheres of image 1." + SMOKE + STYLE),
}
for i, (imgs, pr) in J.items():
    t0 = time.time()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr, 'image_urls': [b64(f) for f in imgs], 'num_images': 2, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300))
        for k, im in enumerate(r['images']): urllib.request.urlretrieve(im['url'], f'{OUT}/{i}_kulcs_v9{"ab"[k]}.png')
        print(i, 'ok', len(r['images']), round(time.time() - t0, 1), flush=True)
    except Exception as e: print(i, 'hiba', str(e).replace(KEY, '***')[:150], flush=True)
