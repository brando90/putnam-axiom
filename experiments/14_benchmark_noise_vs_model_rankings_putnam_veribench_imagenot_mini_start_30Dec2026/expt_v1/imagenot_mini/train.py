#!/usr/bin/env python3
"""ImageNot-mini: train ONE (arch, dataset, seed) from scratch on 64x64 images, write JSON + test predictions.
Scaled-down analog of Salaudeen & Hardt (2404.02112): same recipe family per architecture on both datasets.
Data: uint8 npz from prep_data.py (xtr,ytr,xte,yte), kept on the GPU; augmentation (random-resized-crop + flip) on GPU.
Output: {out}/{arch}_{dataset}_s{seed}.json and .npz (pred uint8, conf float16 per test image, in the npz's test order)."""
import argparse, json, math, os, time
import numpy as np
import torch, torch.nn as nn, torch.nn.functional as F
import torchvision
from torchvision import models as tvm

NC = 100

def build(arch, nc=NC):
    if arch == 'alexnet':
        m = tvm.alexnet(num_classes=nc)
        m.features[0] = nn.Conv2d(3, 64, 5, 1, 2)          # 64px input: stride-1 stem (orig 11x11 stride 4)
    elif arch == 'vgg11_bn':
        m = tvm.vgg11_bn(num_classes=nc)
        m.avgpool = nn.AdaptiveAvgPool2d(2)                 # 64px -> 2x2 after 5 pools (orig 7x7)
        m.classifier[0] = nn.Linear(512 * 2 * 2, 4096)
    elif arch in ('resnet18', 'resnet50'):
        m = getattr(tvm, arch)(num_classes=nc)
        m.conv1 = nn.Conv2d(3, 64, 3, 1, 1, bias=False)     # 3x3 stride-1 stem, keep maxpool -> 32x32 at layer1
    elif arch == 'densenet121':
        m = tvm.densenet121(num_classes=nc)
        m.features.conv0 = nn.Conv2d(3, 64, 3, 1, 1, bias=False)
    elif arch == 'mobilenet_v3_large':
        m = tvm.mobilenet_v3_large(num_classes=nc)
        m.features[0][0].stride = (1, 1)                    # stem stride 2 -> 1
    elif arch == 'efficientnet_b0':
        m = tvm.efficientnet_b0(num_classes=nc)
        m.features[0][0].stride = (1, 1)
    elif arch == 'convnext_tiny':
        m = tvm.convnext_tiny(num_classes=nc)
        m.features[0][0] = nn.Conv2d(3, 96, 2, 2)           # patchify stem 4x4/4 -> 2x2/2 (32x32 tokens map)
    elif arch == 'vit_s8':
        m = tvm.VisionTransformer(image_size=64, patch_size=8, num_layers=12, num_heads=6, hidden_dim=384,
                                  mlp_dim=1536, num_classes=nc)   # ViT-Small, patch 8, 64px -> 64 tokens
    elif arch == 'googlenet':
        m = tvm.googlenet(num_classes=nc, aux_logits=False, init_weights=True, transform_input=False)
        m.conv1.conv = nn.Conv2d(3, 64, 3, 1, 1, bias=False)
    else:
        raise ValueError(arch)
    return m

# per-architecture optimizer family, following the torchvision reference recipes the paper starts from
# (SGD for the classic CNNs; AdamW for ViT/ConvNeXt) but with ONE common short budget for every arch.
RECIPE = {
 'alexnet':            dict(opt='sgd',   lr=0.01,  wd=1e-4),
 'vgg11_bn':           dict(opt='sgd',   lr=0.01,  wd=1e-4),
 'resnet18':           dict(opt='sgd',   lr=0.1,   wd=1e-4),
 'resnet50':           dict(opt='sgd',   lr=0.1,   wd=1e-4),
 'densenet121':        dict(opt='sgd',   lr=0.1,   wd=1e-4),
 'googlenet':          dict(opt='sgd',   lr=0.05,  wd=1e-4),
 'mobilenet_v3_large': dict(opt='sgd',   lr=0.1,   wd=4e-5),
 'efficientnet_b0':    dict(opt='sgd',   lr=0.1,   wd=4e-5),
 'convnext_tiny':      dict(opt='adamw', lr=1e-3,  wd=0.05),
 'vit_s8':             dict(opt='adamw', lr=1e-3,  wd=0.05),
}
COMMON = dict(epochs=30, bs=256, warmup_epochs=2, label_smoothing=0.1, momentum=0.9, clip=1.0,
              sched='linear warmup + cosine to 0, per-iteration', aug='random-resized-crop(scale 0.35-1, ratio 3/4-4/3) + hflip',
              precision='bf16 autocast if sm>=80; fp16 autocast+GradScaler if sm70/75; fp32 on Pascal', extras='no mixup/cutmix/EMA/RA-sampler, no early stopping, final-epoch model evaluated')

