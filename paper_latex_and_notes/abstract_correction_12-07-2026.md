# Putnam-AXIOM abstract correction — 12-07-2026

The o1-preview accuracy drop is **8 percentage points on the paired 100 problems in Table 2**: 51/100 Original versus 43/100 Variation. The separate 41.9% result on the full Original set is preserved.

[Correction commit and exact diff](https://github.com/brando90/putnam-axiom/commit/e7d5a1d202c8114b799690b1d57ca609e1214200) · [Corrected PDF](arxiv/main.pdf) · [Source](arxiv/main.tex) · [Published v2](https://arxiv.org/abs/2508.08292v2)

## Only paper edit

Old source sentence:
```tex
On the Original set, OpenAI's o1-preview – the strongest evaluated model – scores 41.9\%, but its accuracy drops by 19.6 \% (46.8\% relative decrease) on the paired Variations.
```

New source sentence:
```tex
On the Original set, OpenAI's o1-preview – the strongest evaluated model – scores 41.9\%; on the paired 100 problems (Table~\ref{tab:OG vs Var Evals}), its accuracy drops from 51\% to 43\% (8 percentage points).
```

No relative decrease is claimed in the corrected sentence. Arithmetic: 51 - 43 = 8 percentage points. The erroneous 19.6 / 46.8 claim occurred only once in the arXiv v2 source, in the abstract; there was no second occurrence in Section 6.

## Provenance and verification

- Imported the exact 13-file source archive from https://arxiv.org/src/2508.08292v2 and the published PDF in the preceding import commit. Archive SHA-256: `5eec7972de35fc33b079c4e447754b679ef49eb8f9883d4035bc05ec2f41f985`.
- Only `main.tex` differs from the imported source archive, by the sentence above. The other 12 source/assets, including the bibliography, compiled bibliography and all figures, are byte-identical.
- Rebuilt PDF committed beside the source. Local unchanged and corrected builds both have 27 pages; pages 2–27 are pixel-identical in a full-document render comparison.
- arXiv processed the uploaded source with pdfLaTeX / TeX Live 2023, status **SUCCEEDED**. The downloaded arXiv-processed replacement has 27 pages. **All 26 later pages (2–27) are pixel-identical to the published arXiv v2 PDF.** Page 1 contains the corrected abstract, its line reflow, and arXiv's replacement submission/date stamp. The abstract was inspected visually.
- Checks used source byte comparisons, pdfLaTeX/latexmk builds, and PyMuPDF text/render comparisons. No solver or judge model was run.
- Existing duplicate `fig:prompt` labels and existing typesetting warnings are unchanged. The baseline newer local TeX build changes text extraction of a few math glyphs; arXiv's original TeX Live 2023 processing preserves the later pages exactly.

## arXiv replacement

Submitted 12-07-2026 through the owning account. arXiv displayed **Article submitted**, identifier **submit/8488540**, type **Replacement of 2508.08292**, status **submitted**. Public announcement/new version number remains pending.

The web abstract received the same one-clause correction. Comments: “Corrected the o1-preview drop in the abstract to match Table 2”. Title, authors, categories, journal reference and CC BY 4.0 license were preserved. The submission agreement was accepted to carry out Brando's request: “We need to correct this mistake and upload a new version.”
