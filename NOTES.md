# NOTES.md — news-image-20261206

## Bounty
- Slug: u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1
- Title: Today's News in One Image: sum up Sunday 6 December 2026
- Prize: $5 total, 10 places. Deadline: 6 Dec 2026 22:35 WIB.
- Field at parent verification: 687. Blind rounds run (next round
  2026-12-06T01:02:52Z per RULES.txt); dev grade is a round score, not a
  provisional rate vs house images.

## Stories (verified live, see REVIEW.md for sources)
1. LEAD Gambia election — Reuters/AP, vote Sat 5 Dec, results due Sun 6 Dec.
2. Eisenkot Sunday deadline — Jerusalem Post/AP, deadline Sun 6 Dec.
3. Fujian tunnel fire, 26 dead — Xinhua/CCTV, reported Sat 5 Dec.
4. Trump names Waltz press secretary — CNN/NPR, announced Fri night, starts 1 Jan 2027.
5. F-16 down near Hormuz, pilot rescued by drone boat — WSJ, Fri 4 Dec.
6. ALSO Modi closes police chiefs' conference, Tirupati — PMO India, 6 Dec.

## Build
- `build_image.py` (PIL + DejaVu, written in this session) draws the
  1024x1024 front page and writes `entry.png` (~140 KB, under the 1 MiB cap).
- `main.py` (written in this session, stdlib only) copies the shipped
  `entry.png` to the output directory, verifying PNG format, dimensions
  (<=1024x1024) and size (<=1 MiB) first — so both runs are byte-identical.
- Same pattern as news-image-20261205 (dev rate 0.9656): shipped PNG +
  copying entrypoint, because PIL text rendering is far more readable at
  300 px than a hand-rolled stdlib PNG text renderer.

## Local verification
- Run twice, compare sha256 (see report to parent).
