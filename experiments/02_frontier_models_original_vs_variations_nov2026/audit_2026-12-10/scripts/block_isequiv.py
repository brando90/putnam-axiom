def _depth0_split(s: str, sep: str) -> List[str]:
    """Split s on `sep` only where brace/paren/bracket depth is 0."""
    parts, depth, cur = [], 0, []
    for ch in s:
        if ch in "{([":
            depth += 1
        elif ch in "})]":
            depth = max(0, depth - 1)
        if ch == sep and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur))
    return parts


def _top_level_list(s: str) -> Optional[List[str]]:
    """'(a,b,c)' / '[a,b]' / 'a,b' -> ['a','b','c'] (top level only); None if s is not a list."""
    s = s.strip()
    if len(s) >= 2 and s[0] in "([" and s[-1] in ")]" and _depth0_split(s[1:-1], ",")[1:]:
        inner = s[1:-1]
        # make sure the opening bracket closes at the very end, not earlier, e.g. "(a)+(b,c)"
        depth = 0
        for i, ch in enumerate(s):
            depth += ch in "([{"
            depth -= ch in ")]}"
            if depth == 0 and i < len(s) - 1:
                return None
        return _depth0_split(inner, ",")
    parts = _depth0_split(s, ",")
    return parts if len(parts) > 1 else None


_CONSTANT_LETTERS = {"e", "i"}  # parse_latex may turn these into E / I instead of Symbols


def _parse_complete(s: str, parsed) -> bool:
    """parse_latex silently drops everything after the first thing it cannot parse (e.g. 'P(e=81)+1' -> P).
    Detect that: letters of the text that the parsed object lost, or an '=' that left no relation behind."""
    if "=" in s and not parsed.atoms(sympy.core.relational.Relational):
        return False
    text = re.sub(r"\\[A-Za-z]+", "", s)
    lost = set(re.findall(r"[A-Za-z]", text)) - {str(x) for x in parsed.free_symbols} - _CONSTANT_LETTERS
    # letters of bound variables (sum / product / integral indices) legitimately disappear
    if lost and re.search(r"\\(?:sum|prod|int|lim)", s):
        return True
    return not lost


def _is_equiv_expr(x1: str, x2: str) -> bool:
    try:
        parsed_x1 = parse_latex(x1)
        parsed_x2 = parse_latex(x2)
    except Exception:
        eval_logger.debug(f"couldn't parse one of {x1} or {x2}")
        return False
    if not (_parse_complete(x1, parsed_x1) and _parse_complete(x2, parsed_x2)):
        return False  # only an exact normalised-string match (checked by the caller) can pass
    # An equation/relation key: equal if both are equations whose (lhs - rhs) agree up to a nonzero constant factor.
    if isinstance(parsed_x1, sympy.Eq) and isinstance(parsed_x2, sympy.Eq):
        try:
            d1 = parsed_x1.lhs - parsed_x1.rhs
            d2 = parsed_x2.lhs - parsed_x2.rhs
            if sympy.simplify(d1 - d2) == 0:
                return True
            ratio = sympy.simplify(d1 / d2)
            return bool(ratio.is_number and ratio != 0)
        except Exception:
            return False
    if not (isinstance(parsed_x1, sympy.Expr) and isinstance(parsed_x2, sympy.Expr)):
        return False  # relations / booleans: only exact normalised-string equality counts (checked by the caller)
    try:
        diff = parsed_x1 - parsed_x2
    except TypeError:
        eval_logger.debug(f"couldn't subtract {x1} and {x2}")
        return False
    try:
        return bool(sympy.simplify(diff) == 0)
    except ValueError:
        eval_logger.debug(f"Had some trouble simplifying when comparing {x1} and {x2}")
        return False


def _equiv_inner(x1: str, x2: str) -> bool:
    if not x1 or not x2:
        return False
    if x1 == x2:
        return True
    l1, l2 = _top_level_list(x1), _top_level_list(x2)
    if l1 is not None or l2 is not None:
        if l1 is None or l2 is None or len(l1) != len(l2):
            return False
        return all(_equiv_inner(a, b) for a, b in zip(l1, l2))
    if _is_equiv_expr(x1, x2):
        return True
    # A model answer written as "h_0/r_0 = 2\\sqrt{5}/5" against a key with no "=": compare the value right of the last
    # depth-0 "=" (what Minerva did for every answer). Never applied when the key itself is an equation.
    p1, p2 = _depth0_split(x1, "="), _depth0_split(x2, "=")
    if len(p1) > 1 and len(p2) == 1:
        return p1[-1] == x2 or _is_equiv_expr(p1[-1], x2)
    return False


def is_equiv(x1: str, x2: str) -> bool:
    """
    x1 and x2 are normalized latex strings.
    v2 (2026-12-10 audit): an answer equal to the key as a normalised string always passes (a key can no longer fail
    against itself); tuples/lists are compared element by element; equations compare up to a constant factor;
    relations and unparseable text are never decided by SymPy's difference, so garbage cannot pass as 'key + 1'.
    """
    try:
        with timeout(seconds=5):
            return _equiv_inner(x1, x2)
    except TimeoutError:
        eval_logger.debug(f"Timed out comparing {x1} and {x2}")
        return False
    except ImportError as e:
        eval_logger.error(e)
        raise
    except Exception as e:
        eval_logger.debug(f"Failed comparing {x1} and {x2} with {e}")
        return False
