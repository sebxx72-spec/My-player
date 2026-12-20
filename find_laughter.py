import sys, json, numpy as np, subprocess, onnxruntime as ort
D = sys.argv.pop(1)  # folder holding Xenova/ast-finetuned-audioset-10-10-0.4593: config.json, onnx/model_quantized.onnx
cfg = json.load(open(D + "/config.json")); labels = cfg["id2label"]
L = [int(i) for i, n in labels.items() if n in ("Laughter","Giggle","Snicker","Belly laugh","Chuckle, chortle","Baby laughter")]
C = [int(i) for i, n in labels.items() if n in ("Cheering","Applause","Crowd")]

def _melbank(n=128, nfft=512, sr=16000, lo=20.0):
    hi = sr/2; mel = lambda f: 1127*np.log(1+f/700)
    ml, mh = mel(lo), mel(hi); d = (mh-ml)/(n+1)
    fm = mel(np.arange(nfft//2)*sr/nfft)
    W = np.zeros((n, nfft//2+1))
    for m in range(n):
        l, c, r = ml+m*d, ml+(m+1)*d, ml+(m+2)*d
        up = (fm-l)/(c-l); dn = (r-fm)/(r-c)
        W[m,:nfft//2] = np.maximum(0, np.minimum(up, dn))
    return W
MB = _melbank()
WINF = (0.5 - 0.5*np.cos(2*np.pi*np.arange(400)/399))**0.85
def fbank(x):
    n = 1 + (len(x)-400)//160
    if n < 1: x = np.pad(x, (0, 400-len(x))); n = 1
    idx = np.arange(400)[None,:] + 160*np.arange(n)[:,None]
    fr = x[idx].astype(np.float64)
    fr = fr - fr.mean(1, keepdims=True)
    fr = np.concatenate([fr[:, :1]*(1-0.97), fr[:, 1:] - 0.97*fr[:, :-1]], 1)
    fr = fr*WINF
    sp = np.abs(np.fft.rfft(fr, 512))**2
    m = np.log(np.maximum(sp @ MB.T, np.finfo(np.float32).eps))
    m = m[:1024]
    if len(m) < 1024: m = np.pad(m, ((0, 1024-len(m)), (0, 0)))
    return ((m - (-4.2677393)) / (4.5689974*2)).astype(np.float32)[None]
sess = ort.InferenceSession(D + "/onnx/model_quantized.onnx", providers=["CPUExecutionProvider"])
inp = sess.get_inputs()[0].name
WIN, HOP, SR = 4.0, 2.0, 16000
for path in sys.argv[1:]:
    a = subprocess.run(["ffmpeg","-loglevel","error","-i",path,"-vn","-ac","1","-ar","16000","-f","f32le","-"], capture_output=True).stdout
    a = np.frombuffer(a, dtype=np.float32)
    rows = []
    for s in np.arange(0, len(a)/SR - 1, HOP):
        chunk = a[int(s*SR):int((s+WIN)*SR)]
        x = fbank(chunk)
        p = 1/(1+np.exp(-sess.run(None, {inp: x})[0][0]))
        rows.append((float(s), float(p[L].max()), float(p[C].max())))
    np.save(path + ".laugh.npy", np.array(rows))
    top = sorted(rows, key=lambda r: -r[1])[:12]
    print(path.split('/')[-1], "dur", round(len(a)/SR), "| top laughter:", " ".join(f"{int(t)//60}:{int(t)%60:02d}={l:.2f}" for t, l, c in sorted(top)))
