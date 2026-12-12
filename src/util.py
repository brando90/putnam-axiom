import re
from typing import List
from sympy import simplify, sympify, pretty
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations, 
    implicit_multiplication,
    convert_xor
)
from typing import Optional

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
    idx = string.rfind("\\boxed")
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
    if "\\boxed " in s:
        left = "\\boxed "
        assert s[: len(left)] == left
        return s[len(left) :]
    if s.startswith("\\fbox{"):
        assert s[-1] == "}"
        return s[len("\\fbox{") : -1]
    left = "\\boxed{"
    assert s[: len(left)] == left
    assert s[-1] == "}"
    return s[len(left) : -1]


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


# ---------------------------------------------------------------------------------------------------------------
# Answer normalisation, v2 (2026-12-10 audit, reported by an outside auditor).
# The Minerva normaliser (Lewkowycz et al. 2022, appendix D) is kept below as normalize_final_answer_minerva so earlier
# scores can be reproduced. v2 differs only where Minerva's string surgery damaged a LaTeX answer:
#   1. unit/article words ("a ", "an ", "ft", "cm", "gm", "km", "sue", ...) are removed only as whole tokens, never from
#      inside a word or a LaTeX command ("\left" -> "\le(", "\sigma" -> "\sia", variable "a " in "a + b" -> "+ b");
#   2. the answer is cut at "=" only at bracket depth 0 and only when the left side is a plain name (an assignment such
#      as "x = 5", "V_n = 3"), so "(x^2+y^2)x + 2wy^2 = 0" stays an equation and "P(e = 81) + ..." is not cut;
#   3. \left, \right, \displaystyle, \dfrac, \tfrac and thin spaces are canonicalised.
# ---------------------------------------------------------------------------------------------------------------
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


_WORD_GUARD = r"(?<![A-Za-z\\])"
_ALPHA_REMOVALS = [e for e in REMOVED_EXPRESSIONS if re.fullmatch(r"[A-Za-z]+", e)]
_OTHER_REMOVALS = [e for e in REMOVED_EXPRESSIONS if e not in _ALPHA_REMOVALS]
def _is_assignment_lhs(p: str) -> bool:
    """A plain name or symbol, optionally subscripted/primed/applied: x, V_n, a_{n+1}, f(x+1), \\theta, \\text{Area}."""
    flat, depth = [], 0
    for ch in p:
        if ch in "{([":
            depth += 1
        elif ch in "})]":
            depth = max(0, depth - 1)
        elif depth == 0:
            flat.append(ch)
    flat = "".join(flat)
    if not flat.strip() or any(c in flat for c in "+-*/,<>"):
        return False
    return not re.search(r"\\(?:cdot|times|frac|sqrt|sum|prod|int)(?![A-Za-z])", p)


def _cut_assignment(s: str) -> str:
    parts = _depth0_split(s, "=")
    if len(parts) == 1:
        return s
    if all(_is_assignment_lhs(p) for p in parts[:-1]):
        return parts[-1]
    return s


def normalize_final_answer_minerva(final_answer: str) -> str:
    """
    Normalize a final answer to a quantitative reasoning question.

    Copied character for character from appendix D of Lewkowycz et al. (2022). Kept only to reproduce old scores.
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
    """Minerva normalisation with the v2 repairs described above."""
    # v2 canonical LaTeX (before anything is cut or deleted)
    final_answer = re.sub(r"\\(?:left|right)\s*\.", "", final_answer)
    final_answer = re.sub(r"\\(?:left|right)(?![A-Za-z])\s*", "", final_answer)
    final_answer = re.sub(r"\\(?:displaystyle|quad|qquad)(?![A-Za-z])", "", final_answer)
    final_answer = re.sub(r"\\[dt]frac(?![A-Za-z])", r"\\frac", final_answer)
    final_answer = re.sub(r"\\[,:;!]", "", final_answer)
    final_answer = _cut_assignment(final_answer)

    for before, after in SUBSTITUTIONS:
        if before in ("an ", "a "):
            final_answer = re.sub(_WORD_GUARD + re.escape(before) + r"(?=[A-Za-z]{2,})", after, final_answer)
        else:
            final_answer = final_answer.replace(before, after)
    for expr in _OTHER_REMOVALS:
        final_answer = final_answer.replace(expr, "")
    for expr in _ALPHA_REMOVALS:
        final_answer = re.sub(_WORD_GUARD + re.escape(expr), "", final_answer)

    # Extract answer that is in LaTeX math, is bold, is surrounded by a box, etc.
    final_answer = re.sub(r"(.*?)(\$)(.*?)(\$)(.*)", "$\\3$", final_answer)
    final_answer = re.sub(r"(\\text\{)(.*?)(\})", "\\2", final_answer)
    final_answer = re.sub(r"(\\textbf\{)(.*?)(\})", "\\2", final_answer)
    final_answer = re.sub(r"(\\overline\{)(.*?)(\})", "\\2", final_answer)
    final_answer = re.sub(r"(\\boxed\{)(.*)(\})", "\\2", final_answer)

    # Normalize shorthand TeX:  \fracab -> \frac{a}{b},  \fracabc -> \frac{a}{b}c,  \sqrta -> \sqrt{a},  \sqrtab -> \sqrt{a}b
    final_answer = re.sub(r"(frac)([^{])(.)", "frac{\\2}{\\3}", final_answer)
    # \sqrt[3]a -> \sqrt[3]{a}; skip indexed roots [n] in \sqrta -> \sqrt{a} (#4037)
    final_answer = re.sub(r"(sqrt)(\[[^\]]*\])(\w)", "\\1\\2{\\3}", final_answer)
    final_answer = re.sub(r"(sqrt)(?!\[)([^{])", "sqrt{\\2}", final_answer)
    final_answer = final_answer.replace("$", "")

    # Strip commas only when they are true thousands separators, never bare digit tuples like "0,1" (#4039)
    if re.fullmatch(r"-?\d{1,3}(,\d{3})+", final_answer):
        final_answer = final_answer.replace(",", "")

    return final_answer