def gpu_aug(x, gen):
    """x float [B,3,64,64] in [0,1]; batched random resized crop (bilinear) + horizontal flip via affine grid."""
    B = x.shape[0]; dev = x.device
    area = torch.empty(B, device=dev).uniform_(0.35, 1.0, generator=gen)
    logr = torch.empty(B, device=dev).uniform_(math.log(3 / 4), math.log(4 / 3), generator=gen)
    r = torch.exp(logr)
    w = torch.sqrt(area * r).clamp(max=1.0); h = torch.sqrt(area / r).clamp(max=1.0)   # fractions of full width/height
    cx = (torch.rand(B, device=dev, generator=gen) * 2 - 1) * (1 - w)
    cy = (torch.rand(B, device=dev, generator=gen) * 2 - 1) * (1 - h)
    flip = (torch.rand(B, device=dev, generator=gen) < 0.5).float() * 2 - 1
    theta = torch.zeros(B, 2, 3, device=dev)
    theta[:, 0, 0] = w * flip; theta[:, 0, 2] = cx; theta[:, 1, 1] = h; theta[:, 1, 2] = cy
    grid = F.affine_grid(theta, x.shape, align_corners=False)
    return F.grid_sample(x, grid, mode='bilinear', padding_mode='reflection', align_corners=False)

