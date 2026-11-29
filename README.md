# A simultaneous adapted Ray–Knight coupling

<!-- verification-workflow-badges -->
[![Repository verification](https://github.com/DannyExperiments/simultaneous-ray-knight-coupling/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/simultaneous-ray-knight-coupling/actions/workflows/verify.yml) [![Finite diagnostic](https://github.com/DannyExperiments/simultaneous-ray-knight-coupling/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/simultaneous-ray-knight-coupling/actions/workflows/diagnostics.yml) [![Partial Lean check](https://github.com/DannyExperiments/simultaneous-ray-knight-coupling/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/simultaneous-ray-knight-coupling/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/simultaneous-ray-knight-coupling/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/simultaneous-ray-knight-coupling/actions/workflows/pdf.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24649958.svg)](https://doi.org/10.5281/zenodo.24649958)
<!-- /verification-workflow-badges -->

A single càdlàg family of pinned Gaussian free fields can be coupled to the inverse-root-local-time field of the finite wired walk. It has the prescribed Gaussian marginal at each deterministic time. Its past is independent of future local-time increments. The square-minus-local-time vector is constant for all times on one event of probability one. [Biskup’s Question 2.15](https://arxiv.org/pdf/2502.09853v1#page=20)

[Manuscript PDF](paper/main.pdf) · [Complete proof](proof/PROOF.md) · [Interactive example](figures/explore.html) · [Reproduce](REPRODUCIBILITY.md)

## One set of clocks

Use the fixed-time second Ray–Knight theorem for the radii. Sample conditional signs by comparing a single shared family of exponential clocks at all times. Between jumps of the radius, the log-clock scores are affine in the shift. At a tied minimum choose the line of smallest slope, giving a right-continuous selection using current data and independent seeds.

![One-coordinate example of a right-continuous sign switch at an affine crossing](figures/guide.gif)

## Evidence

- [Partial Lean](formalization/) verifies the exact smaller-slope and equal-slope identities and the sign-invariant squared-radius identity over integers.
- The finite diagnostic exercises 16,045 exact affine-envelope intervals and tie cases over rational parameters.
- [Mathematical audit](audits/MATHEMATICS.md) · [Literature review](audits/PRIORITY.md) · [Release status](STATUS.md)

<!-- rotating-coordinate-model -->

## Rotating coordinate model

![One race supplies signs at every time, rotating orthographic view](figures/rotate.gif)

[Open the interactive 3D model](figures/rotate.html). Drag to rotate, or use the keyboard controls. Select a plotted point to inspect its coordinates.

<!-- /rotating-coordinate-model -->
