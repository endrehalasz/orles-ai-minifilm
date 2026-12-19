#!/usr/bin/env python3
# projekt_en.json -> index.html (a single page with tabs); English publication build of the ORLES AI mini-film tracker.
# Usage: python3 build_page_en.py <output_dir>
import json, os, shutil, html
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(H + '/projekt_en.json'))
import sys
OUT = os.path.abspath(sys.argv[1]); os.makedirs(OUT + '/kepek', exist_ok=True)
for f in os.listdir(H + '/kepek'):
    if os.path.isfile(H + '/kepek/' + f): shutil.copy(H + '/kepek/' + f, OUT + '/kepek/' + f)
shutil.copytree(H + '/kepek/helikopter6', OUT + '/kepek/helikopter6', dirs_exist_ok=True) if os.path.isdir(H + '/kepek/helikopter6') else None
os.makedirs(OUT + '/kulcs_previz', exist_ok=True)
for f in os.listdir(H + '/kulcs_previz'): shutil.copy(H + '/kulcs_previz/' + f, OUT + '/kulcs_previz/' + f)
e = lambda s: html.escape(str(s))
usd = lambda x: '$%.2f' % x
AFA = P['koltseg']['afa']

# ---- ötlet
O = P['otlet']
otlet_html = f"<h3>{e(O['cim'])}</h3><blockquote>{e(O['idezet'])}</blockquote><h3>Starting constraints</h3><ul>{''.join('<li>'+e(x)+'</li>' for x in O['keretek'])}</ul>"

# ---- költség
K = P['koltseg']; rows = []; lista_sum = 0
for r in K['terv']:
    lista_sum += r['lista']
    rows.append(f"<tr><td>{e(r['t'])}</td><td>{e(r['szolg'])}</td><td>{e(r['menny'])}</td><td class=n>{usd(r['lista'])}</td><td class=n>{usd(r['lista']*AFA)}</td><td>{e(r['megj'])}</td></tr>")
el_usd = K['eleven_kredit_terv'] * K['eleven_usd_per_kredit']
rows.append(f"<tr><td>Sound: ElevenLabs effects (10 layers)</td><td>ElevenLabs</td><td>~{K['eleven_kredit_terv']} credits</td><td class=n>—</td><td class=n>{usd(el_usd)}</td><td>{e(K['eleven_megj'])}</td></tr>")
terv_total = lista_sum * AFA + el_usd
retry = (lista_sum - 0) * AFA * K['retry']
actual = sum(x['usd'] for x in K['naplo'])
fido = lambda s: '—' if not s else ('%d s' % s if s < 120 else '%.1f min' % (s / 60))
nap = ''.join(f"<tr><td>{e(x['d'])}</td><td>{e(x['mit'])}</td><td>{e(x['szolg'])}</td><td class=n>{fido(x.get('ido_mp'))}</td><td class=n>{usd(x['usd'])}</td></tr>" for x in K['naplo']) or '<tr><td colspan=4 class=mut>No paid items yet. The Blender work is free.</td></tr>'
keret = K['keret_max']

os.makedirs(OUT + '/previz', exist_ok=True)
for f in ('S0', 'S1', 'S2'):
    if os.path.exists(H + f'/render/{f}_previz.mp4'): shutil.copy(H + f'/render/{f}_previz.mp4', OUT + f'/previz/{f}_previz.mp4')
for f in ('davinci_previz_epites.png',):
    if os.path.exists(H + '/kepek/' + f): shutil.copy(H + '/kepek/' + f, OUT + '/kepek/' + f)
