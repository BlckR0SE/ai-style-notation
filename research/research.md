# Research: Optimal Choice Bar for Fixed-Do Sight-Reading Trainer

## Goal
Design, implement, and test distinct choice-bar architectures in `index.html` to find the best layout and interaction model that:
1. **Fights visual & cognitive fatigue** during sustained sight-reading drills.
2. **Stops the eye from hunting** across 7 uniform horizontal buttons.
3. **Stops the mind from wrongly mapping** keyboard shortcut letters/numbers (`[D]`, `[R]`, `[M]`, `[B]`, `1-7`) to notes instead of mapping **staff position -> note**.

## Success Metric
- **Metric:** `ergonomic_cognitive_score` (0–100 composite across Anti-Eye-Hunting, Anti-Wrong-Mapping, Anti-Fatigue, and Ergonomics/Fitts's Law)
- **Target:** `>= 90.0` (plus an interactive A/B preview lab `choice-bar-lab.html` for human verification)
- **Direction:** Maximize

## Constraints
- **Max iterations:** 8
- **Time budget per experiment:** 5 minutes
- **Pause for review every:** never
- **Evaluator:** `python research/evaluate.py`
- **Keep policy:** `score_improvement`
- **Guard:** All 7 Fixed-Do buttons (`DO..SI`), `submitSolfegeInput`, `updateKeyAvailability`, balanced `<style>`/`<script>` tags, and existing drill modes must remain 100% functional.
- **Noise runs:** 1 (deterministic evaluator)
- **Min delta:** 0

## Current Approach
Baseline `index.html`: flat 7-column `.solfege-grid` with uniform monochrome rectangles, prominent `[D] [R] [M]` shortcut badges, `LOCKED` text in inactive slots, `KEYS: D · R · M · F · S · L · B` HUD hint, and high-contrast `#22C55E`/`#F97316` full-tile flashes.

## Search Space
- **Allowed changes:** `.solfege-grid`, `.note-key`, `#hud-hint`, choice bar HTML/CSS/JS in `index.html`, plus `research/` logs and `choice-bar-lab.html` A/B preview.
- **Forbidden changes:** Core pitch catalog (`NOTE_CATALOG`), staff SVG geometry, audio synthesis engine, mode state machine (`pretrain`, `backprop`, `test`).

## Context & References
- `index.html`
- `research/baseline_index.html`

---

## History
| # | Change | Metric | Result | Timestamp |
|---|--------|--------|--------|-----------|
| 0 | Baseline flat 7-column bar with [D]/[R]/[M] badges and LOCKED text | 35.00 | baseline | 2026-11-27 19:28 |
| 1 | Option A: Hide [D]/[R]/[M] badges by default, opt-in KEYS toggle, remove LOCKED spam | 60.00 | kept | 2026-11-27 19:29 |
| 2 | Option B: Inline SVG mini-staff line/space glyphs on each key | 73.00 | kept | 2026-11-27 19:29 |
| 3 | Option C: Ascending --pitch-step staircase + DO/SOL/SI landmark anchors | 78.00 | kept | 2026-11-27 19:30 |
| 4 | Option D: Anti-fatigue #141418/#d4d4d8 palette, calm border/tint feedback, 84px+ staircase | 96.00 | kept | 2026-11-27 19:30 |
| 5 | Option E: 2-row Line/Space staggered deck + mini-staff glyphs + anti-fatigue palette + opt-in shortcuts | 100.00 | kept | 2026-11-27 19:31 |