@torch.no_grad()
def evaluate(model, x, y, mean, std, amp_dtype, bs=500):
    model.eval(); preds, confs = [], []
    for i in range(0, len(x), bs):
        xb = ((x[i:i + bs].float() / 255 - mean) / std).contiguous(memory_format=torch.channels_last)
        with torch.autocast('cuda', dtype=amp_dtype, enabled=amp_dtype is not None):
            lg = model(xb)
        p = lg.float().softmax(1); c, k = p.max(1)
        preds.append(k); confs.append(c)
    pred = torch.cat(preds); conf = torch.cat(confs)
    return (pred == y).float().mean().item(), pred.cpu().numpy().astype(np.uint8), conf.cpu().numpy().astype(np.float16)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--arch', required=True); ap.add_argument('--dataset', required=True)
    ap.add_argument('--seed', type=int, default=0); ap.add_argument('--data_dir', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--epochs', type=int, default=COMMON['epochs']); ap.add_argument('--bs', type=int, default=COMMON['bs'])
    ap.add_argument('--ntrain_per_class', type=int, default=0, help='0 = all (smoke tests only)')
    ap.add_argument('--ntest_cap', type=int, default=0, help='0 = all (smoke tests only)')
    ap.add_argument('--lr_mult', type=float, default=1.0, help='debug only; recorded in the JSON')
    ap.add_argument('--device', default='cuda')
    a = ap.parse_args()
    t_start = time.time()
    torch.manual_seed(a.seed); np.random.seed(a.seed)
    dev = torch.device(a.device)
    d = np.load(os.path.join(a.data_dir, a.dataset + '_64.npz'))
    xtr, ytr, xte, yte = d['xtr'], d['ytr'].astype(np.int64), d['xte'], d['yte'].astype(np.int64)
    if a.ntrain_per_class:
        keep = np.concatenate([np.where(ytr == c)[0][:a.ntrain_per_class] for c in range(NC)]); xtr, ytr = xtr[keep], ytr[keep]
    if a.ntest_cap:
        xte, yte = xte[:a.ntest_cap], yte[:a.ntest_cap]
    to_gpu = lambda x: torch.from_numpy(x).permute(0, 3, 1, 2).contiguous().to(dev)
    xtr, xte = to_gpu(xtr), to_gpu(xte); ytr_t = torch.from_numpy(ytr).to(dev); yte_t = torch.from_numpy(yte).to(dev)
    s1 = torch.zeros(3, device=dev, dtype=torch.float64); s2 = torch.zeros(3, device=dev, dtype=torch.float64)
    for i in range(0, len(xtr), 5000):   # chunked per-channel mean/std of the TRAIN set (memory-safe on small GPUs)
        c = xtr[i:i + 5000].double() / 255; s1 += c.sum((0, 2, 3)); s2 += (c * c).sum((0, 2, 3))
    cnt = len(xtr) * xtr.shape[2] * xtr.shape[3]; m = s1 / cnt; sd = (s2 / cnt - m * m).sqrt()
    mean, std = m.float().view(1, 3, 1, 1), sd.float().view(1, 3, 1, 1)
    cc = torch.cuda.get_device_capability(dev)[0]
    sm80 = cc >= 8
    amp_dtype = torch.bfloat16 if sm80 else (torch.float16 if cc >= 7 else None)   # Pascal (sm_6x): fp32, fp16 is slow there
    scaler = torch.amp.GradScaler('cuda', enabled=(cc == 7))
    model = build(a.arch).to(dev).to(memory_format=torch.channels_last)
    nparam = sum(p.numel() for p in model.parameters())
    rc = dict(RECIPE[a.arch]); rc['lr'] *= a.lr_mult
    if rc['opt'] == 'sgd':
        decay = [p for p in model.parameters() if p.requires_grad]
        opt = torch.optim.SGD(decay, lr=rc['lr'], momentum=COMMON['momentum'], weight_decay=rc['wd'], nesterov=True)
    else:
        dec = [p for n, p in model.named_parameters() if p.ndim > 1]; nodec = [p for n, p in model.named_parameters() if p.ndim <= 1]
        opt = torch.optim.AdamW([{'params': dec, 'weight_decay': rc['wd']}, {'params': nodec, 'weight_decay': 0.0}], lr=rc['lr'], betas=(0.9, 0.999))
    N = len(xtr); ipe = N // a.bs; total = ipe * a.epochs; warm = ipe * COMMON['warmup_epochs'] if a.epochs > 2 else 0
    def lr_at(it):
        if it < warm: return rc['lr'] * (it + 1) / warm
        return 0.5 * rc['lr'] * (1 + math.cos(math.pi * (it - warm) / max(1, total - warm)))
    crit = nn.CrossEntropyLoss(label_smoothing=COMMON['label_smoothing'])
    gen = torch.Generator(device=dev); gen.manual_seed(a.seed)
    log = []; it = 0; diverged = False
    for ep in range(a.epochs):
        model.train(); te = time.time(); perm = torch.randperm(N, device=dev, generator=gen)
        tl = torch.zeros((), device=dev); tc = torch.zeros((), device=dev)
        for b in range(ipe):
            idx = perm[b * a.bs:(b + 1) * a.bs]
            xb = gpu_aug(xtr[idx].float() / 255, gen); xb = ((xb - mean) / std).contiguous(memory_format=torch.channels_last); yb = ytr_t[idx]
            for g in opt.param_groups: g['lr'] = lr_at(it)
            with torch.autocast('cuda', dtype=amp_dtype or torch.float16, enabled=amp_dtype is not None):
                out = model(xb); loss = crit(out.float(), yb)
            opt.zero_grad(set_to_none=True)
            scaler.scale(loss).backward()
            if rc['opt'] == 'adamw':
                scaler.unscale_(opt); nn.utils.clip_grad_norm_(model.parameters(), COMMON['clip'])
            scaler.step(opt); scaler.update(); it += 1
            tl += loss.detach(); tc += (out.argmax(1) == yb).float().mean()
        tl = (tl / ipe).item(); tc = (tc / ipe).item()
        row = dict(epoch=ep + 1, train_loss=tl, train_acc_aug=tc, sec=time.time() - te)
        if (ep + 1) % 5 == 0 or ep + 1 == a.epochs:
            row['test_acc'] = evaluate(model, xte, yte_t, mean, std, amp_dtype)[0]
        log.append(row); print(json.dumps(row), flush=True)
        if not math.isfinite(tl): diverged = True; break
    acc, pred, conf = evaluate(model, xte, yte_t, mean, std, amp_dtype)
    tr_acc = evaluate(model, xtr[:10000], ytr_t[:10000], mean, std, amp_dtype)[0]
    os.makedirs(a.out, exist_ok=True)
    base = os.path.join(a.out, f'{a.arch}_{a.dataset}_s{a.seed}')
    np.savez_compressed(base + '.npz', pred=pred, conf=conf)
    res = dict(arch=a.arch, dataset=a.dataset, seed=a.seed, test_acc=acc, train_acc_clean_first10k=tr_acc, n_train=int(N), n_test=int(len(xte)),
               epochs=a.epochs, diverged=diverged, n_params=nparam, recipe=dict(rc, **{**COMMON, 'bs': a.bs, 'epochs': a.epochs}, lr_mult=a.lr_mult),
               gpu=torch.cuda.get_device_name(dev), torch=torch.__version__, torchvision=torchvision.__version__,
               wall_seconds=time.time() - t_start, epoch_log=log)
    json.dump(res, open(base + '.json', 'w'), indent=1)
    print('RESULT', a.arch, a.dataset, a.seed, 'test_acc=%.4f' % acc, 'wall=%.0fs' % res['wall_seconds'], res['gpu'], flush=True)

if __name__ == '__main__':
    main()