PV = P.get('previz', {})
pv_lepesek = ''.join(f"<tr><td>{e(a)}</td><td>{e(c)}</td></tr>" for a, c in PV.get('lepesek', []))
pv_klip = ''.join(f"<div style='display:inline-block;margin:6px 10px 6px 0;vertical-align:top'><video controls src='previz/{n}_previz.mp4' style='width:300px'></video><br><small>{n}: {e(d)}</small></div>" for n, d in PV.get('klipek', []))
PR = P.get('poz_referencia', {})
poz_html = ("<h3>S0 pose reference</h3><img src='" + PR['kep'] + "' style='max-height:420px;border:1px solid #444'><p>" + e(PR['megj']) + "</p>") if PR else ''
previz_html = f"""<h3>Finished previz (13 s, with sound)</h3><video controls src="DaVinci/elonezet_previz_hang_v4.mp4" style="max-width:720px;width:100%"></video>
<p><small>S0–S2 Blender previz (without outlines, with smoke), S3–S4 storyboard stills; the v4 sound mix underneath.</small></p>
<h3>The build in DaVinci Resolve</h3><img src="kepek/davinci_previz_epites.png" style="max-width:900px;width:100%;border:1px solid #444"><p><small>{e(PV.get('davinci_megj',''))}</small></p>
{poz_html}<h3>Shot by shot</h3>{pv_klip}
<h3>How it was built</h3><table>{pv_lepesek}</table>
<h3>Previz Quality Gate</h3><p>{e(PV.get('gate',''))}</p>"""


GN = P.get('generalasok', {}); GALL = {'terv': 'Planned', 'fut': 'Running', 'kesz': 'Done', 'hiba': 'Failed / redo'}
def _img(f): return f"<img src='{f}' style='width:150px;border:1px solid #444'>" if f else '—'
gen_rows = ''.join(f"<tr><td>{e(r['id'])}</td><td>{e(r['snitt'])}</td><td>{e(r['mit'])}<br><small class=mut>{e(r['megj'])}</small></td><td>{e(r['modell'])}</td><td>{_img(r['kezdo'])}</td><td>{_img(r['zaro'])}</td><td>{e(r['hossz'])}</td><td class=n>${r['koltseg_terv']:.2f}</td><td class=n>{'—' if r['koltseg_valos'] is None else '$%.2f' % r['koltseg_valos']}</td><td class=n>{'—' if r['idő_mp'] is None else str(r['idő_mp']) + ' s'}</td><td>{GALL[r['allapot']]}</td></tr>" for r in GN.get('sorok', []))
gen_tot = sum(r['koltseg_terv'] for r in GN.get('sorok', []))
generalas_html = f"""<h3>Generations</h3><p>{e(GN.get('megj',''))}</p><table><tr><th>ID</th><th>Shot</th><th>What</th><th>Model</th><th>Start image</th><th>End image</th><th>Length</th><th>Plan ($, incl. VAT)</th><th>Actual ($)</th><th>Time</th><th>Status</th></tr>{gen_rows}<tr><td colspan=7><b>Total (incl. VAT)</b></td><td class=n><b>${gen_tot:.2f}</b></td><td colspan=3></td></tr></table>
<p><small>The start/end image is a previz frame (S0–S2) or a storyboard image (S3–S4): this is the input the generation gets. The totals are on the Costs tab.</small></p>"""


AK = P.get('alapkepek', {})
ak_rows = ''.join(f"<tr><td>{e(r['id'])}</td><td>{e(r['nev'])}</td><td><img src='{r['be']}' style='width:260px'></td><td><img src='{r['ki']}' style='width:260px'><br><small class=mut>round 1: {r['mp']} s, {e(r['ertek'])}</small></td><td><img src='{r['filmes']}' style='width:260px'><br><small class=mut>round 2: {r['filmes_mp']} s</small></td><td><b>{e(r['filmes_ertek'])}</b><br><small class=mut>{e(r['filmes_megj'])}</small></td><td><img src='{r['vegleges']}' style='width:260px;border:2px solid #5b8def'><br><small class=mut>{e(r['vegleges_megj'])}</small></td></tr>" for r in AK.get('sorok', []))
for r in AK.get('sorok', []):
    for k in ('be', 'ki'):
        src = (H + '/' + r[k]) if k == 'be' else os.path.expanduser('~/Downloads/Helikopter-minifilm/' + r[k])
        if k == 'be' and os.path.exists(src): os.makedirs(OUT + '/alap_be', exist_ok=True); shutil.copy(src, OUT + '/alap_be/')
