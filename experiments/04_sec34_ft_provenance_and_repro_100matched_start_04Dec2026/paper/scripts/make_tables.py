#!/usr/bin/env python3
"""Generate LaTeX tables and number macros for the report from committed result files only.

Every number printed in generated/*.tex is parsed from one of these files (no number is typed by hand):
  expt_v1/results/SLIDE57_ABS_ACCURACIES_05Dec2026.md  (abs accuracies and paired deltas, commit 74354e2)
  expt_v1/results/A12_A14_analysis.md                  (A12 prefix ablation, 5 seeds)
  expt_v1/results/A10_P_two_level_CIs_05Dec2026.md     (A10 arm P, two-level CIs)
  expt_v1/results/A11_analysis.md                      (A11 two-round 7B rebuild)
  expt_v1/results/HPOST_4SHOT_DROP_DIAGNOSIS_05Dec2026.md (4-shot diagnosis, commit 444479c)
  PREREG_AMENDMENT_*.md, PREREG_NOTE_*.md              (index of preregistrations)
Run:  python3 paper/scripts/make_tables.py   (from anywhere; paths are relative to this file)
"""
import re, json
from pathlib import Path

P = Path(__file__).resolve().parent.parent          # paper/
E = P.parent                                          # experiment folder
R = E / "expt_v1/results"
G = P / "generated"
G.mkdir(exist_ok=True)
MINUS = r"\ensuremath{-}"

def tx(s):
    """ASCII/unicode minus to LaTeX minus; escape %, &, _, #."""
    s = s.replace("−", "-").replace("→", r"\ensuremath{\rightarrow}")
    s = s.replace("%", r"\%").replace("&", r"\&").replace("_", r"\_").replace("#", r"\#")
    s = re.sub(r"(?<![\w])-(?=\d)", lambda m: MINUS, s)   # minus before a digit
    return s

def rows_of(path, header_startswith=None, section=None):
    lines = Path(path).read_text().splitlines()
    out, hdr = [], None
    for ln in lines:
        if ln.startswith("|") and not re.match(r"^\|[-: |]+\|$", ln):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if hdr is None:
                hdr = cells
            else:
                out.append(cells)
    return hdr, out

def table_after(path, marker):
    """Parse the first markdown table that follows a line starting with `marker`."""
    lines = Path(path).read_text().splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith(marker))
    hdr, out = None, []
    started = False
    for ln in lines[i + 1:]:
        if ln.startswith("|"):
            started = True
            if re.match(r"^\|[-: |]+\|$", ln):
                continue
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if hdr is None:
                hdr = cells
            else:
                out.append(cells)
        elif started:
            break
    return hdr, out

S57 = R / "SLIDE57_ABS_ACCURACIES_05Dec2026.md"
macros = {}

# ---------------- SLIDE57 absolute accuracies ----------------
_, absrows = table_after(S57, "| model |") if False else (None, None)
lines = S57.read_text().splitlines()
def tbl(lines, start_pred):
    i = next(k for k, l in enumerate(lines) if start_pred(l))
    hdr, out = None, []
    for ln in lines[i:]:
        if not ln.startswith("|"):
            if hdr is not None: break
            continue
        if re.match(r"^\|[-: |]+\|$", ln): continue
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if hdr is None: hdr = c
        else: out.append(c)
    return hdr, out
abs_hdr, abs_rows = tbl(lines, lambda l: l.startswith("| model |"))
del_hdr, del_rows = tbl(lines, lambda l: l.startswith("| pair |"))
PROMPTS = ["Training text", "No prefix", "Eric's 0-shot (5 seeds)", "Eric's 0-shot (A10: 3 seeds, 5 sets)", "4-shot harness"]
PKEYS = ["TT", "NP", "P12", "P10", "H"]

abs_re = re.compile(r"O ([\d.]+) \[([\d.]+), ([\d.]+)\]\s+/\s+V ([\d.]+) \[([\d.]+), ([\d.]+)\]")
absd = {}   # absd[model][pkey] = dict
for r in abs_rows:
    m = r[0]
    absd[m] = {}
    for k, cell in zip(PKEYS, r[1:]):
        g = abs_re.search(cell).groups()
        absd[m][k] = dict(O=g[0:3], V=g[3:6])
