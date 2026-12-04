# Plecative Arithmetic

### Cyclic Orientation, Deferred Cancellation, and the Dynamics of Three-Sign Numbers

**Author:** Hrishiman Arya  
**Version:** 0.3 (December 4, 2026)  
**Status:** Independent exploratory manuscript; not peer reviewed.

## Overview

This investigation develops a three-sign arithmetic in which positive, negative and plecative orientations compose cyclically under multiplication. Addition cancels magnitudes on distinct orientations, yielding a commutative but non-associative operation.

An extended three-component representation retains directional information and supports associative arithmetic through cyclic convolution. A nonlinear reduction recovers single-orientation results.

## Research topics

- Algebraic properties and the obstruction to associative pairwise cancellation
- Evaluation-order dependence and deferred cancellation
- Hidden states, cancellation zeros and disturbance-based reconstruction
- Fourier analysis of repeated multiplication and finite-time cancellation
- Reduced polynomial roots, including continuous intervals of solutions
- Possible generalization to higher numbers of orientations

## Research files

| File | Description |
| --- | --- |
| [plecative_v03.pdf](plecative_v03.pdf) | Compiled manuscript for reading and download |
| [plecative_v03.tex](plecative_v03.tex) | Complete LaTeX manuscript, including definitions, proofs and references |
| [plecative_verify.py](plecative_verify.py) | Computational verification script |
| [CITATION.cff](CITATION.cff) | Citation metadata |

## Reproducibility

Run the verification script with Python 3 (standard library only):

```sh
python plecative_verify.py
```

Compile the manuscript using a LaTeX installation with TikZ and the packages listed in the source:

```sh
pdflatex plecative_v03.tex
pdflatex plecative_v03.tex
```

Computational tests support the analytical investigation but do not replace proofs or independent review.

## Citation

Arya, H. (2026). *Plecative Arithmetic: Cyclic Orientation, Deferred Cancellation, and the Dynamics of Three-Sign Numbers*. Version 0.3. Independent exploratory manuscript. https://github.com/hrishiman-dev/plecative-arithmetic

## Research status and attribution

The manuscript acknowledges related mathematical literature. The originality of the specific construction and results relative to prior research remains to be established. Independent mathematical feedback is welcome.

Generative AI assisted with mathematical formalization, proof development, a preliminary literature search, computational verification, and manuscript preparation. The author retains responsibility for the content. The work has not undergone independent peer review, and neither originality nor priority has been established.

Copyright © 2026 Hrishiman Arya, to the extent applicable to original human-authored material. Please cite the work when referencing it. No general reuse license is granted.
