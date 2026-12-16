# Growth experiment, Dec 11-25 2026

Aqib handed New Stat Unlocked to one Claude task for 2 weeks to test a clearly different pattern.
Old-format daily runs are paused (see PIPELINE.md). Old scheduled Shorts move to Dec 26+.

## Why
28-day data (Dec 11): 38.5% of Shorts-feed viewers swipe away in the first 1-2 s; the rest watch well
(EP53 69.6% stayed). Every Short stalls near the ~1K test pool. The "What if..." niche is flooded.

## The new pattern
- 15-40 s, voiced by the channel voice, no "What if" title card or preamble.
- Frame 1 = the payoff already in motion with a big title of the punch number; first spoken line is the punch.
- Bright colours, a new scene every ~3 s, loops back to the first shot where possible.
- Three arms, rotated, then exploit the winner:
  - A "Absurd math": everyday thing x giant real number (x01 billion, x02 Earth day)
  - B "Ranked": top-5 countdown with markers (x03 breath, x04 hottest)
  - C "Pick one": two options with a catch, ends on a question (x05 penny, x06 freeze/rewind)
- Real titles in the Studio TITLE field (not the description's first line).

## Build
`experiment/<id>/build.py` writes episode.json + voice_request.json. Pushing an episode.json triggers
`.github/workflows/experiment.yml` -> `tools/experiment_build.py` (voice, align, preview, render) and commits
`experiment/<id>/out/ep<id>.mp4`. Upload details are in `experiment/<id>/upload.md`.

## Log
| id | arm | title | published | views 48h | stayed % | notes |
|---|---|---|---|---|---|---|

## Batch 2 (Dec 12)
A: x07 paper folds to the Moon, x08 billion-dollar stack. B: x09 deepest places, x10 tallest things (Olympus Mons). C: x11 ant or giant, x12 Venus day or Mars year.

## Dec 13 baseline (old format, Zernio)
- Views 813-1562 per Short over 5-8 days. Short/curiosity hooks (atom, weightless) beat the 110s life-backwards one. Experiment numbers still pending.

## Dec 16 first experiment read
- x03 animal ranking, 23 s: 1,303 views in ~10 h vs old format ~1,000-1,500 over 5-8 days. Lean into short animal/nature rankings; test x15 next.
