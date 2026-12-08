# Calm original music bed for long-form episodes: slow Am-F-C-G pad, soft pulse, no echo/delay. Deterministic.
import numpy as np, soundfile as sf, sys
out_path, dur = sys.argv[1], float(sys.argv[2]); sr = 44100; n = int(sr * dur); t = np.arange(n) / sr
note = lambda m: 440 * 2 ** ((m - 69) / 12)
chords = [[45, 52, 57, 60, 64], [41, 48, 53, 57, 60], [48, 55, 60, 64, 67], [43, 50, 55, 59, 62]]
seg = 6.0; out = np.zeros(n)
for i in range(int(np.ceil(dur / seg)) + 1):
    c = chords[i % 4]; s0 = i * seg - 1.0; a = int(max(0, s0) * sr); b = int(min(dur, s0 + seg + 2) * sr)
    if a >= b: continue
    tt = t[a:b] - s0; env = (np.clip(tt / 1.8, 0, 1) * np.clip((seg + 2 - tt) / 1.8, 0, 1)) ** 1.5
    for k, m in enumerate(c):
        for det in (-0.1, 0.1):
            out[a:b] += env * np.sin(2 * np.pi * note(m) * (1 + det / 100) * t[a:b] + k) * (0.09 if m < 50 else 0.05)
# soft low pulse on each beat (72 bpm) keeps it moving without drums
beat = 60 / 72
for j in np.arange(0.5, dur - 0.5, beat):
    a = int(j * sr); b = min(n, a + int(0.5 * sr)); tt = t[a:b] - j
    out[a:b] += 0.05 * np.sin(2 * np.pi * 55 * t[a:b]) * np.exp(-tt * 7)
fade = np.clip(np.minimum(t / 2.0, (dur - t) / 3.0), 0, 1); out *= fade
out /= np.max(np.abs(out)) + 1e-9; out *= 0.5
sf.write(out_path, np.stack([out, np.roll(out, int(0.008 * sr))], 1), sr)
