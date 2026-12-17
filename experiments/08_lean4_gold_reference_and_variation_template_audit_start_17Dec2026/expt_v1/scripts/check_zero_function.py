#!/usr/bin/env python3
"""Independent exact check of the omitted zero-function case, 12-17-2026."""
import json
import sympy as sp

x, y = sp.symbols('x y', real=True)
f = sp.Lambda(x, sp.Integer(0))
residual = sp.simplify(f(sp.sqrt(x*x + y*y)) - f(x)*f(y))
gold_at_zero = f(1) ** sp.Integer(0)
assert residual == 0
assert f(0) == 0 and gold_at_zero == 1
print(json.dumps({
    'case': '1947_2 zero function at x=0',
    'sympy_version': sp.__version__,
    'functional_equation_residual': str(residual),
    'actual_value': str(f(0)), 'gold_value_with_totalized_power': str(gold_at_zero),
    'outcome': 'counterexample',
    'cases_executed': 1, 'invalid': 0, 'skipped': 0,
    'caveat': 'Lean and SymPy totalize 0^0 as 1; under the source solution convention it is undefined. Either way the unqualified boxed answer omits the zero branch. Continuity of the constant function is proved in Lean.'
}, indent=2))
