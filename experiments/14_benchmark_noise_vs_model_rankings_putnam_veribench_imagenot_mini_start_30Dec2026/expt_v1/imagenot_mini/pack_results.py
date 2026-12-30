#!/usr/bin/env python3
"""Runs on Sherlock. Packs every finished run into a small bundle (get is ~21 kB/chunk):
  bundle/bundle_preds.npz (key '{arch}_{ds}_s{seed}' -> uint8 test predictions), bundle/bundle_runs.json (per-run JSON without epoch_log),
  bundle/bundle_epochlogs.json, bundle/test_labels_{ds}.npy.   Usage: python pack_results.py WORK [RESULTS_SUBDIR=results [BUNDLE_SUBDIR=bundle]]"""
import glob, json, os, sys
import numpy as np
W = sys.argv[1]; res = os.path.join(W, sys.argv[2] if len(sys.argv) > 2 else 'results'); out = os.path.join(W, sys.argv[3] if len(sys.argv) > 3 else 'bundle'); os.makedirs(out, exist_ok=True)
preds, runs, logs = {}, [], {}
for f in sorted(glob.glob(os.path.join(res, '*.json'))):
    j = json.load(open(f)); k = os.path.basename(f)[:-5]
    logs[k] = j.pop('epoch_log', None); runs.append(j); preds[k] = np.load(f[:-5] + '.npz')['pred'].astype(np.uint8)
np.savez_compressed(os.path.join(out, 'bundle_preds.npz'), **preds)
json.dump(runs, open(os.path.join(out, 'bundle_runs.json'), 'w')); json.dump(logs, open(os.path.join(out, 'bundle_epochlogs.json'), 'w'))
for ds in ('imagenet100', 'places100'):
    d = np.load(os.path.join(W, 'data', ds + '_64.npz')); np.save(os.path.join(out, f'test_labels_{ds}.npy'), d['yte'].astype(np.uint8))
print('packed', len(runs), 'runs')
