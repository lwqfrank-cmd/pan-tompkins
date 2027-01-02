import wfdb
import numpy as np
from scipy.signal import butter, filtfilt, find_peaks

fs = 360

def detect(ecg):
    b, a = butter(2, [5, 15], btype='bandpass', fs=fs)
    filtered = filtfilt(b, a, ecg)
    squared = np.diff(filtered) ** 2
    humps = np.convolve(squared, np.ones(54) / 54, mode='same')
    candidates, _ = find_peaks(humps, distance=72)
    SPKI = humps[:2 * fs].max()
    NPKI = humps[:2 * fs].mean()
    found = []
    last = 0
    for position in candidates:
        if position - last > 1.5 * fs:
            SPKI = SPKI / 2
            NPKI = NPKI / 2
            last = position
        height = humps[position]
        if height > NPKI + 0.25 * (SPKI - NPKI):
            found.append(position)
            SPKI = 0.875 * SPKI + 0.125 * height
            last = position
        else:
            NPKI = 0.875 * NPKI + 0.125 * height
    return np.array(found)

wfdb.dl_database('mitdb', 'mitdb')   # download once

total_TP = 0
total_FN = 0
total_FP = 0
results = []
for name in wfdb.get_record_list('mitdb'):
    rec = wfdb.rdrecord('mitdb/' + name)
    ann = wfdb.rdann('mitdb/' + name, 'atr')
    if 'MLII' in rec.sig_name:
        channel = rec.sig_name.index('MLII')
    else:
        channel = 0
    peaks = detect(rec.p_signal[:, channel])

    TP = 0
    total = 0
    for position, symbol in zip(ann.sample, ann.symbol):
        if symbol in 'NLRBAaJSVrFejnE/fQ':
            total = total + 1
            if np.any(np.abs(peaks - position) <= 54):
                TP = TP + 1

    FN = total - TP
    FP = len(peaks) - TP
    print(name, 'TP:', TP, 'FN:', FN, 'FP:', FP)
    results.append((FN + FP, name, FN, FP))
    total_TP = total_TP + TP
    total_FN = total_FN + FN
    total_FP = total_FP + FP

print('Sensitivity:', 100 * total_TP / (total_TP + total_FN))
print('PPV:', 100 * total_TP / (total_TP + total_FP))
results.sort(reverse=True)
print('Worst 5 records:')
for errors, name, FN, FP in results[:5]:
    print(name, 'FN:', FN, 'FP:', FP)