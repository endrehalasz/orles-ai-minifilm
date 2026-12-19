import os, sys, json, time, base64, urllib.request
KEY = os.environ['FAL_KEY']; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/Downloads/Helikopter-minifilm')
shot, endpoint, tag, vid, img, prompt = sys.argv[1:7]
def b64(f, mime): return f'data:{mime};base64,' + base64.b64encode(open(f, 'rb').read()).decode()
def call(url, data=None, method='GET'):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None, method=method, headers={'Authorization': 'Key ' + KEY, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=120))
t0 = time.time()
body = {'prompt': prompt, 'video_url': b64(vid, 'video/mp4'), 'image_urls': [b64(img, 'image/png')], 'keep_audio': False}
try:
    r = call('https://queue.fal.run/' + endpoint, body, 'POST'); rid = r['request_id']; su = r['status_url']; ru = r['response_url']
    while True:
        st = call(su)
        if st['status'] == 'COMPLETED': break
        if time.time() - t0 > 900: raise Exception('időtúllépés')
        time.sleep(8)
    res = call(ru); u = res['video']['url']
    os.makedirs(D + '/generalt', exist_ok=True); out = f'{D}/generalt/{shot}_{tag}.mp4'; urllib.request.urlretrieve(u, out)
    print(json.dumps({'ok': True, 'mp': round(time.time() - t0, 1), 'fajl': out}))
except Exception as e:
    msg = str(e).replace(KEY, '***')
    try: msg += ' ' + e.read().decode()[:400]
    except Exception: pass
    print(json.dumps({'ok': False, 'mp': round(time.time() - t0, 1), 'hiba': msg[:600]}))
