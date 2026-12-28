import wfdb
import numpy as np
import matplotlib.pyplot as plt

fs = 360
n = 3 * fs        # 3 seconds
N = 36             # how many samples to average

rec = wfdb.rdrecord('100', pn_dir='mitdb', sampto=n)
ecg = rec.p_signal[:, 0]
time = np.arange(n) / fs

smooth = np.convolve(ecg, np.ones(N) / N, mode='same')

plt.figure(figsize=(14, 4))
plt.plot(time, ecg, label='original')
plt.plot(time, smooth, label=f'average of {N}')
plt.xlabel('Time (s)')
plt.ylabel('ECG (mV)')
plt.legend()
plt.savefig(f'day3_smooth_{N}.png')
plt.show()