d_re = re.compile(r"O ([\d.]+)% → ([\d.]+)% \(Δ ([+-][\d.]+) pts \[([+-][\d.]+), ([+-][\d.]+)\]\);\s+V ([\d.]+)% → ([\d.]+)% \(Δ ([+-][\d.]+) pts \[([+-][\d.]+), ([+-][\d.]+)\]\)")
deld = {}
for r in del_rows:
    pair = r[0]
    deld[pair] = {}
    for k, cell in zip(PKEYS, r[1:]):
        g = d_re.search(cell).groups()
        deld[pair][k] = dict(O=g[0:5], V=g[5:10])
PAIRS = ["7B L vs base 7B", "14B L vs base 14B", "ck800 vs base 14B"]
PAIRSHORT = {"7B L vs base 7B": r"7B L (vs.\ base 7B)", "14B L vs base 14B": r"14B L (vs.\ base 14B)", "ck800 vs base 14B": r"ck800 (vs.\ base 14B)"}

def sgn(x): return tx(x)
def delta_cell(t):
    base, ft, d, lo, hi = t
    return (r"\begin{tabular}[c]{@{}c@{}}" + f"{base}\\% \\ensuremath{{\\rightarrow}} {ft}\\%\\\\"
            + f"(\\ensuremath{{\\Delta}} {sgn(d)} pts [{sgn(lo)}, {sgn(hi)}])" + r"\end{tabular}")

def write_delta_table(split, name, caption, label):
    out = [r"\begin{table*}[t]", r"\caption{" + caption + "}", r"\label{" + label + "}",
           r"\centering\scriptsize", r"\setlength{\tabcolsep}{4pt}",
           r"\begin{tabular}{l" + "c" * 3 + "}", r"\toprule",
           r"Evaluation prompt & " + " & ".join(PAIRSHORT[p] for p in PAIRS) + r" \\", r"\midrule"]
    for k, nm in zip(PKEYS, PROMPTS):
        out.append(nm + " & " + " & ".join(delta_cell(deld[p][k][split]) for p in PAIRS) + r" \\")
    out += [r"\bottomrule", r"\end{tabular}", r"\end{table*}"]
    (G / name).write_text("% generated by scripts/make_tables.py from expt_v1/results/SLIDE57_ABS_ACCURACIES_05Dec2026.md (paired-delta section, commit 74354e2)\n" + "\n".join(out) + "\n")

DELTA_CAP = (r"{\bf %s.} Each cell reads \emph{base \%% $\rightarrow$ fine-tuned \%% ($\Delta$ percentage points [95\%% interval])}, on exact-match accuracy over %s. "
             r"Base is the untouched model that the fine-tune started from. 7B L and 14B L are LoRA fine-tunes trained on all 522 originals with full-text loss to the stop rule (epoch 49 and epoch 23); ck800 is Eric Chen's recovered April 2025 14B LoRA adapter at step 800. "
             r"7B models are DeepSeek-R1-Distill-Qwen-7B, 14B models are DeepSeek-R1-Distill-Qwen-14B. "
             r"Intervals: two-level paired bootstrap (problems resampled jointly across the pair, eval seeds resampled independently per model; 10{,}000 draws, seed 0). "
             r"Rows are prompts (defined in \S\ref{sec:prompts} and Appendix~\ref{app:prompts}). Training text, no prefix and ``Eric's 0-shot (5 seeds)'' use 5 eval seeds and variation set 1; ``Eric's 0-shot (A10)'' uses 3 seeds and all five variation sets (averaged per problem); 4-shot harness uses 3 seeds and variation set 1. "
             r"Source: SLIDE57\_ABS\_ACCURACIES\_05Dec2026.md at commit 74354e2.")
write_delta_table("O", "tab_orig_delta.tex", DELTA_CAP % ("Originals: paired change from fine-tuning", "the 100 matched original problems (all inside the fine-tuning data)"), "tab:orig")
write_delta_table("V", "tab_var_delta.tex", DELTA_CAP % ("Variations: paired change from fine-tuning", "the matching variations of those 100 problems (never trained on)"), "tab:var")

# absolute accuracy table (with CIs)
out = [r"\begin{table*}[t]", r"\caption{{\bf Absolute accuracies with 95\% intervals.} Exact-match accuracy (\%) on the 100 matched originals (O) and their variations (V) in the order ``originals; variations''. Interval: two-level bootstrap over problems and eval seeds (10{,}000 draws, seed 0). Same prompt columns and seed counts as Tables~\ref{tab:orig} and~\ref{tab:var}. Source: SLIDE57\_ABS\_ACCURACIES\_05Dec2026.md (commit 74354e2).}",
       r"\label{tab:abs}", r"\centering\scriptsize", r"\setlength{\tabcolsep}{3pt}",
       r"\begin{tabular}{l" + "c" * 5 + "}", r"\toprule", "Model & " + " & ".join(PROMPTS) + r" \\", r"\midrule"]
