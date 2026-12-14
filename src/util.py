import logging
import re
import signal
import threading
import time
import sympy
from sympy import simplify, sympify, pretty
from sympy.core.relational import Relational as SympyRelational
from sympy.logic.boolalg import BooleanAtom as SympyBoolean
from sympy.parsing.latex import parse_latex
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication,
    convert_xor
)
from typing import Any, Dict, List, Optional

eval_logger = logging.getLogger(__name__)

try:
    from latex2sympy2_extended import NormalizationConfig
    from math_verify import (
        LatexExtractionConfig,
        parse as mv_parse,
        verify as mv_verify,
    )
    from math_verify.errors import TimeoutException as MathVerifyTimeoutException

    _HAS_MATH_VERIFY = True
except ImportError:
    NormalizationConfig = None
    LatexExtractionConfig = None
    mv_parse = None
    mv_verify = None
    MathVerifyTimeoutException = TimeoutError
    _HAS_MATH_VERIFY = False

def simplify_frac(answer):
    pattern = re.compile(r'\\frac\{(.*?)\}\{(.*?)\}')
    
    # Function to replace each match
    def replacer(match):
        numerator = match.group(1)
        denominator = match.group(2)
        return f'({numerator}) / ({denominator})'

    # Perform the replacement
    return re.sub(pattern, replacer, answer)

def simplify_power(answer):
    # This pattern matches the base and exponent parts of the power expression
    pattern = re.compile(r'(\w+|\(.+?\))\^{([^{}]+)}')
    
    def replacer(match):
        base = match.group(1)
        exponent = match.group(2)
        
        # Wrap base in parentheses if it's not a single word character
        if not re.fullmatch(r'\w+', base):
            base = f'({base})'
        
        # Wrap exponent in parentheses if it's not a single word character
        if not re.fullmatch(r'\w+', exponent):
            exponent = f'({exponent})'
        
        return f'{base}^{exponent}'
    
    return re.sub(pattern, replacer, answer)


def simplify_sqrt(expression):
    # Define the regular expression pattern for \sqrt{X}
    pattern = re.compile(r'\\sqrt\{(.*?)\}')
    
    # Function to replace each match
    def replacer(match):
        content = match.group(1)
        return f'sqrt({content})'
    
    # Perform the replacement
    replaced_expression = re.sub(pattern, replacer, expression)
    
    return replaced_expression

def simplify_algebra(answer, verbose = False):
    try:
        answer = pretty(simplify(sympify(parse_expr(answer, transformations = "all"))), use_unicode = False)
    except:
        if verbose: print("Unable to reduce algebraically:", answer)
    return answer

def parse_answer(answer, verbose = False):
    ret = answer
    answer = answer.lower()
    answer = simplify_algebra(answer, verbose)
    answer = simplify_frac(answer)
    answer = simplify_sqrt(answer)
    answer = simplify_power(answer)
    answer = answer.replace('\\log', 'log')
    answer = answer.replace('\\pi', 'pi')
    answer = answer.replace('\\ln', 'ln')

    try:
        transformations = (
            standard_transformations +
            (implicit_multiplication,
            convert_xor)
        )
        ret = parse_expr(answer, transformations=transformations)
    except:
        if verbose: print("Unsuccessful Parsing:", answer)
    return ret


def simplify_answer(answer, verbose = False):
    answer = parse_answer(answer, verbose)
    try:
        answer = simplify(answer)
    except:
        if verbose: print("Unable to simplify:", answer)
    
    return answer
    

def first_boxed_only_string(string: str) -> Optional[str]:
    idx = string.find("\\boxed")
    if "\\boxed " in string:
        return "\\boxed " + string.split("\\boxed ")[-1].split("$")[0]
    if idx < 0:
        idx = string.rfind("\\fbox")
        if idx < 0:
            return None

    i = idx
    right_brace_idx = None
    num_left_braces_open = 0
    while i < len(string):
        if string[i] == "{":
            num_left_braces_open += 1
        if string[i] == "}":
            num_left_braces_open -= 1
            if num_left_braces_open == 0:
                right_brace_idx = i
                break
        i += 1

    if right_brace_idx is None:
        retval = None
    else:
        retval = string[idx : right_brace_idx + 1]
    return retval


