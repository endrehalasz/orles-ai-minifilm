# Final post-fix pass (free, ffmpeg): fog veil on the early part, iPhone-style focus slip, handheld shake over 0:13-2:04.
# usage: python3 fog_focus_shake.py in.mp4 out.mp4   (needs focus_pull.cmd next to it; frame numbers n/N are film frames)
import subprocess, sys, os
inp, out = sys.argv[1:3]; cmd = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'focus_pull.cmd')
A = "(0.24*clip((48-N)/24,0,1)*clip((N-12)/2,0,1))"        # fog veil strength per frame
E = "(clip((n-11)/4,0,1)*clip((62-n)/7,0,1))"            # shake envelope: full strength 0:14-2:07, eased in/out
fc = (f"[0:v]format=gbrp[v];color=c=0xD8E4E6:s=1920x1080:r=24:d=14,format=gbrp[c];"
      f"[v][c]blend=all_expr='A*(1-{A})+B*{A}':shortest=0,sendcmd=f={cmd},gblur=sigma=0.01:steps=2,format=yuv420p,"
      f"scale=w='trunc(iw*(1+0.028*{E})/2)*2':h='trunc(ih*(1+0.028*{E})/2)*2':eval=frame,"
      f"crop=1920:1080:x='(iw-1920)/2+{E}*(6.2*sin(n*2.1)+3.0*sin(n*5.3+1))':y='(ih-1080)/2+{E}*(6.2*cos(n*1.7)+3.0*sin(n*4.1+2))',format=yuv420p[o]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', inp, '-filter_complex', fc, '-map', '[o]', '-map', '0:a', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-c:a', 'copy', '-t', '13', out], check=True)