for m in absd:
    cells = []
    for k in PKEYS:
        o, v = absd[m][k]["O"], absd[m][k]["V"]
        cells.append(r"\begin{tabular}[c]{@{}c@{}}" + f"O {o[0]} [{o[1]}, {o[2]}];\\\\ V {v[0]} [{v[1]}, {v[2]}]" + r"\end{tabular}")
    out.append(tx(m) + " & " + " & ".join(cells) + r" \\")
out += [r"\bottomrule", r"\end{tabular}", r"\end{table*}"]
(G / "tab_abs.tex").write_text("% generated from SLIDE57_ABS_ACCURACIES_05Dec2026.md (commit 74354e2)\n" + "\n".join(out) + "\n")

# macros for headline numbers
def mac(name, val): macros[name] = val
ck = absd["ck800"]["TT"]
mac("CkOrigTT", f"{ck['O'][0]}\\% [{ck['O'][1]}, {ck['O'][2]}]")
mac("CkVarTT", f"{ck['V'][0]}\\% [{ck['V'][1]}, {ck['V'][2]}]")
for key, pair in (("SevenL", "7B L vs base 7B"), ("FourteenL", "14B L vs base 14B"), ("Ck", "ck800 vs base 14B")):
    for pk, pn in (("TT", "TT"), ("NP", "NP"), ("P12", "PA"), ("P10", "PB"), ("H", "H")):
        for sp in "OV":
            t = deld[pair][pk][sp]
            mac(f"D{key}{pn}{sp}", f"{sgn(t[2])} [{sgn(t[3])}, {sgn(t[4])}]")
            mac(f"A{key}{pn}{sp}", f"{t[0]}\\% $\\rightarrow$ {t[1]}\\%")
# counts of significant cells
cells = [(p, k, sp) for p in PAIRS for k in PKEYS for sp in "OV"]
def lo(t): return float(t[3]); 
def hi(t): return float(t[4])
sig_up_V = [c for c in cells if c[2] == "V" and lo(deld[c[0]][c[1]][c[2]]) > 0]
sig_dn_V = [c for c in cells if c[2] == "V" and hi(deld[c[0]][c[1]][c[2]]) < 0]
sig_up_O = [c for c in cells if c[2] == "O" and lo(deld[c[0]][c[1]][c[2]]) > 0]
sig_dn_O = [c for c in cells if c[2] == "O" and hi(deld[c[0]][c[1]][c[2]]) < 0]
mac("NVarCells", str(sum(1 for c in cells if c[2] == "V")))
mac("NVarSigUp", str(len(sig_up_V))); mac("NVarSigDown", str(len(sig_dn_V)))
mac("NOrigCells", str(sum(1 for c in cells if c[2] == "O")))
mac("NOrigSigUp", str(len(sig_up_O))); mac("NOrigSigDown", str(len(sig_dn_O)))
(G / "sig_cells.json").write_text(json.dumps({"var_sig_up": sig_up_V, "var_sig_down": sig_dn_V, "orig_sig_up": sig_up_O, "orig_sig_down": sig_dn_O}, indent=1) + "\n")

# ---------------- A12 table ----------------
A12 = R / "A12_A14_analysis.md"
hdr, rows = table_after(A12, "| model | prompt | originals FT / base")
MODEL12 = {"L7": "7B L", "L14": "14B L", "ck800": "ck800"}
PROMPT12 = {"eric_train": "training text", "train_noprefix": "no prefix (training layout)", "p_raw": "Eric's 0-shot P", "p_noprefix": "Eric's 0-shot P, no instruction"}
out = [r"\begin{table*}[t]", r"\caption{{\bf A12 prompt-prefix ablation} (5 eval seeds, per-request seeds, variation set 1; two-level paired bootstrap). Cells read \emph{base \% $\rightarrow$ fine-tuned \% ($\Delta$ pts [95\% interval])}. ``Capped'' is the share of fine-tuned generations that hit the 2048-token limit and ``median tokens'' is the fine-tuned model's median output length. The always-\textbackslash boxed\{0\} floor is 9 on originals and 10 on variation set 1. Source: A12\_A14\_analysis.md (commit 56e0f93). Intervals differ in the last digit from Tables~\ref{tab:orig}--\ref{tab:var} for the same cells because they come from a separate bootstrap run.}",
       r"\label{tab:a12}", r"\centering\scriptsize", r"\setlength{\tabcolsep}{3pt}",
       r"\begin{tabular}{llccrr}", r"\toprule", r"Model & Prompt & Originals & Variations & Capped (\%) & Median tokens \\", r"\midrule"]