def get_unnormalized_boxed_answer(text: str) -> str:
    INVALID_ANSWER = "[invalidanswer]"
    end_seq = "I hope it is correct."
    text += end_seq
    match = re.search(
        r"Final Answer: The final answer is(.*?). I hope it is correct.",
        # r"Final Answer: The final answer is(.*?).",
        text,
    )
    if match:
        return match.group(1).strip()
    else:
        return INVALID_ANSWER


class timeout:
    """Thread-safe SIGALRM timeout that preserves prior signal handlers and outer deadlines."""

    def __init__(self, seconds=1, error_message="Timeout"):
        self.seconds = seconds
        self.error_message = error_message
        self._active = False
        self._prev_handler = None
        self._prev_timer = (0.0, 0.0)
        self._entered_at = 0.0

    def handle_timeout(self, signum, frame):
        raise TimeoutError(self.error_message)

    def __enter__(self):
        if threading.current_thread() is threading.main_thread():
            self._prev_handler = signal.getsignal(signal.SIGALRM)
            self._prev_timer = signal.getitimer(signal.ITIMER_REAL)
            self._entered_at = time.monotonic()
            signal.signal(signal.SIGALRM, self.handle_timeout)
            eff = float(self.seconds)
            if self._prev_timer[0] > 0.0:
                eff = min(eff, self._prev_timer[0])
            signal.setitimer(signal.ITIMER_REAL, eff)
            self._active = True
        return self

    def __exit__(self, type, value, traceback):
        if self._active:
            signal.setitimer(signal.ITIMER_REAL, 0.0)
            signal.signal(signal.SIGALRM, self._prev_handler)
            prev_rem, prev_int = self._prev_timer
            if prev_rem > 0.0:
                elapsed = time.monotonic() - self._entered_at
                rem = max(0.001, prev_rem - elapsed)
                signal.setitimer(signal.ITIMER_REAL, rem, prev_int)
            self._active = False


def _is_escaped(s: str, pos: int) -> bool:
    bs = 0
    k = pos - 1
    while k >= 0 and s[k] == "\\":
        bs += 1
        k -= 1
    return (bs % 2) == 1


def _match_brace_group(
    s: str, open_idx: int, open_ch: str = "{", close_ch: str = "}"
) -> Optional[int]:
    depth = 0
    i = open_idx
    while i < len(s):
        ch = s[i]
        if ch == open_ch and not _is_escaped(s, i):
            depth += 1
        elif ch == close_ch and not _is_escaped(s, i):
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return None


def _split_top_level(s: str, sep: str) -> List[str]:
    parts: List[str] = []
    cur: List[str] = []
    depth = 0
    i = 0
    while i < len(s):
        ch = s[i]
        if not _is_escaped(s, i):
            if ch in "{([":
                depth += 1
            elif ch in "})]":
                depth = max(0, depth - 1)
            elif depth == 0 and ch == sep:
                if sep == "=" and (
                    (i > 0 and s[i - 1] in "<>!")
                    or (i + 1 < len(s) and s[i + 1] == "=")
                ):
                    pass
                else:
                    parts.append("".join(cur))
                    cur = []
                    i += 1
                    continue
        cur.append(ch)
        i += 1
    parts.append("".join(cur))
    return parts


