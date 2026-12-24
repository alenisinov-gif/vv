"""Synthesizes an original electronic music bed and UI sound effects. Usage: sound.py <assets_dir> <duration_s>"""
import sys, numpy as np, soundfile as sf
out, D = sys.argv[1], float(sys.argv[2]); SR = 44100
rng = np.random.default_rng(7)
def env(n, a=0.005, r=None):
    t = np.arange(n) / SR; e = np.minimum(1, t / a)
    return e * (np.exp(-t / r) if r else 1)
def tone(f, d, r=0.2, kind="sine"):
    n = int(d * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(np.full(n, f) if np.isscalar(f) else f) / SR
    w = np.sin(ph) if kind == "sine" else (2 * ((ph / (2 * np.pi)) % 1) - 1)
    return w * env(n, r=r)
def lp(x, k):  # one-pole lowpass
    y = np.empty_like(x); a = 0.0
    for i, v in enumerate(x): a += k * (v - a); y[i] = a
    return y
BPM = 104; beat = 60 / BPM; N = int(D * SR); mix = np.zeros(N)
def put(sig, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i < N: mix[i:j] += g * sig[:j - i]
kick_f = 110 * np.exp(-np.arange(int(0.25 * SR)) / SR / 0.05) + 42
kick = tone(kick_f, 0.25, r=0.12)
hat = lp(rng.standard_normal(int(0.05 * SR)), 0.9) * env(int(0.05 * SR), r=0.012)
hat = hat - lp(hat, 0.2)
chords = [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]]  # Am F G Em
m2f = lambda m: 440 * 2 ** ((m - 69) / 12)
bar = 4 * beat; t = 0.0; b = 0
while t < D:
    ch = chords[b % 4]
    for k in range(4):
        put(kick, t + k * beat, 0.55)
    for k in range(8):
        put(hat, t + k * beat / 2 + beat / 4, 0.10)
    for k in range(8):  # bass pulse 8ths
        put(lp(tone(m2f(ch[0] - 24), beat / 2 * 0.9, r=0.12, kind="saw"), 0.08), t + k * beat / 2, 0.20)
    for k in range(16):  # arp 16ths
        f = m2f(ch[k % 3] + 12 * (k // 3 % 2))
        put(tone(f, 0.18, r=0.06), t + k * beat / 4, 0.05)
    for f in ch:  # soft pad
        pad = lp(tone(m2f(f), bar, r=None, kind="saw"), 0.02) * np.sin(np.linspace(0, np.pi, int(bar * SR)))
        put(pad, t, 0.05)
    t += bar; b += 1
fade = np.ones(N); fi, fo = int(1.0 * SR), int(2.0 * SR)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
mix *= fade; mix /= np.max(np.abs(mix)) * 1.1
sf.write(f"{out}/music_bed.wav", mix.astype(np.float32), SR)
def save(name, x): sf.write(f"{out}/sfx_{name}.wav", (0.8 * x / np.max(np.abs(x))).astype(np.float32), SR)
save("blip", tone(1760, 0.09, r=0.025) + 0.5 * tone(2640, 0.09, r=0.015))
n = int(0.45 * SR); nz = rng.standard_normal(n); sweep = np.linspace(0.02, 0.35, n)
w = np.empty(n); a = 0.0
for i in range(n): a += sweep[i] * (nz[i] - a); w[i] = a
save("whoosh", w * np.sin(np.linspace(0, np.pi, n)) ** 2)
c = rng.standard_normal(int(0.03 * SR)) * env(int(0.03 * SR), a=0.0005, r=0.004); save("click", c + 0.4 * tone(900, 0.03, r=0.006))
save("pop", tone(np.linspace(500, 1100, int(0.12 * SR)), 0.12, r=0.04))
