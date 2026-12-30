#!/usr/bin/env python3
"""Build ImageNot-mini arrays (uint8, 64x64) on Sherlock.
  A = ImageNet-100 subset  (benjamin-paine/imagenet-1k-64x64, ungated; train + official validation)
  B = Places365-100 contrast set (ljnlonoljpiljm/places365-256px, ungated, resized to 64x64, concept-disjoint class names)
Per dataset: 100 classes, N_TRAIN train images/class (650: the smallest ImageNet class has 732 train images, minus 50 held out for test), N_TEST test images/class (equal sizes for A and B).
  ImageNet test = the 50 official validation images + 50 held-out train images per class (never trained on);
  Places test  = 100 held-out images per class from the HF 'train' split (that copy has no val split).
Output: $WORK/data/{imagenet100,places100}_64.npz with xtr,ytr,xte,yte (+ source row ids) and data/build_info.json
Usage: python prep_data.py --work /scratch/groups/sanmi/brando9/at4594 --classes meta/classes.json [--ntrain 1000 --ntest 100]"""
import argparse, io, json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import numpy as np
import pyarrow.parquet as pq
from PIL import Image

HF = 'https://huggingface.co/datasets/{repo}/resolve/main/{path}'
IN_REPO, PL_REPO = 'benjamin-paine/imagenet-1k-64x64', 'ljnlonoljpiljm/places365-256px'
IN_FILES = [f'data/train-0000{i}-of-00005.parquet' for i in range(5)] + ['data/validation-00000-of-00001.parquet']
PL_FILES = [f'data/train-{i:05d}-of-00039.parquet' for i in range(39)]

def valid(path):
    try:
        pq.ParquetFile(path).metadata.num_rows
        return True
    except Exception:
        return False

def fetch(args):
    repo, rel, dest = args
    if os.path.exists(dest) and valid(dest):
        return dest
    url = HF.format(repo=repo, path=rel)
    for attempt in range(6):
        r = subprocess.run(['curl', '-sS', '-L', '-f', '-C', '-', '--retry', '3', '-o', dest, url])
        if r.returncode == 0 and valid(dest):
            return dest
        time.sleep(5)
    raise RuntimeError('download failed ' + url)

def labels_of(path):
    return np.asarray(pq.read_table(path, columns=['label'])['label'].to_numpy(), dtype=np.int64)

def decode(b, size=64):
    im = Image.open(io.BytesIO(b)).convert('RGB')
    if im.size != (size, size):
        im = im.resize((size, size), Image.BOX)
    return np.asarray(im, dtype=np.uint8)

def extract(job):
    """job = (path, sorted row indices) -> (indices, uint8 array)"""
    path, rows = job
    pf = pq.ParquetFile(path)
    out = np.zeros((len(rows), 64, 64, 3), np.uint8)
    rows = np.asarray(rows)
    pos = 0; k = 0
    for g in range(pf.num_row_groups):
        n = pf.metadata.row_group(g).num_rows
        lo, hi = pos, pos + n
        sel = rows[(rows >= lo) & (rows < hi)]
        if len(sel):
            col = pf.read_row_group(g, columns=['image'])['image'].to_pylist()
            for r in sel:
                out[k] = decode(col[r - lo]['bytes']); k += 1
        pos = hi
    assert k == len(rows)
    return rows, out