def strip_thinking_trace(text: str) -> str:
    """Strip <think>...</think> reasoning traces while preserving raw 4-shot answer-first stutter.

    - First removes all matched `<think>...</think>` pairs so interleaved verification blocks
      never wipe an earlier valid answer.
    - If an unmatched `</think>` remains (prompt-opened `<think>`), takes only the post-`</think>`
      text (stripping any trailing unclosed `<think>`), preserving pre-`</think>` text ONLY when
      the entire prefix is a standalone boxed answer with optional punctuation (raw 4-shot
      `ck800` stutter such as `'\\boxed{9}.\\n</think>\\n\\nLet\\'s think step by step.'`).
    """
    if not isinstance(text, str):
        return ""
    stripped = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    if "</think>" in stripped:
        before_last, after_last = stripped.rsplit("</think>", 1)
        if "<think>" in after_last:
            after_last = after_last.split("<think>", 1)[0]
        after_clean = after_last.strip()
        has_answer_after = (
            last_boxed_only_string(after_clean) is not None
            or get_unnormalized_answer(after_clean) != "[invalidanswer]"
        )
        if has_answer_after:
            return after_clean
        # Raw 4-shot answer-first stutter ONLY: prefix consists solely of a boxed answer (+ punctuation)
        if "<think>" not in before_last:
            boxed_pre = last_boxed_only_string(before_last)
            if boxed_pre is not None:
                remainder = before_last.replace(boxed_pre, "", 1)
                if re.fullmatch(r"[\s\$.,;:!]*", remainder):
                    return before_last.strip()
        return after_clean
    if "<think>" in stripped:
        return stripped.split("<think>", 1)[0].strip()
    return stripped.strip() if stripped != text else text


def _normalize_boxed_for_math_verify(boxed_str: str) -> str:
    if boxed_str.startswith("\\fbox{") and boxed_str.endswith("}"):
        return "\\boxed{" + boxed_str[len("\\fbox{") :]
    if boxed_str.startswith("\\boxed "):
        return "\\boxed{" + boxed_str[len("\\boxed ") :].strip() + "}"
    return boxed_str


def _prepare_gold_for_math_verify(gold: str) -> str:
    boxed = last_boxed_only_string(gold)
    if boxed is not None:
        return _normalize_boxed_for_math_verify(boxed)
    return f"\\boxed{{{gold}}}"


def _is_nonzero_constant_diff(diff: Any) -> bool:
    """Return True iff `diff` has no free symbols and is provably nonzero beyond float roundoff."""
    if diff.free_symbols or not getattr(diff, "is_number", False):
        return False
    if diff == 0:
        return False
    try:
        val = complex(diff.evalf())
        if abs(val) < 1e-9:
            return False
    except Exception:
        pass
    return True


def _is_contradictory_equality(obj: Any) -> bool:
    """Return True if a parsed SymPy object (or conjunction) is provably contradictory."""
    if obj is sympy.false:
        return True
    non_alg = (sympy.Set, SympyRelational, SympyBoolean)
    if isinstance(obj, sympy.And):
        if any(_is_contradictory_equality(arg) for arg in obj.args):
            return True
        # Check contradictory variable assignments across conjuncts, e.g. Eq(x, 1) & Eq(x, 2)
        assigned: Dict[Any, List[Any]] = {}
        for arg in obj.args:
            if isinstance(arg, sympy.Equality):
                if isinstance(arg.lhs, sympy.Symbol) and not isinstance(arg.rhs, non_alg):
                    assigned.setdefault(arg.lhs, []).append(arg.rhs)
                elif isinstance(arg.rhs, sympy.Symbol) and not isinstance(arg.lhs, non_alg):
                    assigned.setdefault(arg.rhs, []).append(arg.lhs)
        for vals in assigned.values():
            for i in range(len(vals)):
                for j in range(i + 1, len(vals)):
                    try:
                        with timeout(seconds=1):
                            diff = sympy.simplify(vals[i] - vals[j])
                        if _is_nonzero_constant_diff(diff):
                            return True
                    except Exception:
                        continue
        return False
    if isinstance(obj, sympy.Equality):
        if isinstance(obj.lhs, non_alg) or isinstance(obj.rhs, non_alg):
            return False
        try:
            with timeout(seconds=1):
                diff = sympy.simplify(obj.lhs - obj.rhs)
            if _is_nonzero_constant_diff(diff):
                return True
        except Exception:
            return False
    return False


