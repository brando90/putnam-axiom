"""Builds a SYNTHETIC results dir (fake models; accuracy A->B roughly linear + noise) to test aggregate_rank.py. Not real data."""
import json, os, sys, numpy as np
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(0); NC = 100
archs = ['alexnet', 'vgg11_bn', 'resnet18', 'resnet50', 'densenet121', 'mobilenet_v3_large', 'efficientnet_b0', 'convnext_tiny', 'vit_s8']
base = dict(zip(archs, [0.40, 0.50, 0.58, 0.62, 0.63, 0.56, 0.60, 0.66, 0.55]))
for ds, shift in (('imagenet100', 0.0), ('places100', -0.12)):
    y = np.repeat(np.arange(NC), 100); rng.shuffle(y); np.save(os.path.join(out, f'test_labels_{ds}.npy'), y.astype(np.int16))
    for a in archs:
        for s in range(3):
            acc = base[a] + shift + rng.normal(0, 0.006); ok = rng.random(len(y)) < acc
            wrong = (y + 1 + (rng.integers(0, 3, len(y)) * (rng.random(len(y)) < 0.6))) % NC  # errors cluster on 3 neighbours
            wrong = np.where(wrong == y, (y + 1) % NC, wrong); pred = np.where(ok, y, wrong).astype(np.uint8)
            np.savez_compressed(os.path.join(out, f'{a}_{ds}_s{s}.npz'), pred=pred, conf=np.zeros(len(y), np.float16))
            json.dump({'arch': a, 'dataset': ds, 'seed': s, 'test_acc': float((pred == y).mean()), 'diverged': False}, open(os.path.join(out, f'{a}_{ds}_s{s}.json'), 'w'))
