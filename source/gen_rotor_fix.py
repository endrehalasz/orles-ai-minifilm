# LTX-2.3 Quality inpaint: regenerate only the masked rotor area so that the main rotor looks like it is spinning.
# usage: FAL_KEY=... python3 gen_rotor_fix.py <src.mp4> <mask.mp4> <out.mp4> <video_strength> [seed]
import os, sys, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']
src, mask, out, strength = sys.argv[1:5]; seed = int(sys.argv[5]) if len(sys.argv) > 5 else None
b64 = lambda f: 'data:video/mp4;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
PROMPT = ("A small white-and-orange news helicopter hovering in a hazy blue-grey city canyon, seen from below and slightly in front, real cinematic footage. "
          "The main rotor is spinning at very high speed: inside the masked area the thin static blade is replaced by a faint, semi-transparent, motion-blurred rotor disc "
          "(a soft grey elliptical blur with subtle blade streaks, slightly darker toward the hub), and the blur flickers slightly from frame to frame. "
          "The rotor mast and hub stay in place at the centre of the disc. Do not change anything else: same fuselage, same orange belly, same tail, same colours, same fog, same lighting, same camera.")
NEG = "static thin rotor blade, stationary blades, cartoon, solid opaque disc, extra helicopters, new objects, text, watermark, deformed fuselage"
body = {'prompt': PROMPT, 'video_url': b64(src), 'mask_video_url': b64(mask), 'video_strength': float(strength), 'num_frames': 49, 'frames_per_second': 24, 'num_inference_steps': 25}
if seed is not None: body['seed'] = seed
def call(url, data=None, method='GET'):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None, method=method, headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=300))
t0 = time.time()
try:
    r = call('https://queue.fal.run/fal-ai/ltx-2.3-quality/inpaint', body, 'POST'); su, ru = r['status_url'], r['response_url']
    while True:
        st = call(su)
        if st['status'] == 'COMPLETED': break
        if time.time() - t0 > 1200: raise Exception('timeout')
        time.sleep(8)
    res = call(ru); u = res['video']['url']; urllib.request.urlretrieve(u, out)
    print(json.dumps({'ok': True, 'sec': round(time.time() - t0, 1), 'file': out}))
except Exception as e:
    msg = str(e).replace(KEY, '***')
    try: msg += ' ' + e.read().decode()[:500]
    except Exception: pass
    print(json.dumps({'ok': False, 'sec': round(time.time() - t0, 1), 'error': msg[:700]}))
