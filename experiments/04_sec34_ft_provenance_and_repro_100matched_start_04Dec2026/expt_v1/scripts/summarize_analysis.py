import json,sys
for fn in sys.argv[1:]:
    d=json.load(open(fn)); print("==",fn.rsplit("/",1)[1])
    r=lambda x:[round(y,1) for y in x]
    for c,v in d["cells"].items():
        ps=" ".join(f"{s['original']}/{s['variation']}" for s in v["per_seed_counts"].values())
        print(f"{c:9s} {ps:20s} O {v['original']['acc_mean_pct']:.1f} {r(v['original']['ci95_pct'])} V {v['variation']['acc_mean_pct']:.1f} {r(v['variation']['ci95_pct'])}")
    for c,v in d["gaps"].items():
        gb=v["gain_bootstrap"]; mc=v["mcnemar_after_vs_before_seed_majority_within_split"]
        print(f"  {c}: full={v['complete_100x3']} gainO {gb['original']['point']:.1f} {r(gb['original']['ci95'])} p={gb['original']['p_two_sided_boot_eq0']} | gainV {gb['variation']['point']:.1f} {r(gb['variation']['ci95'])} p={gb['variation']['p_two_sided_boot_eq0']} | gap {v['gap']['point']:.1f} {r(v['gap']['ci95'])} p={v['gap']['p_two_sided_boot_eq0']} | McN O n10/n01 {mc['original']['n10']}/{mc['original']['n01']} p={mc['original']['p_two_sided']:.3g} V {mc['variation']['n10']}/{mc['variation']['n01']} p={mc['variation']['p_two_sided']:.3g}")
    for k in d:
        if k not in ("cells","gaps","published"): print(" ",k,json.dumps(d[k])[:500])
