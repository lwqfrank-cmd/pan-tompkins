import wfdb
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt

fs = 360
n = 5 * fs        # 5 seconds
low = 5           # Hz
high = 15         # Hz

rec = wfdb.rdrecord('100', pn_dir='mitdb', sampto=n)
ecg = rec.p_signal[:, 0]
time = np.arange(n) / fs

b, a = butter(2, [low, high], btype='bandpass', fs=fs)
filtered = filtfilt(b, a, ecg)

plt.figure(figsize=(14, 4))
plt.plot(time, ecg, label='original')
plt.plot(time, filtered, label=f'{low}-{high} Hz')
plt.xlabel('Time (s)')
plt.ylabel('ECG (mV)')
plt.legend()
plt.savefig(f'day4_bandpass_{low}_{high}.png')
plt.show()