ACL = AK.get('karakterlap')
acl_html = ("<h3>Helicopter character sheet (" + e(ACL['allapot']) + ")</h3><img src='" + ACL['kep'] + "' style='max-width:1400px;width:100%;border:1px solid #444'><p>" + e(ACL['megj']) + "</p>" + ''.join("<div style='display:inline-block;margin:4px 10px 10px 0;vertical-align:top;width:440px'><img src='" + k['kep'] + "' style='width:440px;border:1px solid #444'><br><small class=mut>" + e(k['cim']) + "</small></div>" for k in ACL['kepek'])) if ACL else ''
alapkep_html = f"<h3>Base images</h3><p>{e(AK.get('megj',''))}</p><table><tr><th>ID</th><th>What</th><th>Input (previz)</th><th>Round 1 (mockup style)</th><th>Round 2 (cinematic)</th><th>Assessment (round 2)</th><th>FINAL</th></tr>{ak_rows}</table>"
alapkep_html += acl_html


KK = P.get('kulcskepek', {})
kk_html = ''.join('<h4>' + e(s['id']) + ' – ' + e(s['nev']) + '</h4><table><tr><th>Key frame</th><th>Previz (plan)</th><th>Generated (final)</th><th>Comment</th></tr>' + ''.join(f"<tr><td><b>{e(k['cim'])}</b><br>{e(k['t'])}</td><td><img src='{k['previz']}' style='width:340px;border:1px solid #444'></td><td><img src='{k['kep']}' style='width:340px;border:1px solid #444'></td><td><small class=mut>{e(k['megj'])}</small></td></tr>" for k in s['kepek']) + '</table>' for s in KK.get('snittek', []))
kulcskep_html = "<h3>Key frames (start / middle / end, 1080p)</h3><p>" + e(KK.get('megj', '')) + "</p>" + kk_html

idonaplo = ''.join(f"<tr><td>{e(x['mit'])}</td><td class=n>{'—' if x['perc'] is None else x['perc']}</td><td><small class=mut>{e(x['megj'])}</small></td></tr>" for x in P.get('ido_naplo', []))
koltseg_html = f"""
<div class=cards>
 <div class=card><b>{usd(actual)}</b><span>spent so far (incl. VAT)</span></div>
 <div class=card><b>{usd(terv_total)}</b><span>planned total (incl. VAT)</span></div>
 <div class=card><b>{usd(terv_total+retry)}</b><span>planned + {int(K['retry']*100)}% regeneration</span></div>
 <div class=card><b>{usd(keret)}</b><span>upper limit (Endre: max $10)</span></div>
</div>
<h3>Planned items <small>(list price × {AFA} VAT; an estimate, not an invoice)</small></h3>
<table><tr><th>Item</th><th>Provider</th><th>Quantity</th><th>List</th><th>Incl. VAT</th><th>Comment</th></tr>{''.join(rows)}
<tr class=sum><td colspan=3>Total</td><td class=n>{usd(lista_sum)}</td><td class=n>{usd(terv_total)}</td><td>+ {usd(retry)} regeneration reserve</td></tr></table>
<h3>Actual cost log <small>(every generation is recorded here)</small></h3>
<table><tr><th>Date</th><th>What</th><th>Provider</th><th>Machine run time</th><th>USD, incl. VAT</th></tr>{nap}
<tr class=sum><td colspan=4>Total</td><td class=n>{usd(actual)}</td></tr></table>
<h3>Time log <small>(cutting, rendering, generation)</small></h3>
<table><tr><th>Activity</th><th>Time (min)</th><th>Comment</th></tr>{idonaplo}</table>
<p class=mut>fal.ai prices exclude VAT, hence +27%. The ElevenLabs cost is the prorated share of the monthly fee based on the credits used. Prices were re-checked on the model page before each generation.</p>"""

