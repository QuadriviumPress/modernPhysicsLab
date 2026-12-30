# AGENTS.md

## Standard

<!-- Bindery standard -->
This book follows the [QuadriviumPress MyST baseline](https://github.com/QuadriviumPress/bindery/blob/main/doc/myst-baseline.md) and the [presentation skill](https://github.com/QuadriviumPress/bindery/blob/main/skills/quadrivium-myst-presentation/SKILL.md).

Run `npm ci` before using the shared tools. Both `build` and `check` run
`myst-tools check-site`. Keep the page slugs in `scripts/site-check.json`
aligned with the TOC when renaming pages. For reviewed JPEG photographs,
`npx myst-tools photos images/photo.jpg` writes a sibling AVIF. Preserve
the original and its attribution.
<!-- End Bindery standard -->

## Commands

```bash
npm run start
npm run build
npm run verify
npm run check
npm run build:pdf
npm run build:docx
```

`npm run check` is the production-equivalent verification and HTML build.

## Intentional differences

- Print exports: `build:exports`, `build:pdf`, `build:docx`.

- `verify` runs `myst-tools structure` for labels, references, links, images, footnotes and fences. `check:project` (`scripts/verify-book.mjs`) holds the checks that only this book needs: the theory and apparatus figures of each experiment.
- Experiments live under `experiments/`, not `chapters/ch-NN-slug.md`. Instructor notes stay in `instructor/` and are excluded from the student build.
- No media plugins. The handouts do not embed simulations, animations, video, or H5P activities.

## Presentation gap

Experiment 5 includes a worked prediction with a dropdown solution. Keep assessed lab answers in the instructor notes. Regenerate the comparison panels with `python3 scripts/slit-comparison.py`.
