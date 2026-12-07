# UI spec: official test splits against random resplits

## Audience and job

Readers who know link prediction or knowledge graph benchmarks, including the paper's authors. One job: see whether each benchmark's official test split holds the share of multi-answer queries that a random split of the same size would give, then open one split and check the counts behind it.

## Direction

- Product: a study page that sets one paper's query counts beside a resplit test and lets a reader inspect and export one benchmark's split card.
- Character: exact, quiet, countable.
- World: a draw from a pool. Every test split is one draw of triples from the whole graph; the resplits are 50 more draws from the same pool. The page looks like a tally sheet next to a lottery drum's record: ruled lanes, plain numbers, one solid mark for the draw that was published.
- Moment: the draw strip. Seven lanes, one per evaluation benchmark, each showing the hatched range of 50 resplit shares, a tick at their mean, a bracket for the 1 point margin and a solid diamond for the official split. This is the only place the accent is used at full strength.
- Signature: the solid diamond for "the published draw", reused as the small marker beside the selected benchmark in the bench and in the export button label area.

## Type pairing

- Headings, labels and figures: Avenir Next (macOS system face), weights 500 and 600 only, tabular figures for every number. Fallback: "Segoe UI", system-ui, sans-serif.
- Text: Charter (macOS system face), 400, for paragraphs. Fallback: "Bitstream Charter", Georgia, serif.
- No web font download, so the page makes no font request.
- Scale: 1.25 ratio from a 1.0625rem body; h1 2.1rem, h2 1.45rem, h3 1.15rem.

## Palette

Cool grey-green neutrals tinted toward the fir accent; surfaces stay neutral so the strip carries the colour.

| Role | Light | Dark |
|---|---|---|
| Page | #f4f6f3 | #111613 |
| Raised surface | #ffffff | #1a201c |
| Primary text | #18201b | #e4eae5 |
| Secondary text | #46514a | #b4beb7 |
| Hairline | #18201b at 12% | #e4eae5 at 14% |
| Accent (fir) | #174528 | #8fd0a4 |
| Resplit range ink | #5d6a62 | #9aa79f |
| Above-margin mark | #8a3b12 | #f0a57a |

Contrast for every pair is declared in palette.json and checked by the QA runner.

## Spacing

4px grid. Page edge 24 (phone 16), section gap 64, card padding 24, list row gap 8. Controls at least 44 tall.

## Layout archetype

1. First screen, two columns on desktop: left holds the question, the finding with its denominator, the control result and the action ("Open the BioKG split"); right holds the draw strip. On tablet and phone the strip drops below the text.
2. Two halves, each with its own heading: "The paper" (what it set out to do, its method in plain terms, what we reproduced and how close) and "Our resplit test" (the extension and its result).
3. The split bench: one application view. Dataset picker (radio group of seven), evidence sheet for the selected split, a compare picker for a second split, a two-column comparison, and "Download split card".
4. Closed disclosures: methods, limits, evidence and sources and licenses.

## Signature visualisation

The draw strip, an inline SVG built from data.json. x axis: share of macro queries that are non-singleton, per lane scaled around that lane's resplit mean, plotted as points relative to the mean (minus 1.5 to plus 1.5) so the 1 point margin is the same width on every lane. Hatched bar from resplit minimum to maximum, thin tick at the mean, light bracket at minus 1 and plus 1, diamond at the official share. Lane label on the left with the dataset name; class text ("equivalent" or "above") on the right. A text table with the same values sits in the evidence disclosure for screen readers and for anyone who wants numbers.

## Control states

- Radio cards: rest (hairline), hover (surface step), focus (3px outline in text colour), checked (accent left rule and accent diamond).
- Buttons: one primary (accent fill, white text), one secondary (hairline). Disabled state not used.
- Loading: status line with aria-busy. Error: explanation and Retry.

## Motion

One optional, user-started "Draw the resplits" playback in the strip: it reveals the seven lanes one at a time over 7 steps of 450 ms, then stops. Pause button, stops on hidden tabs. Under reduced motion the button is hidden and every lane is drawn at once.

## Copy tone

Plain and specific, sentence case, no exclamation marks, numbers with denominators, every number from claims.json. The finding headline names the benchmark count. The BioKG difference is stated as a difference, not an alarm.

## References used

1. The paper's own Table 1 layout (dataset rows, count columns): set the order of lanes and the bench's evidence fields.
2. Tufte-style range plots (min to max bar with a mean tick): chose the hatched range bar over a histogram, since per-seed shares are not stored.
3. Unslop signs list (Damir Sokolovsky, CC BY 4.0): no uppercase tracked labels, two weights, one accent used once or twice per screen.
4. Lab tally sheets with ruled lanes: hairline lane rules and tabular figures.
