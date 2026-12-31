import wfdb
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt

fs = 360
n = 5 * fs
width = 54        # samples, 150 ms

rec = wfdb.rdrecord('100', pn_dir='mitdb', sampto=n)
ecg = rec.p_signal[:, 0]
time = np.arange(n) / fs

b, a = butter(2, [5, 15], btype='bandpass', fs=fs)
filtered = filtfilt(b, a, ecg)
squared = np.diff(filtered) ** 2

humps = np.convolve(squared, np.ones(width) / width, mode='same')

plt.figure(figsize=(14, 6))
plt.subplot(2, 1, 1)
plt.plot(time[1:], squared)
plt.title('Squared')
plt.subplot(2, 1, 2)
plt.plot(time[1:], humps)
plt.title(f'Averaged over {width} samples')
plt.tight_layout()
plt.savefig(f'day6_width_{width}.png')
plt.show()