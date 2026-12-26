import wfdb
from collections import Counter

ann = wfdb.rdann('100', 'atr', pn_dir='mitdb')
print(Counter(ann.symbol))