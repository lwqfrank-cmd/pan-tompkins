import wfdb
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
from scipy.signal import butter, filtfilt

fs = 360
n = 650000
width = 54        # samples, 150 ms

rec = wfdb.rdrecord('100', pn_dir='mitdb', sampto=n)
ecg = rec.p_signal[:, 0]
time = np.arange(n) / fs

b, a = butter(2, [5, 15], btype='bandpass', fs=fs)
filtered = filtfilt(b, a, ecg)
squared = np.diff(filtered) ** 2

humps = np.convolve(squared, np.ones(width) / width, mode='same')
candidates, _ = find_peaks(humps, distance=72)

SPKI = humps[:2 * fs].max()
NPKI = humps[:2 * fs].mean()

found = []
for position in candidates:
    height = humps[position]
    threshold = NPKI + 0.25 * (SPKI - NPKI)
    if height > threshold:
        found.append(position)
        SPKI = 0.875 * SPKI + 0.125 * height
    else:
        NPKI = 0.875 * NPKI + 0.125 * height

peaks = np.array(found)

ann = wfdb.rdann('100', 'atr', pn_dir='mitdb', sampto=n)

beat_symbols = 'NLRBAaJSVrFejnE/fQ'
true_beats = []
for position, symbol in zip(ann.sample, ann.symbol):
    if symbol in beat_symbols:
        true_beats.append(position)

TP = 0
for beat in true_beats:
    if np.any(np.abs(peaks - beat) <= 54):
        TP = TP + 1

FN = len(true_beats) - TP
FP = len(peaks) - TP

print('TP:', TP, 'FN:', FN, 'FP:', FP)
print('Sensitivity:', 100 * TP / (TP + FN))
print('PPV:', 100 * TP / (TP + FP))