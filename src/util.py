import logging
import re
import sympy
from sympy import simplify, sympify, pretty
from sympy.parsing.latex import parse_latex
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication,
    convert_xor
)
from typing import Any, Optional

eval_logger = logging.getLogger(__name__)

try:
    from math_verify import (
        LatexExtractionConfig,
        parse as mv_parse,
        verify as mv_verify,
    )
    from math_verify.errors import TimeoutException as MathVerifyTimeoutException

    _HAS_MATH_VERIFY = True
except ImportError:
    LatexExtractionConfig = None
    mv_parse = None
    mv_verify = None
    MathVerifyTimeoutException = TimeoutError
    _HAS_MATH_VERIFY = False

def ground_truth_boxed_answer(solution: str) -> str:
    return normalize_final_answer(remove_boxed(last_boxed_only_string(solution)))

def get_generated_answer(result: str) -> str:
    unnormalized_answer = get_unnormalized_answer(result)
    answer = normalize_final_answer(unnormalized_answer)

    return answer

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
    

def last_boxed_only_string(string: str) -> Optional[str]:
    idx_boxed_brace = string.rfind("\\boxed{")
    idx_fbox_brace = string.rfind("\\fbox{")
    idx_boxed_space = string.rfind("\\boxed ")
    idx = max(idx_boxed_brace, idx_fbox_brace, idx_boxed_space)
    if idx < 0:
        idx = max(string.rfind("\\boxed"), string.rfind("\\fbox"))
        if idx < 0:
            return None
    if idx == idx_boxed_space and idx > max(idx_boxed_brace, idx_fbox_brace):
        return "\\boxed " + string[idx + len("\\boxed ") :].split("$")[0]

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


def remove_boxed(s: str) -> str:
    if s.startswith("\\boxed "):
        return s[len("\\boxed ") :]

    if s.startswith("\\boxed{") and s.endswith("}"):
        return s[len("\\boxed{") : -1]

    if s.startswith("\\fbox{") and s.endswith("}"):
        return s[len("\\fbox{") : -1]

    raise ValueError(f"Unrecognized boxed string: {s!r}")


def strip_thinking_trace(text: str) -> str:
    """Strip <think>...</think> reasoning traces while preserving pre-</think> boxed answers."""
    if not isinstance(text, str):
        return ""
    if "</think>" in text:
        before_last, after_last = text.rsplit("</think>", 1)
        after_clean = re.sub(r"<think>.*?</think>", "", after_last, flags=re.DOTALL)
        if "<think>" in after_clean:
            after_clean = after_clean.split("<think>", 1)[0]
        after_clean = after_clean.strip()
        has_answer_after = (
            last_boxed_only_string(after_clean) is not None
            or "Final Answer:" in after_clean
            or "The answer is:" in after_clean
        )
        if has_answer_after:
            return after_clean
        before_clean = re.sub(r"<think>.*?</think>", "", before_last, flags=re.DOTALL)
        if "<think>" in before_clean:
            before_clean = before_clean.split("<think>", 1)[0]
        if last_boxed_only_string(before_clean) is not None:
            return before_clean.strip()
        return after_clean
    if "<think>" in text:
        return text.split("<think>", 1)[0].strip()
    return text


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


def _is_contradictory_equality(obj: Any) -> bool:
    """Return True if a parsed SymPy object is a contradictory constant equation such as Eq(2, 3)."""
    if obj is sympy.false:
        return True
    if isinstance(obj, sympy.Equality) and not obj.free_symbols:
        if isinstance(obj.lhs, sympy.Set) or isinstance(obj.rhs, sympy.Set):
            return False
        try:
            if sympy.simplify(obj) is sympy.false:
                return True
        except Exception:
            return False
    return False


def score_math_verify(
    candidate: str,
    gold: str,
    *,
    require_boxed: bool = True,
) -> int:
    """Score candidate against gold using math_verify with Rylan Schaeffer & Brando Miranda's fixes."""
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

    try:
        extraction_cfg = [LatexExtractionConfig(boxed_match_priority=0)]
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


def get_unnormalized_answer(text: str) -> str:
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
        # print('++++++++++++++++++++++++++')
        # print(text)
        # print('++++++++++++++++++++++++++')
        return INVALID_ANSWER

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


def normalize_final_answer(final_answer: str) -> str:
    """
    Normalize a final answer to a quantitative reasoning question.

    Based on appendix D of Lewkowycz et al. (2022) with upstream EleutherAI
    lm-evaluation-harness fixes #4037 and #4039.
    """
    if "=" in final_answer:
        try:
            parsed_eq = parse_latex(final_answer)
            if _is_contradictory_equality(parsed_eq):
                return "[invalidanswer]"
        except Exception:
            pass
    final_answer = final_answer.split("=")[-1]

    for before, after in SUBSTITUTIONS:
        final_answer = final_answer.replace(before, after)
    for expr in REMOVED_EXPRESSIONS:
        if expr.isalpha():
            final_answer = re.sub(
                rf"(?<![a-zA-Z\\]){re.escape(expr)}(?![a-zA-Z])", "", final_answer
            )
        else:
            final_answer = final_answer.replace(expr, "")

    # Extract answer that is in LaTeX math, is bold,
    # is surrounded by a box, etc.
    final_answer = re.sub(r"(.*?)(\$)(.*?)(\$)(.*)", "$\\3$", final_answer)
    final_answer = re.sub(r"(\\text\{)(.*?)(\})", "\\2", final_answer)
    final_answer = re.sub(r"(\\textbf\{)(.*?)(\})", "\\2", final_answer)
    final_answer = re.sub(r"(\\overline\{)(.*?)(\})", "\\2", final_answer)
    final_answer = re.sub(r"(\\boxed\{)(.*)(\})", "\\2", final_answer)

    # Normalize shorthand TeX (preserving indexed \sqrt[n]{x} per #4037):
    final_answer = re.sub(r"(frac)([^{])(.)", "frac{\\2}{\\3}", final_answer)
    final_answer = re.sub(r"(sqrt)([^{\[])", "sqrt{\\2}", final_answer)
    final_answer = final_answer.replace("$", "")

    # Normalize 100,000 -> 100000 without corrupting coordinate/set lists like 1,2 (#4039)
    if re.fullmatch(r"-?\d{1,3}(,\d{3})+", final_answer):
        final_answer = final_answer.replace(",", "")

    return final_answer
