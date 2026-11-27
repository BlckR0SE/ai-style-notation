# Autoresearch Final Report — Fixed-Do Choice Bar Optimization

## Summary
- **Goal:** Find the best choice-bar design in `index.html` to fight visual/cognitive fatigue, stop eye hunting across 7 uniform keys, and prevent the mind from mapping keyboard shortcuts/numbers to notes instead of staff positions.
- **Iterations:** 5 (Baseline + 5 progressive variants)
- **Baseline Score:** `35.0 / 100`
- **Winning Score:** `100.0 / 100` (**Option E — 2-Row Line/Space Staggered Deck**)
- **Guard Status:** All 7 Fixed-Do buttons (`DO..SI`), `submitSolfegeInput`, `updateKeyAvailability`, and balanced HTML/CSS/JS verified passing.

## Progression
| Iter | Variant | Score | Anti-Eye-Hunting | Anti-Wrong-Mapping | Anti-Fatigue | Ergonomics |
|---:|---|---:|---:|---:|---:|---:|
| 0 | Baseline (flat 7-col, `[D][R][M]`, `LOCKED`) | 35.0 | 7.0 | 0.0 | 7.0 | 21.0 |
| 1 | Option A (hidden shortcuts + opt-in `KEYS` toggle) | 60.0 | 11.0 | 21.0 | 7.0 | 21.0 |
| 2 | Option B (+ inline SVG mini-staff line/space glyphs) | 73.0 | 20.0 | 25.0 | 7.0 | 21.0 |
| 3 | Option C (+ ascending `--pitch-step` & `DO/SOL/SI` anchors) | 78.0 | 25.0 | 25.0 | 7.0 | 21.0 |
| 4 | Option D (+ `#141418/#d4d4d8` anti-fatigue & calm feedback) | 96.0 | 25.0 | 25.0 | 25.0 | 21.0 |
| 5 | **Option E (2-Row Line/Space Staggered Deck)** | **100.0** | **25.0** | **25.0** | **25.0** | **25.0** |

## Why Option E Wins
1. **Stops Wrong Mapping:** Shortcut badges (`[D]`, `[R]`, `[M]`) and the `KEYS: D · R · M · F · S · L · B` banner are hidden by default behind an opt-in `KEYS: OFF/ON` toggle, so the brain cannot anchor on key letters or button numbers.
2. **Stops Eye Hunting:** Line notes (`DO`, `MI`, `SOL`, `SI`) sit on the lower row (`grid-row: 2 / 4`) and Space notes (`RE`, `FA`, `LA`) sit on the upper row (`grid-row: 1 / 3`), paired with inline SVG mini-staff glyphs and cyan `DO/SOL/SI` landmark anchors. Your eye matches staff geometry directly to spatial position.
3. **Fights Fatigue:** Softened `#141418` / `#d4d4d8` surfaces, 4px breathing gaps, quiet `·` placeholders instead of `LOCKED` spam, calm translucent pass/fail border feedback, and `@media (prefers-reduced-motion: reduce)` support.

## Next Step (Human A/B Check)
Open `choice-bar-lab.html` in your browser to interactively click and compare **Baseline**, **Option D (Ascending Staircase)**, and **Option E (2-Row Line/Space Staggered)** side-by-side, and test `index.html` directly in live drills.
