import sys, torch; torch.set_num_threads(1)
sys.path.insert(0, '.')
from train import build, RECIPE
for a in RECIPE:
    m = build(a); m.train(); x = torch.randn(4, 3, 64, 64)
    y = m(x); y.sum().backward()
    print(a, tuple(y.shape), sum(p.numel() for p in m.parameters()) // 1000, 'k params', flush=True)
