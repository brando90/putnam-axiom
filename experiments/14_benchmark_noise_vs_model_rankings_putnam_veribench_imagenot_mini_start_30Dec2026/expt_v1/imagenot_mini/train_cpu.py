#!/usr/bin/env python3
"""ImageNot-mini-CPU: further-reduced CPU fallback of train.py (the GPU path is untouched).
Same recipe family and SAME per-arch optimizer/lr/wd as train.py (imports RECIPE/COMMON/build/gpu_aug from it), but:
  * resolution --res (default 32; 2x2 average pooling of the stored 64px uint8 arrays, rounded back to uint8),
  * a fixed train subset --ntrain_per_class (default 300; same images for every arch/seed, chosen with a fixed RNG, independent of --seed),
  * fewer epochs (--epochs), fp32 on CPU, torch threads from SLURM_CPUS_PER_TASK, whole dataset in RAM,
  * full 10,000-image test set (100/class), same order as the npz, so aggregate_rank.py works unchanged.
Output: {out}/{arch}_{dataset}_s{seed}.json and .npz (pred uint8, conf float16)  -- same schema as train.py."""
import argparse, json, math, os, time
import numpy as np
import torch, torch.nn as nn
import torchvision
import train as T            # same directory; reuses build / RECIPE / COMMON / gpu_aug (all device-agnostic)

NC = T.NC

def build_res(arch, res):
    """train.build() is written for 64px. At 32px only the shape-dependent heads need adjusting; everything else is unchanged."""
    m = T.build(arch)
    if res == 64: return m
    if arch == 'vgg11_bn':
        assert res == 32
        m.avgpool = nn.AdaptiveAvgPool2d(1); m.classifier[0] = nn.Linear(512, 4096)     # 32px -> 1x1 after 5 pools
    elif arch == 'vit_s8':
        from torchvision import models as tvm
        m = tvm.VisionTransformer(image_size=res, patch_size=8, num_layers=12, num_heads=6, hidden_dim=384, mlp_dim=1536, num_classes=NC)  # 16 tokens at 32px
    # alexnet/googlenet/resnets/densenet/mobilenet/efficientnet/convnext use adaptive pooling: fine as is.
    return m

def downsample(x, res):
    """x uint8 [N,64,64,3] -> uint8 [N,res,res,3] by integer-factor average pooling."""
    f = x.shape[1] // res
    if f == 1: return x
    out = np.empty((len(x), res, res, 3), np.uint8)
    for i in range(0, len(x), 5000):
        c = x[i:i + 5000].astype(np.float32).reshape(-1, res, f, res, f, 3).mean((2, 4))
        out[i:i + 5000] = np.rint(c).astype(np.uint8)
    return out

