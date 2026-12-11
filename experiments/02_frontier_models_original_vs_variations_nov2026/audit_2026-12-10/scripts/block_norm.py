# ---------------------------------------------------------------------------------------------------------------
# Answer normalisation, v2 (2026-12-10 audit).
# The Minerva normaliser (Lewkowycz et al. 2022, appendix D) is kept below as normalize_final_answer_minerva so earlier
# scores can be reproduced. v2 differs only where Minerva's string surgery damaged a LaTeX answer:
#   1. unit/article words ("a ", "an ", "ft", "cm", "gm", "km", "sue", ...) are removed only as whole tokens, never from
#      inside a word or a LaTeX command ("\left" -> "\le(", "\sigma" -> "\sia", variable "a " in "a + b" -> "+ b");
#   2. the answer is cut at "=" only at bracket depth 0 and only when the left side is a plain name (an assignment such
#      as "x = 5", "V_n = 3"), so "(x^2+y^2)x + 2wy^2 = 0" stays an equation and "P(e = 81) + ..." is not cut;
#   3. \left, \right, \displaystyle, \dfrac, \tfrac and thin spaces are canonicalised.
# ---------------------------------------------------------------------------------------------------------------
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
    final_answer = re.sub(r"(sqrt)([^{])", "sqrt{\\2}", final_answer)
    final_answer = final_answer.replace("$", "")

    # Normalize 100,000 -> 100000
    if final_answer.replace(",", "").isdigit():
        final_answer = final_answer.replace(",", "")

    return final_answer
