"""D3 leak (ml-training-recipe check, found 12-05-2026 11:08 PT; PREREG_NOTE_D3): 3 variation items are byte-identical to their own
original problem, which is in the training data. Variation scores are reported both ways: all items (preregistered) and leak-excluded."""
import hashlib, json
from pathlib import Path
DATA = Path("/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/data")
def _load():
    tr = {r["problem"].strip() for r in json.load(open(DATA / "Putnam_AXIOM_Original_v3.json"))}
    out = []
    for r in json.load(open(DATA / "Putnam-AXIOM_Variations_v4/test.json")):
        if r["problem"].strip() in tr:
            out.append({"set": int(r["variation"]), "id": f"{r['year']}_{r['id']}", "psha": hashlib.sha1(r["problem"].encode()).hexdigest()[:12]})
    return out
LEAK = _load()
LEAK_PSHA = {(x["set"], x["psha"]) for x in LEAK}
LEAK_ID = {(x["set"], x["id"]) for x in LEAK}
assert sorted(LEAK_ID) == [(1, "1970_A6"), (2, "1938_11"), (5, "1939_6_i")], LEAK_ID
