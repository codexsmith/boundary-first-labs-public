# Convex Hull Algorithms as Models of Procedural Boundary Computation

Nicholas T. Smith, Boundary First Labs. Submission candidate v0.2, December 18, 2026.

## Run the bounded check

```
python3 verify.py
```

Python 3.12, standard library only. No installation, internet access, or writable directory is needed. The program prints JSON and exits nonzero on a failed assertion. Python optimization mode is rejected so that checks cannot silently disappear. `certxiv.json` selects this one script with a 45-second limit.

The check enumerates all **512 subsets** of the grid `{0,1,2} x {0,1,2}` and three further input-order/duplicate cases. For each, a monotone-chain routine supplies vertices and a separate membership-witness checker checks distinctness, input membership, hull coverage, and irredundancy. The code also checks the concrete source-loss, lower-stack, and deletion examples. Rational projection samples illustrate only interval membership; the paper gives the general geometric argument.

The finite check does **not** verify all inputs, the general closure/category propositions, or an integrated Boundary Algorithm provider. The intended certXiv route is **TCB-2 reproducible code**, subject to certXiv's own replay. No certXiv tier has yet been awarded.

## Files

| File | Purpose |
| --- | --- |
| `manuscript.pdf` | Submission manuscript |
| `manuscript.tex` | Matching editable source, including its bibliography |
| `representation_examples.pdf` | Vector figure used by the source |
| `references.bib` | Same seven reference keys, in BibTeX for the submission form |
| `verify.py` | Replay entry point |
| `certxiv.json` | Replay configuration |
| `claims_map.json` | Claim-to-source-label/evidence map; a package format, not a verified API schema |
| `CLAIM_STATUS.md` | Proof, computation, and open-obligation distinctions |

## Build the manuscript

Use a LaTeX installation with the packages listed in `manuscript.tex`, and run `pdflatex manuscript.tex` twice, or run `tectonic manuscript.tex`. The vector figure is included; matplotlib is not needed for replay or compilation. These build commands write files and are separate from the read-only code replay.

The mathematical content reconstructs established closure and categorical results in a task-relative boundary-computation comparison. It does not claim a new hull algorithm or a completed equivalence with the full Boundary Algorithm. The private author-held companion citation supplies program context; the proofs here are self-contained.

## Authorship and status

Nicholas T. Smith originated the comparison and directed the research framing. ChatGPT assisted with development, drafting, reference checks, code, and packaging. Human review of this submission candidate remains pending. Assistant-run code checks are not described as code personally run by the author.

This is a prepared repository tree, not a statement that a public repository or certXiv article exists. Publication licence and consent remain for the author to select. No new distribution licence is granted by this README.