def _has_contradictory_chain(raw_expr: str) -> bool:
    """Return True if an expression contains a provably contradictory equation chain or conjunction."""
    non_alg = (sympy.Set, SympyRelational, SympyBoolean)

    # First check explicit logical conjunctions (\land / \wedge) for contradictory assignments (e.g. x=1 \land x=2)
    conj_parts = re.split(r"\\(?:land|wedge)(?![a-zA-Z])", raw_expr)
    if len(conj_parts) > 1:
        assigned: Dict[Any, List[Any]] = {}
        for cp in conj_parts:
            if _has_contradictory_chain(cp):
                return True
            eq_segs = _split_top_level(cp, "=")
            if len(eq_segs) == 2:
                try:
                    with timeout(seconds=1):
                        p_l = parse_latex(_normalize_segment(eq_segs[0]))
                        p_r = parse_latex(_normalize_segment(eq_segs[1]))
                    if isinstance(p_l, sympy.Symbol) and not isinstance(p_r, non_alg):
                        assigned.setdefault(p_l, []).append(p_r)
                    elif isinstance(p_r, sympy.Symbol) and not isinstance(p_l, non_alg):
                        assigned.setdefault(p_r, []).append(p_l)
                except Exception:
                    continue
        for vals in assigned.values():
            for i in range(len(vals)):
                for j in range(i + 1, len(vals)):
                    try:
                        with timeout(seconds=1):
                            diff = sympy.simplify(vals[i] - vals[j])
                        if _is_nonzero_constant_diff(diff):
                            return True
                    except Exception:
                        continue
        return False

    # Split on top-level commas, semicolons, and \text{and} so multi-root lists (x=1, x=2 or x=1, y=2)
    # are validated per clause rather than concatenated into a false chain.
    clause_str = re.sub(r",?\s*\\text\{\s*and\s*\}", ",", raw_expr)
    clauses: List[str] = []
    for c_part in _split_top_level(clause_str, ";"):
        clauses.extend(_split_top_level(c_part, ","))

    for clause in clauses:
        segs = _split_top_level(clause, "=")
        if len(segs) <= 1:
            continue
        parsed: List[Any] = []
        for seg in segs:
            cleaned = _normalize_segment(seg)
            if not cleaned:
                parsed.append(None)
                continue
            try:
                with timeout(seconds=1):
                    p = parse_latex(cleaned)
                if isinstance(p, non_alg):
                    p = None
            except Exception:
                p = None
            parsed.append(p)
        for i in range(len(parsed)):
            if parsed[i] is None:
                continue
            for j in range(i + 1, len(parsed)):
                if parsed[j] is None:
                    continue
                try:
                    with timeout(seconds=1):
                        diff = sympy.simplify(parsed[i] - parsed[j])
                    if _is_nonzero_constant_diff(diff):
                        return True
                except Exception:
                    continue
    return False


