"""One-time extraction from the earlier, ignored worker log. Stored receipt is portable."""
from inventory import v1
import hashlib,json,re
path=v1/'logs/lean_gold_check/pilot32_lean_and_independent_checks.log'
lines=[line.split(' problems=',1)[0] for line in path.read_text().splitlines()
       if re.search(r'\[(PASSED|FAILED)\] P\d\d_\S+ \([0-9.]+s\) cmd=',line)]
assert len(lines)==75 and all('lean_check.py' in s and s.startswith('[2026-12-17T') for s in lines)
print(json.dumps({'source':str(path.relative_to(v1)),'source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                  'primary_invocations':lines},indent=1))
