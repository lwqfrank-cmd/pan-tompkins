import wfdb
import matplotlib.pyplot as plt

fs = 360          # samples per second
n = 10 * fs       # 10 seconds

rec = wfdb.rdrecord('100', pn_dir='mitdb', sampto=n)
ann = wfdb.rdann('100', 'atr', pn_dir='mitdb', sampto=n)

ecg = rec.p_signal[:, 0]              # first lead, in mV
time = [i / fs for i in range(n)]     # sample number to seconds

plt.figure(figsize=(14, 4))
plt.plot(time, ecg)
for s, label in zip(ann.sample, ann.symbol):
    plt.plot(s / fs, ecg[s], 'ro')
    plt.text(s / fs, ecg[s] + 0.1, label)
plt.xlabel('Time (s)')
plt.ylabel('ECG (mV)')
plt.title('MIT-BIH record 100, first 10 seconds')
plt.tight_layout()
plt.savefig('day2_ecg.png')
plt.show()