def score_math_verify(
    candidate: str,
    gold: str,
    *,
    require_boxed: bool = True,
) -> int:
    """Score candidate against gold using math_verify with Rylan Schaeffer & Brando Miranda's fixes.

    - Preserves \\boxed{...} on gold (EleutherAI/lm-evaluation-harness#3210, #3259).
    - Disables lossy unit-stripping in math_verify so multi-variable sums (e.g. a + b + c + d)
      are not truncated to 'a + b +'.
    - Strips <think>...</think> traces without resurrecting rejected reasoning guesses.
    - Unwraps \\fbox{...} into \\boxed{...}.
    - Rejects contradictory equations, chains, and conjunctions (e.g., 2=3, 2=3=4, x=x+1, x=1 \\land x=2).
    - When require_boxed=True (RylanSchaeffer/KoyejoLab-Test-Set-Contam-Generative-Evals@db75c5f2),
      requires a \\boxed{...}/\\fbox{...} or explicit Final Answer template so raw prose
      does not trigger bare-number false positives.
    """
    if not _HAS_MATH_VERIFY:
        raise ImportError(
            "math_verify is required for score_math_verify; install `math-verify[antlr4_11_0]`."
        )
    if not isinstance(candidate, str) or not isinstance(gold, str):
        return 0

    cleaned = strip_thinking_trace(candidate)
    gold_wrapped = _prepare_gold_for_math_verify(gold)

    boxed_pred = last_boxed_only_string(cleaned)
    if boxed_pred is not None:
        pred_wrapped = _normalize_boxed_for_math_verify(boxed_pred)
    elif require_boxed:
        unnorm = get_unnormalized_answer(cleaned)
        if unnorm == "[invalidanswer]" or not unnorm.strip():
            return 0
        pred_wrapped = f"\\boxed{{{unnorm.strip().rstrip('.')}}}"
    else:
        pred_wrapped = cleaned

    if pred_wrapped.startswith(("\\boxed{", "\\fbox{", "\\boxed ")):
        try:
            raw_inner = remove_boxed(pred_wrapped)
            if "=" in raw_inner and _has_contradictory_chain(raw_inner):
                return 0
        except Exception:
            pass

    try:
        extraction_cfg = [
            LatexExtractionConfig(
                boxed_match_priority=0,
                normalization_config=NormalizationConfig(basic_latex=True, units=False, malformed_operators=True, nits=True, boxed="all", equations=False),
            )
        ]
        parsed_gold = mv_parse(gold_wrapped, extraction_config=extraction_cfg)
        if not parsed_gold:
            parsed_gold = mv_parse(gold_wrapped)
        parsed_pred = mv_parse(pred_wrapped, extraction_config=extraction_cfg)
        if not parsed_pred and not require_boxed:
            parsed_pred = mv_parse(pred_wrapped)
        if not parsed_gold or not parsed_pred:
            return 0
        if any(_is_contradictory_equality(x) for x in parsed_pred):
            return 0
        return int(bool(mv_verify(parsed_gold, parsed_pred)))
    except (MathVerifyTimeoutException, TimeoutError, Exception) as exc:
        eval_logger.debug(f"math_verify failed: {exc}")
        return 0


def ground_truth_boxed_answer(solution: str) -> str:
    return normalize_final_answer(remove_boxed(last_boxed_only_string(solution)))


def get_generated_answer(result: str) -> str:
    unnormalized_answer = get_unnormalized_answer(result)
    answer = normalize_final_answer(unnormalized_answer)

    return answer


def _in_inline_dollar_math(s: str, pos: int) -> bool:
    """Return True if `pos` is inside an unescaped `$ ... $` inline math span."""
    count = 0
    i = 0
    while i < pos:
        if s[i] == "$" and not _is_escaped(s, i):
            count += 1
        i += 1
    return (count % 2) == 1


def last_boxed_only_string(string: str) -> Optional[str]:
    if not isinstance(string, str):
        return None
    matches = list(re.finditer(r"\\(?:boxed|fbox)(?![a-zA-Z])", string))
    for m in reversed(matches):
        cmd = m.group(0)
        j = m.end()
        while j < len(string) and string[j].isspace():
            j += 1
        if j >= len(string):
            continue
        if string[j] == "{":
            end_idx = _match_brace_group(string, j, "{", "}")
            if end_idx is not None:
                return cmd + string[j : end_idx + 1]
            # An explicitly started but truncated \boxed{... is an incomplete final correction:
            # do not silently fall back to a superseded earlier box.
            return None
        if cmd == "\\boxed":
            in_math = _in_inline_dollar_math(string, m.start())
            if string[j] == "\\":
                if in_math and "$" in string[j:]:
                    tail = string[j:].split("$", 1)[0].strip()
                    if tail:
                        return "\\boxed{" + tail + "}"
                k = j + 1
                while k < len(string) and string[k].isalpha():
                    k += 1
                if k == j + 1 and k < len(string):
                    k += 1
                while True:
                    ws = k
                    while ws < len(string) and string[ws].isspace():
                        ws += 1
                    if ws < len(string) and string[ws] == "[":
                        eb = _match_brace_group(string, ws, "[", "]")
                        if eb is None:
                            break
                        k = eb + 1
                    elif ws < len(string) and string[ws] == "{":
                        eb = _match_brace_group(string, ws, "{", "}")
                        if eb is None:
                            break
                        k = eb + 1
                    elif ws < len(string) and string[ws] == "(":
                        eb = _match_brace_group(string, ws, "(", ")")
                        if eb is None:
                            break
                        k = eb + 1
                    else:
                        break
                # Also capture simple trailing quotient like \pi/2
                if k < len(string) and string[k] == "/":
                    q = k + 1
                    while q < len(string) and not string[q].isspace() and string[q] not in "$,;:":
                        q += 1
                    k = q
                return "\\boxed{" + string[j:k] + "}"
            if j > m.end():
                tail = string[j:].split("$")[0].strip() if in_math else string[j:].strip()
                tok = tail.split()[0] if tail.split() else ""
                tok_clean = tok.rstrip(".,;:")
                if not tok_clean:
                    continue
                if not in_math:
                    # Outside math mode, reject prose words, hyphenated prose (-style), or single-letter prose
                    if re.fullmatch(r"-?[a-zA-Z]+(?:-[a-zA-Z]+)*", tok_clean):
                        continue
                else:
                    if re.fullmatch(r"[a-zA-Z]{2,}", tok_clean):
                        continue
                return "\\boxed " + tok_clean
    return None


