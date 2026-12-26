import wfdb

rec = wfdb.rdrecord('100', pn_dir='mitdb')
ann = wfdb.rdann('100', 'atr', pn_dir='mitdb')
print(rec.fs, rec.sig_name, len(ann.sample))
