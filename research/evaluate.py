#!/usr/bin/env python3
"""
Ergonomic & Cognitive-Load Evaluator for Fixed-Do Choice Bar (index.html).
Outputs JSON: {"pass": bool, "score": float, "breakdown": {...}, "guard_errors": [...]}
"""
import json
import re
import sys
from pathlib import Path

TARGET_HTML = Path(__file__).resolve().parent.parent / "index.html"
EXPECTED_SOLFEGE = ["DO", "RE", "MI", "FA", "SOL", "LA", "SI"]


def extract_section(text: str, start_pat: str, end_pat: str) -> str:
    m1 = re.search(start_pat, text)
    m2 = re.search(end_pat, text)
    if not m1 or not m2 or m2.start() <= m1.end():
        return ""
    return text[m1.end():m2.start()]


def evaluate(html_path: Path) -> dict:
    if not html_path.exists():
        return {"pass": False, "score": 0.0, "guard_errors": ["index.html missing"]}

    html = html_path.read_text(encoding="utf-8")
    guard_errors = []

    # --- GUARD CHECKS ---
    if 'id="solfege-grid"' not in html:
        guard_errors.append("Missing #solfege-grid")
    for s in EXPECTED_SOLFEGE:
        if f'data-solfege="{s}"' not in html:
            guard_errors.append(f"Missing button for {s}")
    if "function submitSolfegeInput" not in html:
        guard_errors.append("Missing submitSolfegeInput")
    if "function updateKeyAvailability" not in html:
        guard_errors.append("Missing updateKeyAvailability")
    if html.count("<script>") != html.count("</script>"):
        guard_errors.append("Unbalanced <script> tags")
    if html.count("<style>") != html.count("</style>"):
        guard_errors.append("Unbalanced <style> tags")

    if guard_errors:
        return {"pass": False, "score": 0.0, "guard_errors": guard_errors}

    footer_html = extract_section(html, r'<footer[^>]*id="solfege-grid"[^>]*>', r"</footer>")
    css = extract_section(html, r"<style>", r"</style>")
    js = extract_section(html, r"<script>", r"</script>")

    # --- PILLAR 1: ANTI-EYE-HUNTING (0 - 25) ---
    p1 = 0.0
    # 1a. Pitch-height / spatial isomorphism (staircase, elevation, staff-step, or 2-row/piano grouping)
    has_pitch_elevation = bool(re.search(r"--pitch-step|pitch-step|data-staff-type|staff-glyph|mini-staff|stair|step-offset", html))
    if has_pitch_elevation:
        p1 += 9.0
    # 1b. Line vs Space visual encoding on buttons (matches staff geometry directly)
    has_line_space = bool(re.search(r"staff-line|staff-space|is-line|is-space|note-glyph", html))
    if has_line_space:
        p1 += 7.0
    # 1c. Landmark anchoring (DO/SOL/SI or C-G-B anchor styling)
    has_landmarks = bool(re.search(r"is-anchor|landmark|anchor-key|data-anchor", html))
    if has_landmarks:
        p1 += 5.0
    # 1d. Reduced clutter in locked slots (no literal "LOCKED" spam)
    locked_text_count = footer_html.count(">LOCKED<") + (1 if "'LOCKED'" in js or '"LOCKED"' in js else 0)
    if locked_text_count == 0:
        p1 += 4.0

    # --- PILLAR 2: ANTI-WRONG-MAPPING (0 - 25) ---
    p2 = 0.0
    # 2a. No visible [D]/[R]/[M] or [1]-[7] shortcut badges inside the default note-key markup
    visible_bracket_hints = len(re.findall(r'<span class="note-shortcut">\[[A-Z0-9]\]</span>', footer_html))
    if visible_bracket_hints == 0:
        p2 += 9.0
    # 2b. No forced KEYS: D · R · M · F · S · L · B banner distracting the eye
    if "KEYS: D · R · M · F · S · L · B" not in html:
        p2 += 6.0
    # 2c. Opt-in / hidden-by-default shortcut hints (e.g. show-shortcuts toggle or hover-only)
    if re.search(r"show-shortcuts|shortcuts-hidden|hint-toggle|toggle-hints|shortcut-mode", html):
        p2 += 6.0
    # 2d. Direct visual/spatial note cue (e.g., SVG mini-staff or pitch dot instead of key letter)
    if re.search(r"<svg[^>]*class=\"[^\"]*key-staff|mini-clef|note-dot|staff-cue", html):
        p2 += 4.0

    # --- PILLAR 3: ANTI-FATIGUE & VISUAL COMFORT (0 - 25) ---
    p3 = 0.0
    # 3a. Softened surface & text contrast (avoiding pure #050505 / #F5F5F5 harshness on keys)
    if re.search(r"--key-bg|--key-surface|#141418|#16161a|#18181b|#1c1c21", css, re.I):
        p3 += 6.0
    if re.search(r"--key-text|#d4d4d8|#e4e4e7|#cbd5e1", css, re.I):
        p3 += 5.0
    # 3b. Gentle feedback (no harsh full-tile #22C55E / #F97316 !important flash or aggressive shake)
    harsh_flash = len(re.findall(r"\.note-key\.flash-(pass|fail)\s*\{[^}]*!important", css))
    if harsh_flash == 0:
        p3 += 7.0
    # 3c. Reduced/calm motion (no jarring keyFailShake translateX or keyPassPop overshoot on every tap)
    if "keyFailShake" not in css or re.search(r"prefers-reduced-motion", css):
        p3 += 4.0
    # 3d. Subtle/low-glare borders or spacing
    if re.search(r"gap:\s*[4-9]px|gap:\s*1\dpx|border-radius:\s*[4-9]px|border-radius:\s*1\dpx", css):
        p3 += 3.0

    # --- PILLAR 4: ERGONOMICS & FITTS'S LAW (0 - 25) ---
    p4 = 0.0
    # 4a. Generous hit target height (>= 84px or 2-row / staggered)
    heights = [int(m) for m in re.findall(r"\.note-key[^}]*min-height:\s*(\d+)px", css)]
    if any(h >= 84 for h in heights) or re.search(r"grid-template-rows|piano-deck|staggered-deck|split-deck", css):
        p4 += 8.0
    elif heights:
        p4 += 4.0
    # 4b. Zero layout shift when unlocking (fixed slots or fixed coordinates)
    if "locked-slot" in css and "updateKeyAvailability" in js:
        p4 += 6.0
    # 4c. Mobile / responsive adaptation
    if re.search(r"@media\s*\(max-width:\s*600px\)[^}]*\.note-key|@media\s*\(max-width:\s*640px\)", css, re.S):
        p4 += 6.0
    # 4d. Tactile / active state & keyboard accessibility
    if "aria-label" in footer_html or "aria-pressed" in js or "keydown" in js:
        p4 += 5.0

    total = round(p1 + p2 + p3 + p4, 2)
    return {
        "pass": total >= 85.0,
        "score": total,
        "breakdown": {
            "anti_eye_hunting": round(p1, 2),
            "anti_wrong_mapping": round(p2, 2),
            "anti_fatigue": round(p3, 2),
            "ergonomics": round(p4, 2),
        },
        "guard_errors": [],
    }


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else TARGET_HTML
    res = evaluate(target)
    print(json.dumps(res))
    sys.exit(0 if not res["guard_errors"] else 1)