def remove_boxed(s: str) -> str:
    if s.startswith("\\boxed "):
        return s[len("\\boxed ") :]

    if s.startswith("\\boxed{") and s.endswith("}"):
        return s[len("\\boxed{") : -1]

    if s.startswith("\\fbox{") and s.endswith("}"):
        return s[len("\\fbox{") : -1]

    raise ValueError(f"Unrecognized boxed string: {s!r}")


def is_equiv_minerva(x1: str, x2: str) -> bool:
    """
    Historical pre-fix Minerva SymPy equivalence (preserved verbatim for replay).
    x1 and x2 are normalized latex string
    """
    try:
        with timeout(seconds=5):
            try:
                parsed_x1 = parse_latex(x1)
                parsed_x2 = parse_latex(x2)
            except (
                sympy.parsing.latex.errors.LaTeXParsingError,
                sympy.SympifyError,
                TypeError,
            ):
                eval_logger.debug(f"couldn't parse one of {x1} or {x2}")
                return False

            try:
                diff = parsed_x1 - parsed_x2
            except TypeError:
                eval_logger.debug(f"couldn't subtract {x1} and {x2}")
                return False

            try:
                if sympy.simplify(diff) == 0:
                    return True
                else:
                    return False
            except ValueError:
                eval_logger.debug(
                    f"Had some trouble simplifying when comparing {x1} and {x2}"
                )
    except TimeoutError:
        eval_logger.debug(f"Timed out comparing {x1} and {x2}")
        return False
    except ImportError as e:
        eval_logger.error(e)
        raise
    except Exception as e:
        eval_logger.debug(f"Failed comparing {x1} and {x2} with {e}")
        return False


_TRAILING_MALFORMED_RE = re.compile(
    r"(?:[+\-*/=^_,]|\\(?:cdot|times|div|pm|mp)|\^\{\s*[+\-]\s*\})\s*$"
)


def _strip_outer_parens(s: str) -> Optional[str]:
    s = s.strip()
    if s.startswith("\\left(") and s.endswith("\\right)"):
        candidate = "(" + s[len("\\left(") : -len("\\right)")] + ")"
        if _match_brace_group(candidate, 0, "(", ")") == len(candidate) - 1:
            return candidate[1:-1]
    if len(s) >= 2 and s[0] == "(" and s[-1] == ")":
        if _match_brace_group(s, 0, "(", ")") == len(s) - 1:
            return s[1:-1]
    return None


