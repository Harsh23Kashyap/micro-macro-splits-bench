# Unslop review

Signs list: Unslop by Damir Sokolovsky, references/signs.md, CC BY 4.0, commit 620163e. Screenshots opened: 3 (qa/screenshots/desktop-home.png, qa/screenshots/phone-text-250.png, one crop of the phone 250% and tablet 200% screenshots, deleted after viewing).

## Audit of the first QA pass

- Surfaces and color: no gradients, glows, blobs or neon borders. One accent (fir #174528) on the finding rule, the primary buttons and the official diamonds; the BioKG diamond and its class label use the above-margin rust. No change.
- Type: weights 500 and 600 only, sentence case labels, tabular figures in the sheet, tables and strip. No change.
- Icons: none apart from the three legend glyphs, which are the strip's own marks. No change.
- Spacing: 4px steps; bench cards share one padding and one row height. No change.
- Copy: no exclamation marks, hype words or greeting headline; differences state what they compare to ("official minus mean"). Found: the phone 250% heading broke inside a word ("benchmar / k's"). Fixed by shortening the heading to "Do benchmark test splits hold the multi-answer queries a random split would?" and a smaller phone heading size.
- Components: one chart, one bench, one primary action per area. Found: the loaded status line sat above the heading at body size and read like a page label. Fixed by setting it in small muted sans text; it stays visible so the live region keeps working and the narrow-text check passes.
- Landing and hero: no pill badge, no stacked buttons, no social proof. No change.
- Visuals: the only visual is the draw strip, drawn from data.json. No change.
- Motion: one user-started, finite lane reveal; hidden under reduced motion; pauses on hidden tabs. Found: the Pause button showed at rest because `.button` set `display` over `[hidden]`. Fixed with a global `[hidden] { display: none !important; }`.
- Template look: neutrals are a cool grey-green ramp tinted toward the accent, not a pure grey page; the headline names this study's own object.

## Result

QA reruns after the fixes: 39 of 39 checks passed (earlier reports in qa/history/). Not verified: a spoken screen-reader session and a usability study with people.
