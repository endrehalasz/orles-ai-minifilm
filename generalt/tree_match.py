# Foliage match (free, ffmpeg): from frame 42 (1:18) to frame 110 (4:14) the tree canopy gets the brightness/contrast of frame 110.
# usage: python3 tree_match.py in.mp4 out.mp4 [stats.json]   (stats = per-frame foliage mean/std measured on the input)
import subprocess, sys, json, math
inp, out = sys.argv[1:3]; W, H = 160, 270
raw = subprocess.run(['ffmpeg','-v','error','-i',inp,'-vf',f'crop=640:1080:0:0,scale={W}:{H}:flags=area','-pix_fmt','gray','-f','rawvideo','-frames:v','130','-'],capture_output=True).stdout
st = {}
for i in range(len(raw)//(W*H)):
    px = [p for p in raw[i*W*H:(i+1)*W*H] if p < 125]
    if len(px) > 500:
        m = sum(px)/len(px); st[i] = (m, math.sqrt(sum((p-m)**2 for p in px)/len(px)))
def sm(i, k):  # 5-frame moving average
    v = [st[j][k] for j in range(i-2, i+3) if j in st]; return sum(v)/len(v)
REF = 110; M110, S110 = sm(REF, 0), sm(REF, 1)
def smooth(x): x = min(max(x, 0), 1); return x*x*(3-2*x)
def s_of(n):   # how much of the match to apply
    if n < 26: return 0.0
    if n < 42: return smooth((n-26)/16)
    if n <= 110: return 1.0
    return smooth((122-n)/12) if n < 122 else 0.0
kf = list(range(14, 124, 3))
c0, c1 = {}, {}
for n in kf:
    m, s = sm(n, 0), sm(n, 1); a = s_of(n)
    M = m + (M110-m)*a; S = s + (S110-s)*a; g = S/s
    c0[n] = M - m*g; c1[n] = g - 1
def lerp(c):
    e = '0'
    for a, b in reversed(list(zip(kf, kf[1:]))):
        va, vb = c[a], c[b]
        e = f"if(lt(N,{b}),{va:.4f}+({vb:.4f}-{va:.4f})*(N-{a})/{b-a},{e})"
    return f"if(lt(N,{kf[0]}),0,{e})"
C0, C1 = lerp(c0), lerp(c1)
W_ = "clip((130-lum(X,Y))/25,0,1)"
fc = (f"[0:v]split[a][b];[b]crop=640:1080:0:0,format=yuv420p,geq=lum='lum(X,Y)+{W_}*(({C0})+({C1})*lum(X,Y))':cb='cb(X,Y)':cr='cr(X,Y)'[t];"
      f"[a][t]overlay=0:0:format=yuv420,format=yuv420p[v]")
open('/tmp/tree_match_graph.txt','w').write(fc)
subprocess.run(['ffmpeg','-v','error','-y','-i',inp,'-filter_complex_script','/tmp/tree_match_graph.txt','-map','[v]','-map','0:a','-c:v','libx264','-crf','12','-preset','slow','-c:a','copy',out], check=True)
print('ok', M110, S110)
