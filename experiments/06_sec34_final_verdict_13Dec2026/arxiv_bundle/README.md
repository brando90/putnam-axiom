# arXiv source bundle: Putnam-AXIOM Section 3.4 re-verification report

Prepared 13 December 2026. **Not uploaded anywhere.** Nothing goes to arXiv or the Stanford Digital Repository until Brando confirms the author block and gives the go-ahead.

## Contents

- `source/`: the LaTeX source, self-contained. `main.tex`, `numbers.tex`, `refs.bib`, `main.bbl` (prebuilt bibliography, so arXiv does not need to run BibTeX), the ICML 2026 style files (`icml2026.sty`, `icml2026.bst`, `algorithm.sty`, `algorithmic.sty`, `fancyhdr.sty`), `generated/` (tables, prompt listings, macros). The generator scripts stay in the paper folder of experiment 04 and are not needed to compile.
- `abstract.txt`: the abstract as plain text, for the arXiv metadata form.
- `putnam_axiom_sec34_arxiv_source.tar.gz`: the contents of `source/`, packed flat (no top-level folder), for upload.

It is a copy of `experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/paper/` at the commit that adds this folder. If the paper changes, rebuild the bundle from that folder.

## Build check

From `source/`: `pdflatex main && bibtex main && pdflatex main && pdflatex main`. Result on the box, also from the unpacked tarball: 16 pages, no errors, no undefined references or citations. Build files were removed before packing.

## Placeholders still in the source (author, T8, plus the archive id)

- Author list: `[AUTHOR LIST TO BE CONFIRMED]`
- Affiliation: `[AFFILIATION TO BE CONFIRMED]`
- Contact: `[CONTACT ADDRESS TO BE CONFIRMED]`
- Acknowledgments: `[ACKNOWLEDGMENTS TO BE CONFIRMED BY THE AUTHOR.]`
- Archive identifier: `\SDRIdentifier` prints `[TBD]` (T7), filled only after a deposit.

Search the source for `TO BE CONFIRMED` and `TODO T8` before submitting.

## Category suggestions (arXiv)

- Primary: `cs.LG` (Machine Learning).
- Cross-lists: `cs.CL` (Computation and Language), `cs.AI` (Artificial Intelligence).
- License: the author's choice; arXiv's default non-exclusive license is the usual pick if undecided.

## Title

Re-verifying the Putnam-AXIOM Section 3.4 Fine-Tuning Contamination Result: A Preregistered Reproduction with Paired Two-Level Bootstrap Intervals

## Abstract length

`abstract.txt` is 2375 characters. arXiv's metadata abstract limit is 1920 characters, so a shortened abstract is needed for the metadata form (the abstract inside the PDF is not affected). No shortened version is proposed here; that is the author's call.