# ---- folyamat
ALL = {'folyamatban': ('In progress', 'next'), 'kesz': ('Done', 'ok'), 'jovahagyasra': ('Awaiting approval', 'wait'), 'kovetkezo': ('Next', 'next'), 'var': ('Later', 'later')}
fmt = lambda m: ('~%d min' % m) if m < 60 else ('~%d h %d min' % (m // 60, m % 60) if m % 60 else '~%d h' % (m // 60))
st = ''.join(f"<tr><td class=n>{s['n']}</td><td>{e(s['nev'])}</td><td><span class='tag {ALL[s['all']][1]}'>{ALL[s['all']][0]}</span></td><td class=n>{fmt(s['ido_p']) if s.get('ido_p') else '—'}</td><td class=n>{usd(s.get('usd', 0))}</td><td class=mut>{e(s['megj'])}</td></tr>" for s in P['lepesek'])
tot = sum(s.get('ido_p', 0) for s in P['lepesek']); tot_usd = sum(s.get('usd', 0) for s in P['lepesek'])
st += f"<tr class=sum><td></td><td colspan=2>Total so far</td><td class=n>{fmt(tot)}</td><td class=mut>{e(P.get('ido_megj',''))}</td></tr>"
nl = ''.join(f"<div class=entry><div class=ed>{e(n['d'])}</div><div><b>{e(n['cim'])}</b><p>{e(n['szoveg'])}</p></div></div>" for n in reversed(P['naplo']))
folyamat_html = f"""
<h3>Steps</h3><table><tr><th>#</th><th>Step</th><th>Status</th><th>Time</th><th>Cost (USD)</th><th>Comment</th></tr>{st}<tr><td></td><td><b>Total</b></td><td></td><td class=n><b>{fmt(tot)}</b></td><td class=n><b>{usd(tot_usd)}</b></td><td class=mut>incl. VAT; ElevenLabs estimated from the plan</td></tr></table>
<h3>Log <small>(newest first)</small></h3>{nl}
<h3>Decisions</h3><ul>{''.join('<li>'+e(d)+'</li>' for d in P['dontesek'])}</ul>
<h3>Open questions for Endre</h3><ul>{''.join('<li>'+e(d)+'</li>' for d in P['nyitott'])}</ul>"""

# ---- terv
SC = {'S0': '#9b6bd1', 'S1': '#4c78a8', 'S2': '#e45756', 'S3': '#b07a3b', 'S4': '#8a5a2b'}
shots = ''
for s in P['snittek']:
    shots += f"""<div class=shot style="border-left:6px solid {SC[s['id']]}"><h4>{s['id']} · {s['t0']:.1f}–{s['t1']:.1f} s ({s['t1']-s['t0']:.1f} s) · {e(s['nev'])}</h4>
<table class=kv><tr><td>Framing</td><td>{e(s['meret'])}</td></tr><tr><td>Camera</td><td>{e(s['kamera'])}</td></tr><tr><td>Motion</td><td>{e(s['mozgas'])}</td></tr><tr><td>Light</td><td>{e(s['feny'])}</td></tr>
<tr><td>Start state</td><td>{e(s['kezdo'])}</td></tr><tr><td>End state</td><td>{e(s['zaro'])}</td></tr><tr><td>Transition</td><td>{e(s['atmenet'])}</td></tr><tr><td>Generation</td><td>{e(s['gen'])}</td></tr></table></div>"""
at = ''.join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td></tr>" for a, b, c, d in P['atmeneti_lap'])
gt = ''.join(f"<tr><td>{e(a)}</td><td><span class='tag {'ok' if b=='Yes' else 'wait'}'>{e(b)}</span></td><td>{e(c)}</td></tr>" for a, b, c, d in [(x[0], x[1], x[2], '') for x in P['gate']])
terv_html = f"<h3>Shot plan</h3>{shots}<h3>Transition sheets</h3><table><tr><th>Boundary</th><th>Type</th><th>Why</th><th>Risk</th></tr>{at}</table><h3>Previz Quality Gate</h3><table><tr><th>Question</th><th>Result</th><th>Comment</th></tr>{gt}</table>"

# ---- storyboard
sb = ''
cur = None
for k in P['storyboard']:
    if k['snitt'] != cur:
        cur = k['snitt']; sn = [s for s in P['snittek'] if s['id'] == cur][0]
        sb += f"<h3 style='border-left:6px solid {SC[cur]};padding-left:8px'>{cur} · {sn['t0']:.1f}–{sn['t1']:.1f} s · {e(sn['nev'])}</h3>"
    mk = ''.join(f"<div class=mkr style='left:{x*100:.1f}%;top:{y*100:.1f}%'>{i+1}</div>" for i, (x, y, _) in enumerate(k.get('jel', [])))
    leg = ''.join(f"<li><b>{i+1}</b> {e(l)}</li>" for i, (_, _, l) in enumerate(k.get('jel', [])))
    desc = ''.join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a, b in k.get('leiras', []))
    sb += f"<div class=card2><div class=imgw><a href='kepek/{k['kep']}' target=_blank><img src='kepek/{k['kep']}' loading=lazy></a>{mk}</div><div class=txt><h4>{e(k['t'])} <small>{e(k['megj'])}</small></h4><ol class=leg>{leg}</ol><table class=kv>{desc}</table></div></div>"
storyboard_html = sb + "<p class=mut>Grey mockup with outlines: the helicopter stands as per the motion function written in Blender (the same one feeds the previz key frames). The numbers mark things visible in the image. The final image comes from generation.</p>"

# ---- hang + idővonal
T = 13.0; pc = lambda t: f"{t/T*100:.3f}%"
shotbars = ''.join(f"<div class=bar style='left:{pc(s['t0'])};width:{(s['t1']-s['t0'])/T*100:.3f}%;background:{SC[s['id']]}'>{s['id']} <small>{s['t1']-s['t0']:.1f} s</small></div>" for s in P['snittek'])
ticks = ''.join(f"<div class=tick style='left:{pc(i)}'><span>{i}</span></div>" for i in range(0, 13))
terv = json.load(open(H + '/terv_v4_en.json'))
PC = {'P1': '#5b8def', 'P2': '#e45756', 'P3': '#b07a3b', 'P4': '#8a5a2b', 'P5': '#7f8c8d'}
lanes = ''
for r in terv['retegek']:
    c = PC[r['paletta']]
    lanes += f"<div class=lane><div class=ln>{e(r['id'])} {e(r['nev'])}</div><div class=lt><div class=bar style='left:{pc(r['kezdet_s'])};width:{r['hossz_s']/T*100:.3f}%;background:{c}' title='{r['kezdet_s']}–{r['kezdet_s']+r['hossz_s']:.2f} s, {r['szint_dB']} dB'>{r['szint_dB']} dB</div></div></div>"
marks = ''.join(f"<div class=mk style='left:{pc(t)}'><span>{e(n)} {t}</span></div>" for t, n in P['hang']['markerek'])
mr = ''.join(f"<tr><td>{r['id']}</td><td>{e(r['nev'])}</td><td class=n>{r['kezdet_s']:.2f}–{r['kezdet_s']+r['hossz_s']:.2f}</td><td class=n>{r['szint_dB']}</td><td>{e(r['paletta'])}</td><td class=mut>{e(r['prompt_en'])}</td></tr>" for r in terv['retegek'])
pal = ''.join(f"<span class=chip style='background:{PC[k]}'>{k}: {e(v)}</span>" for k, v in P['hang']['palette'].items())
M = P['media']
mer = ''.join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td><span class='tag ok'>{e(d)}</span></td></tr>" for a, b, c, d in P['hang_meres'])
epites = ''.join(f"<tr><td style='white-space:nowrap'><b>{e(a)}</b></td><td>{e(c)}</td></tr>" for a, c in P['hang_epites'])
hang_html = f"""<h3>Listen</h3><p>The sound is part of the finished film (13 s, 12 layers). The raw sound library is not redistributed (licenses of the source recordings: Mixkit, Bigsoundbank CC0, OpenGameArt CC0).</p><video controls src="ORLES_VEGLEGES_v6.mp4" style="max-width:640px;width:100%"></video>
<h3>Timing (13 s)</h3>
<div class=tl><div class=lane><div class=ln>Picture</div><div class=lt>{shotbars}</div></div>{lanes}<div class=lane><div class=ln>Time (s)</div><div class='lt axis'>{ticks}</div></div></div>
<p>{pal}</p>
<h3>Key sound points</h3><ul>{''.join(f'<li><b>{t} s</b> – {e(n)}</li>' for t, n in P['hang']['markerek'])}</ul>
<p>Motif M1: the sound of the accelerating spin (rotor → grinder) continues across the cut; the grinder starts at the pitch of the last whine, on frame 192 (8.00 s). Hierarchy: effects › ambience. No music, no speech.</p>
<h3>How it was built</h3><table>{epites}</table>
<h3>Measurement <small>(on the v4 mix)</small></h3><table><tr><th>What</th><th>Measured</th><th>Expected</th><th></th></tr>{mer}</table><p class=mut>{e(P["hang_megj"])}</p><h3>Layers <small>(English generation prompts for ElevenLabs where applicable)</small></h3>
<table><tr><th>#</th><th>Name</th><th>s</th><th>dB</th><th>Palette</th><th>Prompt</th></tr>{mr}</table>"""


JV = P.get('javitas', {})
jv_html = ''
if JV:
    jv_html = "<h3>" + e(JV['cim']) + "</h3><p>" + e(JV['bevezeto']) + "</p>"
    jv_html += "<video controls src='" + JV['video'] + "' style='max-width:720px;width:100%'></video><p class=mut>" + e(JV['video_megj']) + " <a href='" + JV['video_eredeti'] + "' target=_blank>The original film (v6)</a></p>"
    for c, t, k, m in JV['szakaszok']:
        jv_html += "<h3>" + e(c) + "</h3><p>" + e(t) + "</p>" + (("<a href='" + k + "' target=_blank><img src='" + k + "' style='max-width:1200px;width:100%;border:1px solid #444'></a>") if k else "") + "<p class=mut>" + e(m) + "</p>"

CSS = """*{box-sizing:border-box}body{margin:0;font:15px/1.5 -apple-system,Segoe UI,Roboto,sans-serif;background:#14161a;color:#e6e8ec}
header{padding:20px 28px 0}h1{margin:0;font-size:26px;letter-spacing:.04em}.sub{color:#9aa3b2;margin:2px 0 14px}
nav{display:flex;gap:4px;padding:0 28px;border-bottom:1px solid #2a2f38;position:sticky;top:0;background:#14161a;z-index:5}
nav button{background:none;border:0;color:#9aa3b2;padding:10px 16px;font-size:15px;cursor:pointer;border-bottom:3px solid transparent}nav button.on{color:#fff;border-color:#e0a14b}
main{padding:8px 28px 60px;max-width:1280px}section{display:none}section.on{display:block}
h3{margin:26px 0 8px}h3 small{color:#9aa3b2;font-weight:400}table{border-collapse:collapse;width:100%;margin:6px 0}th,td{padding:7px 10px;border-bottom:1px solid #262b34;text-align:left;vertical-align:top}
th{color:#9aa3b2;font-weight:600;font-size:13px}.n{text-align:right;white-space:nowrap}.mut{color:#8a93a3}.sum td{font-weight:700;border-top:2px solid #3a4150}
.tag{padding:2px 9px;border-radius:10px;font-size:12px;font-weight:600;white-space:nowrap}.ok{background:#1f6f43}.wait{background:#8a6a14}.next{background:#2b5fb4}.later{background:#3a4150}
.entry{display:flex;gap:16px;padding:10px 0;border-bottom:1px solid #262b34}.ed{color:#9aa3b2;white-space:nowrap}.entry p{margin:4px 0 0}
.cards{display:flex;gap:12px;flex-wrap:wrap;margin:14px 0}.card{background:#1d2128;border-radius:10px;padding:14px 18px;min-width:200px}.card b{display:block;font-size:26px}.card span{color:#9aa3b2;font-size:13px}
.shot{background:#1a1e24;margin:12px 0;padding:6px 14px 10px;border-radius:8px}.shot h4{margin:8px 0}.kv td:first-child{color:#9aa3b2;width:130px;white-space:nowrap}.kv td{border:0;padding:3px 8px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}figure{margin:0;background:#1a1e24;border-radius:8px;overflow:hidden}figure img{width:100%;display:block}figcaption{padding:7px 10px;font-size:13px;color:#c9cfda}
.tl{background:#1a1e24;border-radius:8px;padding:12px 12px 4px;position:relative}.lane{display:flex;align-items:center;margin:4px 0}.ln{width:230px;font-size:12px;color:#c9cfda;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-right:8px}
.lt{position:relative;flex:1;height:24px;background:#20252d;border-radius:4px}.bar{position:absolute;top:2px;height:20px;border-radius:4px;font-size:11px;line-height:20px;padding:0 6px;color:#fff;overflow:hidden;white-space:nowrap}
.axis{background:none;height:20px}.tick{position:absolute;top:0;border-left:1px solid #3a4150;height:14px}.tick span{position:absolute;top:12px;left:-4px;font-size:11px;color:#9aa3b2}
.chip{display:inline-block;color:#fff;padding:2px 10px;border-radius:12px;margin:2px 6px 2px 0;font-size:12px}
ul{padding-left:20px}blockquote{margin:8px 0;padding:12px 18px;background:#1a1e24;border-left:5px solid #e0a14b;border-radius:6px;font-size:16px;line-height:1.6}.card2{display:flex;gap:18px;background:#1a1e24;border-radius:8px;margin:14px 0;padding:12px}.imgw{position:relative;flex:0 0 58%}.imgw img{width:100%;display:block;border-radius:4px}.txt{flex:1}.txt h4{margin:0 0 6px}.txt h4 small{color:#9aa3b2;font-weight:400}.mkr{position:absolute;width:24px;height:24px;margin:-12px 0 0 -12px;border-radius:50%;background:#e0a14b;color:#111;font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;border:2px solid #111;box-shadow:0 0 0 1px #fff}.leg{margin:4px 0 8px;padding-left:0;list-style:none;display:flex;flex-wrap:wrap;gap:4px 14px;font-size:13px}.leg li b{display:inline-block;background:#e0a14b;color:#111;border-radius:50%;width:18px;height:18px;text-align:center;line-height:18px;margin-right:4px}.card2{display:flex;gap:18px;background:#1a1e24;border-radius:8px;margin:14px 0;padding:12px}.imgw{position:relative;flex:0 0 58%}.imgw img{width:100%;display:block;border-radius:4px}.txt{flex:1}.txt h4{margin:0 0 6px}.txt h4 small{color:#9aa3b2;font-weight:400}.mkr{position:absolute;width:24px;height:24px;margin:-12px 0 0 -12px;border-radius:50%;background:#e0a14b;color:#111;font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;border:2px solid #111;box-shadow:0 0 0 1px #fff}.leg{margin:4px 0 8px;padding-left:0;list-style:none;display:flex;flex-wrap:wrap;gap:4px 14px;font-size:13px}.leg li b{display:inline-block;background:#e0a14b;color:#111;border-radius:50%;width:18px;height:18px;text-align:center;line-height:18px;margin-right:4px}li{margin:4px 0}"""
JS = """const t=[...document.querySelectorAll('nav button')],s=[...document.querySelectorAll('section')];
function go(id){t.forEach(b=>b.classList.toggle('on',b.dataset.t==id));s.forEach(x=>x.classList.toggle('on',x.id==id));history.replaceState(null,'','#'+id)}
t.forEach(b=>b.onclick=()=>go(b.dataset.t));go(location.hash.slice(1)||'folyamat')"""
page = f"""<!DOCTYPE html><html lang=en><head><meta charset=utf-8><title>{e(P['cim'])} – production tracker</title><style>{CSS}</style></head><body>
<header><h1>{e(P['cim'])}</h1><div class=sub>{e(P['alcim'])} · updated: {e(P['frissitve'])}</div></header>
<div style='padding:0 28px 14px'><video controls src='ORLES_current.mp4' style='max-width:720px;width:100%'></video><br><small class=mut>The current film (fixed version). The original v6 and every detail are on the tabs.</small></div>
<nav><button data-t=folyamat>Process</button><button data-t=otlet>Idea</button><button data-t=terv>Shot plan</button><button data-t=storyboard>Storyboard</button><button data-t=hang>Sound & timing</button><button data-t=previz>Previz</button><button data-t=alapkep>Base images</button><button data-t=kulcskep>Key frames</button><button data-t=generalas>Generation</button><button data-t=javitas>Post-fix</button><button data-t=koltseg>Costs</button></nav>
<main><section id=folyamat>{folyamat_html}</section><section id=otlet>{otlet_html}</section><section id=terv>{terv_html}</section><section id=storyboard>{storyboard_html}</section><section id=hang>{hang_html}</section><section id=previz>{previz_html}</section><section id=alapkep>{alapkep_html}</section><section id=kulcskep>{kulcskep_html}</section><section id=generalas>{generalas_html}</section><section id=javitas>{jv_html}</section><section id=koltseg>{koltseg_html}</section></main>
<script>{JS}</script></body></html>"""
open(OUT + '/index.html', 'w').write(page)
print('done', OUT + '/index.html', 'planned total', round(terv_total, 2), 'retry', round(retry, 2))
