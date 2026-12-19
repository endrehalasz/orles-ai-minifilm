import os, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; D = os.path.expanduser('~/Downloads/Helikopter-minifilm')
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
pr = ("Highly detailed character reference sheet of THIS exact helicopter (image 1), same white fuselage with orange belly and orange stripe along the tail boom, same rounded dark glass canopy, same skids. "
      "Show three views side by side on a neutral light-grey studio backdrop, ALL THREE FULLY IN FRAME with generous margins so nothing is cropped: (left) front three-quarter view from below, (centre) full side view showing the ENTIRE long tail boom, the vertical tail fin with the tail rotor and the horizontal stabilizer, (right) view from below and behind showing the tail rotor and fin. "
      "Add much more realistic engineering detail: panel lines and rivets, door hinges and handles, air intake grilles, engine cowling and exhaust pipes, antenna and beacon light, rotor hub with blade grips and pitch links, tail rotor gearbox and blades, landing light, skid cross-tubes and fittings, small paint scuffs and subtle weathering, pilot seats visible behind the canopy glass. "
      "Photorealistic, sharp, even soft light, true-to-life proportions and materials, no smoke, no text, no logos, subtle 35mm film grain, cinematic teal-grey tone.")
t = time.time()
req = urllib.request.Request('https://fal.run/fal-ai/nano-banana/edit', data=json.dumps({'prompt': pr, 'image_urls': [b64(D + '/kulcsok/helikopter_karakterlap_v1.png')], 'num_images': 1, 'output_format': 'png', 'aspect_ratio': '16:9'}).encode(), headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
r = json.load(urllib.request.urlopen(req, timeout=300)); urllib.request.urlretrieve(r['images'][0]['url'], D + '/kulcsok/helikopter_karakterlap_v2.png'); print('ok', round(time.time() - t, 1))
