"""Synthesizes a low ambient drone bed and paper-motion SFX (click, whoosh, pop, snap, ding, tick). Usage: sound.py <assets_dir> <duration_s>"""
import sys, numpy as np, soundfile as sf
out, D = sys.argv[1], float(sys.argv[2]); SR = 44100; rng = np.random.default_rng(11)
def lp(x, k):
    y = np.empty_like(x); a = 0.0
    for i, v in enumerate(x): a += k * (v - a); y[i] = a
    return y
t = np.arange(int(D * SR)) / SR
def saw(f): return 2 * ((t * f) % 1) - 1
drone = sum(saw(f) for f in (55, 55.4, 82.4, 110.3)) / 4
drone = lp(drone, 0.01) * (0.75 + 0.25 * np.sin(2 * np.pi * t / 8))
pulse = np.sin(2 * np.pi * 220 * t) * (np.sin(2 * np.pi * t * 0.5) > 0.97) * 0.0  # placeholder off
air = lp(rng.standard_normal(len(t)), 0.03) * 0.15
mix = drone + air + pulse
f = np.ones(len(t)); fi, fo = int(1.2 * SR), int(1.5 * SR); f[:fi] = np.linspace(0, 1, fi); f[-fo:] = np.linspace(1, 0, fo)
mix = mix * f; mix /= np.abs(mix).max() * 1.1
sf.write(f"{out}/music_drone.wav", mix.astype(np.float32), SR)
def env(n, a=0.002, r=0.05): u = np.arange(n) / SR; return np.minimum(1, u / a) * np.exp(-u / r)
def tone(f0, d, r):
    n = int(d * SR); fr = np.full(n, f0) if np.isscalar(f0) else f0
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(n, r=r)
def save(n, x): sf.write(f"{out}/sfx_{n}.wav", (0.8 * x / np.abs(x).max()).astype(np.float32), SR)
n = int(0.035 * SR); save("click", rng.standard_normal(n) * env(n, a=0.0004, r=0.005) + 0.5 * tone(700, 0.035, 0.008))
n = int(0.4 * SR); nz = rng.standard_normal(n); k = np.linspace(0.03, 0.3, n); w = np.empty(n); a = 0.0
for i in range(n): a += k[i] * (nz[i] - a); w[i] = a
save("whoosh", w * np.sin(np.linspace(0, np.pi, n)) ** 2)
save("pop", tone(np.linspace(420, 900, int(0.11 * SR)), 0.11, 0.035))
n = int(0.12 * SR); save("snap", rng.standard_normal(n) * env(n, a=0.0002, r=0.012) + tone(np.linspace(1600, 300, n), 0.12, 0.02))
save("ding", tone(1318.5, 0.9, 0.3) + 0.5 * tone(1975.5, 0.9, 0.2))
save("tick", tone(2400, 0.02, 0.004))