def build(name, files, label_map, ntrain, ntest, extra_test, rngseed, work, nproc):
    """files: parquet paths; label_map: original label -> new 0..99; extra_test: dict path->array of rows forced into test"""
    t0 = time.time()
    per_file = [labels_of(f) for f in files]
    allrows = [(fi, ri, int(l)) for fi, ls in enumerate(per_file) for ri, l in enumerate(ls) if l in label_map]
    arr = np.array(allrows, dtype=np.int64)  # (file, row, label)
    rng = np.random.RandomState(rngseed)
    sel_tr, sel_te = [], []
    for c in sorted(label_map):
        pool = arr[arr[:, 2] == c]
        is_forced = np.array([f in extra_test for f in pool[:, 0]])
        forced = pool[is_forced]; rest = pool[~is_forced]
        rest = rest[rng.permutation(len(rest))]
        n_hold = ntest - len(forced)
        assert n_hold >= 0 and len(rest) >= n_hold + ntrain, (name, c, len(rest))
        sel_te.append(np.concatenate([forced, rest[:n_hold]])); sel_tr.append(rest[n_hold:n_hold + ntrain])
    sel_tr = np.concatenate(sel_tr); sel_te = np.concatenate(sel_te)
    print(name, 'selected', len(sel_tr), len(sel_te), 'labels pass1 %.0fs' % (time.time() - t0), flush=True)
    def run(sel):
        order = np.lexsort((sel[:, 1], sel[:, 0]))
        sel_o = sel[order]
        jobs = []
        for fi in np.unique(sel_o[:, 0]):
            jobs.append((files[fi], sel_o[sel_o[:, 0] == fi][:, 1].tolist()))
        x = np.zeros((len(sel_o), 64, 64, 3), np.uint8); k = 0
        with ProcessPoolExecutor(nproc) as ex:
            for rows, xs in ex.map(extract, jobs):
                x[k:k + len(rows)] = xs; k += len(rows)
        y = np.array([label_map[int(l)] for l in sel_o[:, 2]], dtype=np.int16)
        return x, y, sel_o
    xtr, ytr, str_ = run(sel_tr); xte, yte, ste = run(sel_te)
    perm = np.random.RandomState(1).permutation(len(xtr)); xtr, ytr, str_ = xtr[perm], ytr[perm], str_[perm]
    out = os.path.join(work, 'data', name + '_64.npz')
    np.savez(out, xtr=xtr, ytr=ytr, xte=xte, yte=yte, src_tr=str_, src_te=ste)
    print(name, 'saved', out, xtr.shape, xte.shape, 'class counts tr', np.bincount(ytr).min(), np.bincount(ytr).max(),
          'te', np.bincount(yte).min(), np.bincount(yte).max(), '%.0fs' % (time.time() - t0), flush=True)
    return {'train': list(xtr.shape), 'test': list(xte.shape), 'seconds': time.time() - t0}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--work', required=True); ap.add_argument('--classes', required=True)
    ap.add_argument('--ntrain', type=int, default=650); ap.add_argument('--ntest', type=int, default=100)
    ap.add_argument('--nproc', type=int, default=int(os.environ.get('SLURM_CPUS_PER_TASK', 4)))
    ap.add_argument('--only', default='', help='imagenet100 or places100')
    a = ap.parse_args()
    cl = json.load(open(a.classes))
    raw = os.path.join(a.work, 'raw'); os.makedirs(raw, exist_ok=True); os.makedirs(os.path.join(a.work, 'data'), exist_ok=True)
    info = {'ntrain_per_class': a.ntrain, 'ntest_per_class': a.ntest, 'classes_json': a.classes}
    if a.only in ('', 'imagenet100'):
        dl = [(IN_REPO, f, os.path.join(raw, 'in_' + os.path.basename(f))) for f in IN_FILES]
        with ThreadPoolExecutor(6) as ex: files = list(ex.map(fetch, dl))
        lm = {c: i for i, c in enumerate(sorted(cl['imagenet_idx']))}
        info['imagenet100'] = build('imagenet100', files, lm, a.ntrain, a.ntest, {len(files) - 1}, 0, a.work, a.nproc)
    if a.only in ('', 'places100'):
        dl = [(PL_REPO, f, os.path.join(raw, 'pl_' + os.path.basename(f))) for f in PL_FILES]
        with ThreadPoolExecutor(6) as ex: files = list(ex.map(fetch, dl))
        lm = {c: i for i, c in enumerate(sorted(cl['places_idx']))}
        info['places100'] = build('places100', files, lm, a.ntrain, a.ntest, set(), 0, a.work, a.nproc)
    json.dump(info, open(os.path.join(a.work, 'data', 'build_info_%s.json' % (a.only or 'all')), 'w'), indent=1)
    print('done', info)

if __name__ == '__main__':
    main()
