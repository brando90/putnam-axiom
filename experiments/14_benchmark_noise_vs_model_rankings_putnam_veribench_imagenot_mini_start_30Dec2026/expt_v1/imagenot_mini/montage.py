import sys, numpy as np
from PIL import Image
W = sys.argv[1]; cls = [0, 20, 40, 60, 80, 99]
for ds in ('imagenet100', 'places100'):
    d = np.load(f'{W}/data/{ds}_64.npz'); x, y = d['xtr'], d['ytr']
    rows = [np.concatenate([x[np.where(y == c)[0][i]] for i in range(8)], 1) for c in cls]
    Image.fromarray(np.concatenate(rows, 0)).save(f'{W}/data/montage_{ds}.jpg', quality=75)
