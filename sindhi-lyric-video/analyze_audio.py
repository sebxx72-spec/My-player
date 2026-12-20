"""Song ka per-frame loudness + spectrum nikaalta hai (audio-reactive ring ke liye).
Usage: python3 analyze_audio.py assets/song.wav build/audio.js 30
"""
import json, subprocess, sys
import numpy as np

wav, out, fps = sys.argv[1], sys.argv[2], int(sys.argv[3])
SR = 22050
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", str(SR),
                      "-f", "s16le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
hop = SR // fps
n = len(x) // hop
win = 2048
bands = 48
edges = np.geomspace(60, 9000, bands + 1)
freqs = np.fft.rfftfreq(win, 1 / SR)
hann = np.hanning(win)
rms, spec = [], []
for i in range(n):
    c = i * hop + hop // 2
    seg = x[max(0, c - win // 2): c + win // 2]
    seg = np.pad(seg, (0, win - len(seg)))
    rms.append(float(np.sqrt(np.mean(seg ** 2))))
    mag = np.abs(np.fft.rfft(seg * hann))
    spec.append([float(np.log1p(mag[(freqs >= lo) & (freqs < hi)].mean() if ((freqs >= lo) & (freqs < hi)).any() else 0))
                 for lo, hi in zip(edges[:-1], edges[1:])])
rms = np.array(rms); spec = np.array(spec)
rms = rms / (np.percentile(rms, 98) + 1e-9)
spec = spec / (np.percentile(spec, 98, axis=0) + 1e-9)
# halka smoothing taake ring kaanpe nahi
k = np.array([0.25, 0.5, 0.25])
rms = np.convolve(rms, k, "same")
spec = np.apply_along_axis(lambda v: np.convolve(v, k, "same"), 0, spec)
# beat/onset: loudness ka tez izafa
on = np.maximum(0, np.diff(rms, prepend=rms[0]))
on = on / (np.percentile(on, 99) + 1e-9)
data = {"fps": fps, "rms": np.clip(rms, 0, 1.3).round(3).tolist(),
        "onset": np.clip(on, 0, 1).round(3).tolist(),
        "spec": np.clip(spec, 0, 1.3).round(2).tolist()}
open(out, "w").write("window.AUDIO=" + json.dumps(data, separators=(",", ":")) + ";")
print("frames", n)