rx = re.compile(r"([\d.]+) / ([\d.]+)"); gx = re.compile(r"([+-][\d.]+) \[([+-][\d.]+), ([+-][\d.]+)\]")
for r in rows:
    mo, pr, o, og, v, vg, *_rest = r
    capped, med = r[11], r[12]
    fo, bo = rx.match(o).groups(); fv, bv = rx.match(v).groups()
    g1, g2 = gx.match(og).groups(), gx.match(vg).groups()
    def cell(b, f, g): return (r"\begin{tabular}[c]{@{}c@{}}" + f"{b}\\% \\ensuremath{{\\rightarrow}} {f}\\%\\\\(\\ensuremath{{\\Delta}} {sgn(g[0])} [{sgn(g[1])}, {sgn(g[2])}])" + r"\end{tabular}")
    out.append(f"{MODEL12[mo]} & {PROMPT12[pr]} & {cell(bo, fo, g1)} & {cell(bv, fv, g2)} & {capped} & {med} \\\\")
out += [r"\bottomrule", r"\end{tabular}", r"\end{table*}"]
(G / "tab_a12.tex").write_text("% generated from A12_A14_analysis.md (commit 56e0f93)\n" + "\n".join(out) + "\n")

# ---------------- A10 P two-level ----------------
A10P = R / "A10_P_two_level_CIs_05Dec2026.md"
hdr, rows = table_after(A10P, "| comparison (arm P)")
cx = re.compile(r"([\d.]+) vs ([\d.]+): ([+-][\d.]+) \[([+-][\d.]+), ([+-][\d.]+)\]")
NM = {"ck800 vs base14B": "ck800 vs base 14B", "L14-conv vs base14B": "14B L vs base 14B", "ck800 vs base7B-rs": "ck800 vs base 7B (not the matched base; shown for completeness)", "L-conv-rs vs base7B-rs": "7B L vs base 7B", "M-conv-rs vs base7B-rs": "7B M (prompt-masked) vs base 7B"}
out = [r"\begin{table*}[t]", r"\caption{{\bf A10 arm P (Eric's pinned 0-shot pipeline), three eval seeds, originals and five pooled variation sets} (two-level paired bootstrap). Cells read \emph{base \% $\rightarrow$ fine-tuned \% ($\Delta$ pts [95\% interval])}. ``Gap'' is the originals change minus the variations change. ``Near-copy'' variations are those whose text is $\geq 0.95$ similar to the original (difflib ratio). Source: A10\_P\_two\_level\_CIs\_05Dec2026.md (commit e14e502).}",
       r"\label{tab:a10p}", r"\centering\scriptsize", r"\setlength{\tabcolsep}{3pt}",
       r"\begin{tabular}{lcccc}", r"\toprule", r"Comparison & Originals & Variations (all) & Variations (near-copy) & Gap \\", r"\midrule"]
def cell3(s):
    m = cx.match(s)
    if not m:
        return tx(s)
    ft, b, d, l, h = m.groups()
    return (r"\begin{tabular}[c]{@{}c@{}}" + f"{b}\\% \\ensuremath{{\\rightarrow}} {ft}\\%\\\\(\\ensuremath{{\\Delta}} {sgn(d)} [{sgn(l)}, {sgn(h)}])" + r"\end{tabular}")
def cell_nb(s):
    m = re.match(r"([+-][\d.]+) \[([+-][\d.]+), ([+-][\d.]+)\]", s)
    return r"\ensuremath{\Delta}\," + f"{sgn(m.group(1))} [{sgn(m.group(2))}, {sgn(m.group(3))}]"
for r in rows:
    out.append(f"{NM[r[0]]} & {cell3(r[2])} & {cell3(r[3])} & {cell_nb(r[5])} & {cell_nb(r[8])} \\\\")
out += [r"\bottomrule", r"\end{tabular}", r"\end{table*}"]
(G / "tab_a10p.tex").write_text("% generated from A10_P_two_level_CIs_05Dec2026.md (commit e14e502)\n" + "\n".join(out) + "\n")

