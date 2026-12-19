import os, json, time, base64, urllib.request, subprocess, sys
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm'); HV = D + '/helikopter6/'; OUT = H + '/heli_valodi'; os.makedirs(OUT, exist_ok=True)
REF = {'S0_c': '4_alulrol', 'S1_a': '4_alulrol', 'S1_b': '4_alulrol', 'S1_c': '2_oldalnezet', 'S1_d': '1_elol_harmad', 'S2_a': '1_elol_harmad', 'S2_b': '3_hatul_harmad', 'S2_c': '4_alulrol'}
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
only = sys.argv[1:]
for i, ref in REF.items():
    if only and i not in only: continue
    flat = f'{OUT}/{i}_lapos.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=0xc9d6e2:s=1280x720', '-i', f'{H}/heli_csak/{i}_csak_heli.png', '-filter_complex', '[0][1]overlay', '-frames:v', '1', flat])
    pr = ("Image 1 shows a simple toy 3D helicopter on a flat plain background. Image 2 shows the real helicopter design. "
          "Redraw the toy helicopter in image 1 as the REAL helicopter from image 2 (white body, orange belly and orange tail boom, dark glass canopy, ducted tail rotor, rotor blades, skids, panel details), "
          "keeping its pose EXACTLY: the same orientation in space (which way the nose, the tail boom, the belly and the rotor point and tilt), the same position in the frame, the same apparent size and the same silhouette extent as the toy. "
          "Do not rotate, mirror, enlarge or shrink it. Keep the background plain flat pale blue-grey, no smoke, no shadows, no other objects. Sharp, photorealistic, subtle film grain.")
    t0 = time.time()
    req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr, 'image_urls': [b64(flat), b64(HV + ref + '.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], f'{OUT}/{i}_valodi.png'); print(i, 'ok', round(time.time() - t0, 1), flush=True)
    except Exception as e: print(i, 'hiba', str(e).replace(KEY, '***')[:150], flush=True)
