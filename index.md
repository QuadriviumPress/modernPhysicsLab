---
title: Modern Physics Laboratory
short_title: Contents
label: lab-index
---

# Modern Physics Laboratory

Fourteen experiments, one per week, one per chapter of *Modern Physics:
Relativity, Quantum Theory, and the Structure of Matter*. Most bench work is
planned for a three-hour laboratory period. Slow counting measurements,
especially the Week 14 muon telescope, need runs outside that period; arrange
these with the instructor. The experiments use apparatus that a small
department can maintain and are analyzed in Python.

## Who this book is for

Students taking a modern physics laboratory course will use these experiments to test models against measurements. Review graphing, basic calculus, and units before your first session. The opening guides introduce uncertainty and curve fitting.

## Start reading

Read [How to Use This Manual](front-matter/01-how-to-use-this-manual.md)
and [Laboratory Safety](front-matter/02-laboratory-safety.md) before the
[Michelson interferometer experiment](#exp-michelson). Complete the pre-lab
before coming to the bench. Use your measurements for the analysis and
post-lab questions.

**Worked examples** · [Timing a round trip](experiments/exp-02-speed-of-light.md#worked-02) · [Measuring a symmetric pattern](experiments/exp-05-diffraction-and-resolution.md#worked-05) · [Comparing counting runs](experiments/exp-13-counting-statistics-and-half-life.md#worked-13)

## Quick review

Try each question before opening it. Follow the link inside to review the topic.

```{admonition} How can you correct a recorded value while keeping the measurement traceable?
:class: dropdown qp-review

Keep the original entry legible. Record the correction and its reason beside it so a reader can reconstruct what changed.

[Review correcting notebook entries](front-matter/03-the-laboratory-notebook.md#quick-review-1)
```

```{admonition} Does averaging many readings remove a fixed zero offset?
:class: dropdown qp-review

The offset affects every reading in the same direction. Averaging can reduce random scatter, but the offset remains in the mean.

[Review systematic offsets](front-matter/04-uncertainty-and-curve-fitting.md#quick-review-2)
```

```{admonition} What might a curved pattern in the residuals of a straight-line fit tell you?
:class: dropdown qp-review

The pattern suggests systematic variation that the line misses. Check the model and the instrument response before interpreting the fitted slope.

[Review interpreting residuals](front-matter/04-uncertainty-and-curve-fitting.md#quick-review-3)
```

## The schedule

```{list-table} Weekly experiments and the chapter each accompanies
:header-rows: 1
:label: tbl-schedule

* - Week
  - Experiment
  - Chapter
  - Central measurement
* - 1
  - [Michelson Interferometer and the Ether Null Result](#exp-michelson)
  - 1
  - Laser wavelength at percent-level precision; sensitivity to a modeled ether drift
* - 2
  - [The Speed of Light](#exp-speed-of-light)
  - 2
  - Light's speed in air by time of flight over a few meters
* - 3
  - [Relativistic Electrons from Beta Decay](#exp-beta-electrons)
  - 3
  - Conditional $\beta$ endpoint estimate from the terminal absorption range; relativistic $v/c$
* - 4
  - [Interference of Light](#exp-interference)
  - 4
  - Slit separation; hair thickness from air-wedge fringes when resolved
* - 5
  - [Diffraction and the Resolution Limit](#exp-diffraction)
  - 5
  - Slit width, grating pitch, and the Rayleigh criterion
* - 6
  - [Planck's Constant from Light-Emitting Diodes](#exp-planck-leds)
  - 6
  - Conditional LED estimate of $h$; tungsten lamp's effective power–temperature exponent
* - 7
  - [The Quantum Eraser](#exp-quantum-eraser)
  - 7
  - Fringe visibility versus which-path information
* - 8
  - [Tunneling by Frustrated Total Internal Reflection](#exp-ftir-tunneling)
  - 8
  - Thick-gap transmission decay; comparison with a quantum barrier
* - 9
  - [Eigenmodes, Degeneracy, and Nodal Patterns](#exp-eigenmodes)
  - 9
  - Cavity resonances, symmetry splitting, and plate nodal patterns
* - 10
  - [The Balmer Series and the Rydberg Constant](#exp-balmer)
  - 10
  - Balmer line wavelengths and an uncertainty-bounded estimate of $R_{\mathrm H}$
* - 11
  - [Alkali Spectra and the Quantum Defect](#exp-quantum-defect)
  - 11
  - Sodium D splitting; state-specific defects where weak lines are detected
* - 12
  - [Molecular Fluorescence and the Stokes Shift](#exp-fluorescence)
  - 12
  - Absorption and emission spectra; Beer–Lambert law
* - 13
  - [Counting Statistics and Half-Life](#exp-counting-statistics)
  - 13
  - Poisson counting test, a half-life, and an effective gamma attenuation coefficient
* - 14
  - [A Cosmic-Ray Muon Telescope](#exp-muon-telescope)
  - 14
  - Penetrating-particle coincidences; angular trend with long runs; conditional muon survival model
```

## What every experiment file contains

Each experiment is a single self-contained Markdown file with the same
sections in the same order, so that a student who has done one lab knows where
to look in all the others:

1. **Objectives** — what you should be able to do afterwards.
2. **Textbook connection** — the sections of the chapter this lab tests.
3. **Theory** — the derivation you need, and nothing more.
4. **Pre-lab** — questions to be answered *in your notebook before you arrive*.
   These are collected at the start of the period.
5. **Apparatus** — a checklist of what is on the bench.
6. **Safety** — read it; the laser and source labs are not optional reading.
7. **Procedure** — numbered steps, with instructor checkpoints marked `[ ]`.
8. **Analysis** — what to fit, how, and with what uncertainty model. Python
   scaffolding is provided; the physics is not.
9. **Post-lab questions** — what goes in the discussion section of your report.
10. **Going further** — optional extensions for students who finish early.


**Python instead of point-and-click.** Analysis is done in Jupyter with
`numpy`, `scipy.optimize`, and `matplotlib`. Fits report uncertainties
using the model appropriate to the data, including Poisson likelihood
intervals for sparse counts. Quantitative results state a value, an
uncertainty or bound, and a unit. Old `.cap` and `.cmbl` data files remain
readable by exporting to CSV; see [](#python-toolkit).

**Uncertainty is the through-line.** Nearly every experiment produces a number
that has a known accepted value. The interesting question in each case is not
whether the number is close, but whether the *discrepancy is consistent with
the quoted uncertainty*. That question is worth more of the grade than the
measurement itself, and the [rubric](#lab-rubric) says so.

:::{note} A note on sources and safety
Radioactive sources, Class 2 and Class 3R lasers, and mains-powered heaters
appear in this manual. Every experiment that uses one carries a safety section
naming the specific hazard and control. Follow the institution's approved
procedures for the actual equipment, and read
[](#lab-safety) before Week 1.
:::

## Downloadable editions

<!-- export-downloads:start -->
The published site lists the available PDF and Word editions here, with their
export dates and source revisions. The website may contain more recent changes.
<!-- export-downloads:end -->
