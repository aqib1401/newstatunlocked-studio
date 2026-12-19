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

## Dec 17 daily
- x03 breath ranking: 1,392 views, 14 likes, 2 comments ~36 h after going public. x15 falcon (public Dec 16 11 PM PKT) not readable via free API yet.
- Niche check (free YouTube search): bite-force rankings strong and recent (two 1.3-1.4M view uploads in 2025-26, dog-breed bite force 1.3-1.5M); animal lifespan comparisons also huge (2.7M, 6.6M). Made x19 bite force ranking, 22 s.
- Next candidates: animal lifespans ranked, dog breeds by bite force.

## Dec 18 daily
- Numbers (Monid free, ~05:38Z): x19 crocodile 1,080 views / 7 likes / 0 comments ~12 h after public; x15 falcon 1,316 / 18 / 0 at ~36 h; x03 breath 1,403 / 14 / 2 at ~60 h. Pattern: each ranking reaches ~1.1-1.3K in the first 12 h, then flattens (same ~1K test pool as the old format). Comments near zero.
- Adjustment: keep the 22-25 s ranking, bigger topic (lifespans: 6.6M, 4.0M, 2.7M long-form 2025-26), and end on a direct question with an on-screen "WHICH ONE?" to test comments.
- Made x20 "This Shark Can Live 400 Years" (dog 12, you 73, giant tortoise 190, bowhead 200+, Greenland shark ~400), 23 s, voice check OK.

## Dec 19 daily
- Shark lifespan (question ending): 1,277 views, 20 likes, 2 comments at ~12 h. Best ranking so far and first with comments; crocodile 1,144/0, falcon 1,322/0 at 1.5-2.5 days.
- Keep the question ending. Niche: ocean size comparisons 16-53M views. x21 = ocean giants by length vs you, 20 s.