def is_equiv(x1: str, x2: str) -> bool:
    """
    x1 and x2 are normalized latex string.
    Includes upstream EleutherAI/lm-evaluation-harness#4034 string-identity fast-path,
    comma-separated list/tuple elementwise checking (including \\left(...\\right)),
    and trailing malformed-operator guards.
    """
    if not isinstance(x1, str) or not isinstance(x2, str):
        return False
    if not x1 or not x2 or x1 == "[invalidanswer]" or x2 == "[invalidanswer]":
        return False
    if _TRAILING_MALFORMED_RE.search(x1) or _TRAILING_MALFORMED_RE.search(x2):
        return False
    if x1 == x2:
        return True

    parts1 = _split_top_level(x1, ",")
    parts2 = _split_top_level(x2, ",")
    if len(parts1) > 1 or len(parts2) > 1:
        if len(parts1) != len(parts2):
            return False
        return all(
            bool(p1.strip()) and bool(p2.strip()) and is_equiv(p1.strip(), p2.strip())
            for p1, p2 in zip(parts1, parts2)
        )

    inner1 = _strip_outer_parens(x1)
    inner2 = _strip_outer_parens(x2)
    if inner1 is not None and inner2 is not None:
        t1 = _split_top_level(inner1, ",")
        t2 = _split_top_level(inner2, ",")
        if len(t1) > 1 or len(t2) > 1:
            if len(t1) != len(t2):
                return False
            return all(
                bool(p1.strip()) and bool(p2.strip()) and is_equiv(p1.strip(), p2.strip())
                for p1, p2 in zip(t1, t2)
            )

    return is_equiv_minerva(x1, x2)


def get_unnormalized_answer(text: str) -> str:
    INVALID_ANSWER = "[invalidanswer]"
    end_seq = "I hope it is correct."
    text += end_seq
    match = re.search(
        r"(?:Final Answer: The final answer is|The answer is:)\s*(.*?)(?=I hope it is correct\.)",
        text,
    )
    if match:
        return match.group(1).strip()
    else:
        return INVALID_ANSWER


SUBSTITUTIONS = [
    ("an ", ""),
    ("a ", ""),
    (".$", "$"),
    ("\\$", ""),
    (r"\ ", ""),
    (" ", ""),
    ("mbox", "text"),
    (",\\text{and}", ","),
    ("\\text{and}", ","),
    ("\\text{m}", "\\text{}"),
]
REMOVED_EXPRESSIONS = [
    "square",
    "ways",
    "integers",
    "dollars",
    "mph",
    "inches",
    "ft",
    "hours",
    "km",
    "units",
    "\\ldots",
    "sue",
    "points",
    "feet",
    "minutes",
    "digits",
    "cents",
    "degrees",
    "cm",
    "gm",
    "pounds",
    "meters",
    "meals",
    "edges",
    "students",
    "childrentickets",
    "multiples",
    "\\text{s}",
    "\\text{.}",
    "\\text{\ns}",
    "\\text{}^2",
    "\\text{}^3",
    "\\text{\n}",
    "\\text{}",
    r"\mathrm{th}",
    r"^\circ",
    r"^{\circ}",
    r"\;",
    r",\!",
    "{,}",
    '"',
    "\\dots",
]


def normalize_final_answer_minerva(final_answer: str) -> str:
    """
    Historical pre-fix Minerva normalizer (preserved verbatim for replay).

    Copied character for character from appendix D of Lewkowycz et al. (2022)
    """
    final_answer = final_answer.split("=")[-1]

    for before, after in SUBSTITUTIONS:
        final_answer = final_answer.replace(before, after)
    for expr in REMOVED_EXPRESSIONS:
        final_answer = final_answer.replace(expr, "")

    # Extract answer that is in LaTeX math, is bold,
    # is surrounded by a box, etc.
    final_answer = re.sub(r"(.*?)(\$)(.*?)(\$)(.*)", "$\\3$", final_answer)
    final_answer = re.sub(r"(\\text\{)(.*?)(\})", "\\2", final_answer)
    final_answer = re.sub(r"(\\textbf\{)(.*?)(\})", "\\2", final_answer)
    final_answer = re.sub(r"(\\overline\{)(.*?)(\})", "\\2", final_answer)
    final_answer = re.sub(r"(\\boxed\{)(.*)(\})", "\\2", final_answer)

    # Normalize shorthand TeX:
    #  \fracab -> \frac{a}{b}
    #  \frac{abc}{bef} -> \frac{abc}{bef}
    #  \fracabc -> \frac{a}{b}c
    #  \sqrta -> \sqrt{a}
    #  \sqrtab -> sqrt{a}b
    final_answer = re.sub(r"(frac)([^{])(.)", "frac{\\2}{\\3}", final_answer)
    final_answer = re.sub(r"(sqrt)([^{])", "sqrt{\\2}", final_answer)
    final_answer = final_answer.replace("$", "")

    # Normalize 100,000 -> 100000
    if final_answer.replace(",", "").isdigit():
        final_answer = final_answer.replace(",", "")

    return final_answer