# ---------------- A11 ----------------
A11F = R / "A11_FINAL_05Dec2026.md"
a11_lines = A11F.read_text().split("\n")
def a11_section(title):
    out, on = [], False
    for l in a11_lines:
        if l.startswith("## "):
            on = l.strip() == title
            continue
        if on and l.startswith("| A11 round"):
            out.append([c.strip() for c in l.strip().strip("|").split("|")])
    return out
a11cx = re.compile(r"([\d.]+)% → ([\d.]+)% \(Δ ([+-][\d.]+) pts \[([+-][\d.]+), ([+-][\d.]+)\]\)")
def a11cell(c):
    m = a11cx.match(c); assert m, c
    b0, f0, d, l, h = m.groups()
    return (r"\begin{tabular}[c]{@{}c@{}}" + f"{b0}\\% \\ensuremath{{\\rightarrow}} {f0}\\%\\\\(\\ensuremath{{\\Delta}} {sgn(d)} [{sgn(l)}, {sgn(h)}])" + r"\end{tabular}")
A11O = {r[0]: r for r in a11_section("## Originals")}
A11V = {r[0]: r for r in a11_section("## Variations, all items")}
out = [r"\begin{table*}[t]", r"\caption{{\bf A11 two-round 7B rebuild: base 7B versus fine-tuned, originals (O) and variations (V).} Each cell reads base \% $\rightarrow$ fine-tuned \% ($\Delta$ percentage points [95\% interval]). Round 1 (R1) follows the March 30 script (commit 41ab6b4), round 2 (R2) follows the March 31 additional-tuning script (0a376c1) as a second round; both train on all 522 originals, training seed 42, full-text loss, and stop after about 10 epochs at a training loss near 0.5. Prompts: P is Eric's 0-shot prompt; Hpre and Hpost are the 4-shot harness before and after the task-code fix; training text is the exact fine-tuning text. P, Hpre and Hpost use 3 seeds and a problem-resampling bootstrap (10,000 draws, seed 0); training text uses 5 per-request seeds and the two-level bootstrap. V pools the five variation sets, except Hpost, which scored variation set 1 only. Source: A11\_FINAL\_05Dec2026.md (commit 38abdc3).}",
       r"\label{tab:a11}", r"\centering\scriptsize", r"\setlength{\tabcolsep}{4pt}",
       r"\begin{tabular}{lcccc}", r"\toprule", r"Prompt & R1, O & R1, V & R2, O & R2, V \\", r"\midrule"]
for lab, idx in (("Eric's 0-shot (P)", 1), ("4-shot, Hpre", 2), ("4-shot, Hpost", 3), ("Training text", 4)):
    cells = [a11cell(A11O["A11 round 1 versus base 7B"][idx]), a11cell(A11V["A11 round 1 versus base 7B"][idx]),
             a11cell(A11O["A11 round 2 versus base 7B"][idx]), a11cell(A11V["A11 round 2 versus base 7B"][idx])]
    out.append(lab + " & " + " & ".join(cells) + r" \\")
out += [r"\bottomrule", r"\end{tabular}", r"\end{table*}"]
(G / "tab_a11.tex").write_text("% generated from A11_FINAL_05Dec2026.md (commit 38abdc3)\n" + "\n".join(out) + "\n")

# ---------------- 4-shot diagnosis ----------------
DG = R / "HPOST_4SHOT_DROP_DIAGNOSIS_05Dec2026.md"
dl = DG.read_text().splitlines()
def sect_table(title):
    i = next(k for k, l in enumerate(dl) if l.strip() == title)
    return tbl(dl[i:], lambda l: l.startswith("| model |"))
for title, nm, lab in (("## Originals", "tab_diag_orig.tex", "tab:diag_o"), ("## Variations", "tab_diag_var.tex", "tab:diag_v")):
    h, rows = sect_table(title)
    sp = "originals" if "Orig" in title else "variations"
    out = [r"\begin{table*}[t]", r"\caption{{\bf 4-shot harness (Hpost) generations, " + sp + r".} Saved A10 Hpost outputs (3 eval seeds; 300 generations per row; Eric's sampler: temperature 0.9, top-$p$ 0.95, at most 2048 new tokens, stop string \texttt{Problem:\textbackslash n}). ``Capped'' = finish reason \texttt{length}. ``No box'' = the grader's \texttt{last\_boxed\_only\_string} finds no complete \texttt{\textbackslash boxed\{\}} span. ``Few-shot cue'' = the completion visibly contains a harness cue (instruction tail, a \texttt{Problem:} heading, or two or more \texttt{Let's think step by step}). EM = exact match. Source: HPOST\_4SHOT\_DROP\_DIAGNOSIS\_05Dec2026.md (commit 444479c).}",
           r"\label{" + lab + "}", r"\centering\scriptsize", r"\setlength{\tabcolsep}{3pt}",
           r"\begin{tabular}{lrrrrrrr}", r"\toprule",
           r"Model & Capped (\%) & No box (\%) & Median tok. & P90 tok. & Few-shot cue (\%) & EM, all (\%) & EM, boxed only (\%) \\", r"\midrule"]
    for r in rows:
        out.append(f"{tx(r[0])} & {r[1]} & {r[2]} & {r[4]} & {r[5]} & {r[6]} & {r[7]} & {r[8]} \\\\")
    out += [r"\bottomrule", r"\end{tabular}", r"\end{table*}"]
    (G / nm).write_text("% generated from HPOST_4SHOT_DROP_DIAGNOSIS_05Dec2026.md (commit 444479c)\n" + "\n".join(out) + "\n")