@torch.no_grad()
def evaluate(model, x, y, mean, std, bs=500):
    model.eval(); preds, confs = [], []
    for i in range(0, len(x), bs):
        xb = ((x[i:i + bs].float() / 255 - mean) / std).contiguous(memory_format=torch.channels_last)
        p = model(xb).float().softmax(1); c, k = p.max(1)
        preds.append(k); confs.append(c)
    pred = torch.cat(preds); conf = torch.cat(confs)
    return (pred == y).float().mean().item(), pred.numpy().astype(np.uint8), conf.numpy().astype(np.float16)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--arch', required=True); ap.add_argument('--dataset', required=True)
    ap.add_argument('--seed', type=int, default=0); ap.add_argument('--data_dir', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--epochs', type=int, default=15); ap.add_argument('--bs', type=int, default=T.COMMON['bs'])
    ap.add_argument('--res', type=int, default=32); ap.add_argument('--ntrain_per_class', type=int, default=300)
    ap.add_argument('--ntest_cap', type=int, default=0, help='0 = all (smoke/timing only)')
    ap.add_argument('--max_iters', type=int, default=0, help='timing only: stop after N iterations per epoch (result NOT valid)')
    ap.add_argument('--threads', type=int, default=int(os.environ.get('SLURM_CPUS_PER_TASK', os.cpu_count())))
    a = ap.parse_args()
    t_start = time.time(); torch.set_num_threads(a.threads)
    torch.manual_seed(a.seed); np.random.seed(a.seed)
    d = np.load(os.path.join(a.data_dir, a.dataset + '_64.npz'))
    xtr, ytr, xte, yte = d['xtr'], d['ytr'].astype(np.int64), d['xte'], d['yte'].astype(np.int64)
    sub = np.random.default_rng(12345)       # fixed subset: independent of arch, seed and (given the same npz layout) dataset
    keep = np.sort(np.concatenate([sub.permutation(np.where(ytr == c)[0])[:a.ntrain_per_class] for c in range(NC)]))
    xtr, ytr = downsample(xtr[keep], a.res), ytr[keep]
    if a.ntest_cap: xte, yte = xte[:a.ntest_cap], yte[:a.ntest_cap]
    xte = downsample(xte, a.res)
    to_t = lambda x: torch.from_numpy(x).permute(0, 3, 1, 2).contiguous()
    xtr, xte = to_t(xtr), to_t(xte); ytr_t = torch.from_numpy(ytr); yte_t = torch.from_numpy(yte)
    c = xtr.double() / 255; mean = c.mean((0, 2, 3)).float().view(1, 3, 1, 1); std = c.std((0, 2, 3)).float().view(1, 3, 1, 1); del c
    model = build_res(a.arch, a.res).to(memory_format=torch.channels_last)
    nparam = sum(p.numel() for p in model.parameters())
    rc = dict(T.RECIPE[a.arch])
    if rc['opt'] == 'sgd':
        opt = torch.optim.SGD([p for p in model.parameters() if p.requires_grad], lr=rc['lr'], momentum=T.COMMON['momentum'], weight_decay=rc['wd'], nesterov=True)
    else:
        dec = [p for n, p in model.named_parameters() if p.ndim > 1]; nodec = [p for n, p in model.named_parameters() if p.ndim <= 1]
        opt = torch.optim.AdamW([{'params': dec, 'weight_decay': rc['wd']}, {'params': nodec, 'weight_decay': 0.0}], lr=rc['lr'], betas=(0.9, 0.999))
    N = len(xtr); ipe = N // a.bs; total = ipe * a.epochs; warm = ipe * T.COMMON['warmup_epochs'] if a.epochs > 2 else 0
    def lr_at(it):
        if it < warm: return rc['lr'] * (it + 1) / warm
        return 0.5 * rc['lr'] * (1 + math.cos(math.pi * (it - warm) / max(1, total - warm)))
    crit = nn.CrossEntropyLoss(label_smoothing=T.COMMON['label_smoothing'])
    gen = torch.Generator(); gen.manual_seed(a.seed)
    log = []; it = 0; diverged = False
    for ep in range(a.epochs):
        model.train(); te = time.time(); perm = torch.randperm(N, generator=gen)
        tl = 0.0; tc = 0.0; nb = 0
        for b in range(ipe):
            if a.max_iters and b >= a.max_iters: break
            idx = perm[b * a.bs:(b + 1) * a.bs]
            xb = T.gpu_aug(xtr[idx].float() / 255, gen); xb = ((xb - mean) / std).contiguous(memory_format=torch.channels_last); yb = ytr_t[idx]
            for g in opt.param_groups: g['lr'] = lr_at(it)
            out = model(xb); loss = crit(out, yb)
            opt.zero_grad(set_to_none=True); loss.backward()
            if rc['opt'] == 'adamw': nn.utils.clip_grad_norm_(model.parameters(), T.COMMON['clip'])
            opt.step(); it += 1; nb += 1
            tl += loss.item(); tc += (out.argmax(1) == yb).float().mean().item()
        tl /= max(nb, 1); tc /= max(nb, 1)
        row = dict(epoch=ep + 1, train_loss=tl, train_acc_aug=tc, sec=time.time() - te, iters=nb, ipe=ipe)
        if (ep + 1) % 5 == 0 or ep + 1 == a.epochs:
            row['test_acc'] = evaluate(model, xte, yte_t, mean, std)[0]
        log.append(row); print(json.dumps(row), flush=True)
        if not math.isfinite(tl): diverged = True; break
    acc, pred, conf = evaluate(model, xte, yte_t, mean, std)
    tr_acc = evaluate(model, xtr[:5000], ytr_t[:5000], mean, std)[0]
    os.makedirs(a.out, exist_ok=True)
    base = os.path.join(a.out, f'{a.arch}_{a.dataset}_s{a.seed}')
    np.savez_compressed(base + '.npz', pred=pred, conf=conf)
    res = dict(arch=a.arch, dataset=a.dataset, seed=a.seed, test_acc=acc, train_acc_clean_first5k=tr_acc, n_train=int(N), n_test=int(len(xte)),
               epochs=a.epochs, diverged=diverged, n_params=nparam, variant='ImageNot-mini-CPU (reduced)', res=a.res, ntrain_per_class=a.ntrain_per_class,
               max_iters=a.max_iters, threads=a.threads, recipe=dict(rc, **{**T.COMMON, 'bs': a.bs, 'epochs': a.epochs, 'precision': 'fp32 CPU'}),
               host=os.uname().nodename, torch=torch.__version__, torchvision=torchvision.__version__, wall_seconds=time.time() - t_start, epoch_log=log)
    json.dump(res, open(base + '.json', 'w'), indent=1)
    print('RESULT', a.arch, a.dataset, a.seed, 'test_acc=%.4f' % acc, 'wall=%.0fs' % res['wall_seconds'], res['host'], flush=True)

if __name__ == '__main__':
    main()
