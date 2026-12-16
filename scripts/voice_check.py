#!/usr/bin/env python3
"""Log voice consistency for TTS chunks against one reference take. LOG ONLY: act on wrong words and audible faults, not on numbers.
Needs: pip install speechbrain torchaudio librosa ; whisper.cpp for transcripts (optional).
Usage: python3 voice_check.py reference.wav chunks_dir [--script script.tsv]   (script.tsv: chunk_name<TAB>text)
Outputs voice_check.tsv: chunk, ecapa_distance (same speaker < ~0.25), median_f0, f0_vs_ref_%, words_missing"""
import sys, os, csv, argparse, subprocess, difflib, re
import numpy as np, librosa, torch
from speechbrain.inference.speaker import EncoderClassifier
ap = argparse.ArgumentParser(); ap.add_argument("ref"); ap.add_argument("chunks"); ap.add_argument("--script")
ap.add_argument("--whisper", help="path to whisper-cli"); ap.add_argument("--model"); ap.add_argument("--lang", default="en")
a = ap.parse_args()
enc = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir=os.path.expanduser("~/.cache/ecapa"))
def emb(p):
    y, _ = librosa.load(p, sr=16000); return enc.encode_batch(torch.tensor(y).unsqueeze(0)).squeeze()
def f0(p):
    y, sr = librosa.load(p, sr=16000); f, vflag, _ = librosa.pyin(y, fmin=60, fmax=400, sr=sr); f = f[~np.isnan(f)]
    return float(np.median(f)) if len(f) else float("nan")
script = {}
if a.script:
    for row in csv.reader(open(a.script, encoding="utf-8"), delimiter="\t"):
        if len(row) >= 2: script[row[0]] = row[1]
R, Rf = emb(a.ref), f0(a.ref)
norm = lambda t: re.findall(r"\w+", t.lower())
with open("voice_check.tsv", "w", encoding="utf-8", newline="") as out:
    w = csv.writer(out, delimiter="\t"); w.writerow(["chunk", "ecapa_distance", "median_f0", "f0_vs_ref_%", "words_missing"])
    for n in sorted(os.listdir(a.chunks)):
        if not n.lower().endswith(".wav"): continue
        p = os.path.join(a.chunks, n); d = 1 - float(torch.nn.functional.cosine_similarity(emb(p), R, dim=0)); mf = f0(p)
        miss = ""
        stem = os.path.splitext(n)[0]
        if a.whisper and a.model and stem in script:
            txt = subprocess.run([a.whisper, "-m", a.model, "-l", a.lang, "-nt", "-np", "-f", p], capture_output=True, text=True).stdout
            sm = difflib.SequenceMatcher(None, norm(script[stem]), norm(txt))
            miss = " ".join(w_ for tag, i1, i2, _, _ in sm.get_opcodes() if tag in ("delete", "replace") for w_ in norm(script[stem])[i1:i2])
        w.writerow([n, f"{d:.3f}", f"{mf:.1f}", f"{(mf/Rf-1)*100:+.1f}", miss])
print("wrote voice_check.tsv  (re-voice only rows with missing words or audible problems)")