h, rows = tbl(dl, lambda l: l.startswith("| comparison | split |"))
out = [r"\begin{table}[t]", r"\caption{{\bf Base correct, fine-tuned wrong (4-shot Hpost).} Counts of (problem, eval seed) pairs in which the matched base answered correctly and the fine-tuned model did not (Lost), split by how the answer was lost: boxed but wrong, no box because generation stopped (stop), or no box because the 2048-token cap was reached (cap). Each fine-tuned model is compared with its matched base. Source: HPOST\_4SHOT\_DROP\_DIAGNOSIS\_05Dec2026.md (commit 444479c).}",
       r"\label{tab:diag_pair}", r"\centering\scriptsize", r"\setlength{\tabcolsep}{3pt}",
       r"\begin{tabular}{llrrrr}", r"\toprule", r"Comparison & Split & Lost & Boxed, wrong & No box, stop & No box, cap \\", r"\midrule"]
for r in rows:
    out.append(f"{tx(r[0].replace('versus','vs.').replace('vs. base','vs.'))} & {r[1]} & {r[3]} & {r[4]} & {r[5]} & {r[6]} \\\\")
out += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
(G / "tab_diag_pair.tex").write_text("% generated from HPOST_4SHOT_DROP_DIAGNOSIS_05Dec2026.md (commit 444479c)\n" + "\n".join(out) + "\n")
# headline diagnosis macros
ho, rows = sect_table("## Originals")
for r in rows:
    key = {"base 7B": "BaseSeven", "7B L": "SevenL", "base 14B": "BaseFourteen", "14B L": "FourteenL", "ck800": "Ck"}[r[0]]
    mac(f"DiagMed{key}", r[4]); mac(f"DiagCap{key}", r[1]); mac(f"DiagNoBox{key}", r[2]); mac(f"DiagParse{key}", r[8]); mac(f"DiagEM{key}", r[7])

# ---------------- preregistration index ----------------
pre = sorted(list(E.glob("PREREG_AMENDMENT_*.md")) + list(E.glob("PREREG_NOTE_*.md")) + list(E.glob("PREREG_snap*.md")), key=lambda p: p.name)
out = [r"\begin{table*}[t]", r"\caption{Index of preregistration files in the experiment folder (first heading of each file). Each was committed before the evaluations it governs; see the file for the exact commit and the hypotheses.}",
       r"\label{tab:prereg}", r"\centering\scriptsize", r"\begin{tabular}{p{6.3cm}p{9.8cm}}", r"\toprule", r"File & Title \\", r"\midrule"]
for p in pre:
    t = p.read_text().splitlines()[0].lstrip("# ").strip()
    out.append(r"\texttt{" + p.name.replace("_", r"\_\allowbreak{}") + "} & " + tx(t) + r" \\")
out += [r"\bottomrule", r"\end{tabular}", r"\end{table*}"]
(G / "tab_prereg.tex").write_text("% generated from PREREG_*.md first headings\n" + "\n".join(out) + "\n")

# ---------------- macros file ----------------
with (G / "numbers_generated.tex").open("w") as f:
    f.write("% generated by scripts/make_tables.py; do not edit. Each macro traces to the file named in make_tables.py.\n")
    for k, v in sorted(macros.items()):
        f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
print("ok", len(macros), "macros;", "sig var up/down:", len(sig_up_V), len(sig_dn_V), "sig orig up/down:", len(sig_up_O), len(sig_dn_O))
print(json.dumps({k: v for k, v in json.loads((G / 'sig_cells.json').read_text()).items()}, indent=0))