def _normalize_segment(seg: str) -> str:
    seg = seg.strip()
    # Strip English articles "a " / "an " only before multi-letter words (never corrupting \tan, \alpha, \theta, or variable a)
    seg = re.sub(r"(?<![a-zA-Z\\])(?:an|a)\s+(?=[a-zA-Z]{2,})", "", seg)
    for before, after in SUBSTITUTIONS:
        if before in ("an ", "a ", " "):
            continue
        seg = seg.replace(before, after)
    # Strip units BEFORE space removal so multi-word units ("5 square meters") strip cleanly
    for expr in REMOVED_EXPRESSIONS:
        if expr.isalpha():
            seg = re.sub(rf"(?<![a-zA-Z\\]){re.escape(expr)}(?![a-zA-Z])", "", seg)
        else:
            seg = seg.replace(expr, "")
    seg = seg.replace(" ", "")
    # Re-apply post-space text substitutions (e.g. \text{ m} -> \text{}, \text{ and } -> ,)
    for before, after in (
        (",\\text{and}", ","),
        ("\\text{and}", ","),
        ("\\text{m}", "\\text{}"),
    ):
        seg = seg.replace(before, after)
    for expr in REMOVED_EXPRESSIONS:
        if not expr.isalpha():
            seg = seg.replace(expr, "")

    # Extract answer that is in LaTeX math, is bold,
    # is surrounded by a box, etc.
    seg = re.sub(r"(.*?)(\$)(.*?)(\$)(.*)", "$\\3$", seg)
    seg = re.sub(r"(\\text\{)(.*?)(\})", "\\2", seg)
    seg = re.sub(r"(\\textbf\{)(.*?)(\})", "\\2", seg)
    seg = re.sub(r"(\\overline\{)(.*?)(\})", "\\2", seg)
    seg = re.sub(r"(\\boxed\{)(.*)(\})", "\\2", seg)

    # Strip any remaining standalone alphabetic units unwrapped from \text{...}
    for expr in REMOVED_EXPRESSIONS:
        if expr.isalpha():
            seg = re.sub(rf"(?<![a-zA-Z\\]){re.escape(expr)}(?![a-zA-Z])", "", seg)

    # Normalize shorthand TeX (preserving indexed \sqrt[n]{x} per #4037):
    seg = re.sub(r"(frac)([^{])(.)", "frac{\\2}{\\3}", seg)
    seg = re.sub(r"(sqrt)([^{\[])", "sqrt{\\2}", seg)
    seg = seg.replace("$", "")

    # Normalize 100,000 -> 100000 without corrupting coordinate/set lists like 1,2 (#4039)
    if re.fullmatch(r"-?\d{1,3}(,\d{3})+", seg):
        seg = seg.replace(",", "")

    return seg


def normalize_final_answer(final_answer: str) -> str:
    """
    Normalize a final answer to a quantitative reasoning question.

    Based on appendix D of Lewkowycz et al. (2022) with upstream EleutherAI
    lm-evaluation-harness fixes #4037 (LaTeX-command-safe unit removal and
    indexed \\sqrt[n]{x} preservation) and #4039 (thousands-only comma stripping),
    plus chained-equality and conjunction contradiction checks.
    """
    if "=" in final_answer and _has_contradictory_chain(final_answer):
        return "[invalidanswer]"
    # Preserve multi-root/multi-variable assignments (e.g. x=1, y=2) by normalizing per clause when multiple clauses exist
    clause_str = re.sub(r",?\s*\\text\{\s*and\s*\}", ",", final_answer)
    comma_clauses = _split_top_level(clause_str, ",")
    if len(comma_clauses) > 1 and any("=" in c for c in comma_clauses):
        return ",".join(_normalize_segment(_split_top_level(c, "=")[-1]) for c in comma_clauses)
    last_seg = _split_top_level(final_answer, "=")[-1]
    return _normalize_segment(last_seg)
