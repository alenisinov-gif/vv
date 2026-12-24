# Original ambient pad: slow Cmaj7-Am9-Fmaj7-G6sus chords, soft attack, gentle chorus + sparkle bells; deterministic.
import numpy as np, soundfile as sf, sys
sr=44100; dur=float(sys.argv[2]); n=int(sr*dur); t=np.arange(n)/sr
def note(m): return 440*2**((m-69)/12)
chords=[[48,55,64,71,76],[45,52,60,67,71],[41,48,57,64,69],[43,50,59,62,67]]
seg=8.0; out=np.zeros(n)
for i in range(int(np.ceil(dur/seg))+1):
    c=chords[i%4]; s0=i*seg-1.5; s1=s0+seg+3
    a=int(max(0,s0)*sr); b=int(min(dur,s1)*sr)
    if a>=b: continue
    tt=t[a:b]-s0; L=seg+3
    env=np.clip(tt/2.5,0,1)*np.clip((L-tt)/2.5,0,1); env=env**1.5
    for k,m in enumerate(c):
        f=note(m)
        for det in (-0.12,0,0.12):
            out[a:b]+=env*np.sin(2*np.pi*f*(1+det/100)*t[a:b]+k)*(0.10 if m<50 else 0.06)
# sparkle: soft bell every 2 s on chord tones (pentatonic), seeded
rng=np.random.default_rng(7); bells=[72,74,76,79,81,84]
for j in np.arange(1.0,dur-1,2.0):
    f=note(int(rng.choice(bells))); a=int(j*sr); b=min(n,a+int(3*sr)); tt=t[a:b]-j
    out[a:b]+=0.05*np.sin(2*np.pi*f*t[a:b])*np.exp(-tt*1.6)
# simple feedback-delay reverb
d=int(0.23*sr); y=out.copy()
for k in range(1,7): y[d*k:]+=out[:-d*k]*(0.45**k)
# fade in/out, normalize
fade=np.minimum(1,np.minimum(t/1.5,(dur-t)/2.5)); y*=np.clip(fade,0,1)
y/=np.max(np.abs(y))+1e-9; y*=0.5
st=np.stack([y,np.roll(y,int(0.012*sr))],1)
sf.write(sys.argv[1],st,sr)
