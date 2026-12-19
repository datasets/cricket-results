Draws have become less common in Test cricket: 12% of Tests in 2020-2025, against 20% in the 2010s. Every men's Test, one-day international and T20 international with ball-by-ball data on Cricsheet, about 7,200 matches since 2002, with result, margin and toss. From Cricsheet.

This is a frozen snapshot, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **The disappearing draw.** 20% of men's Tests in 2010-2019 were drawn; in 2020-2025, 12%. In 2024 only 2 of 50 Tests ended in a draw, though 2026 so far is back near 2010s levels (7 of 31).
- **The toss hardly matters in one-day cricket.** In ODIs with a winner, the side that won the toss won 50% of the time (1,263 of 2,523).
- **Australia has won the most Tests** in the data (131), ahead of England (124), India (105) and South Africa (104).

## Data

### data/cricket-matches.csv

One row per match (7,245: 907 Tests, 2,653 ODIs and 3,685 T20Is): Cricsheet match id, format, start and end dates, season, teams, venue and city, event, toss winner and decision, result (win, draw, tie, no result), winner, margin in runs or wickets, whether by an innings, method (D/L or Awarded) and player of the match.

The rows are read from the "info" block of Cricsheet's match files; the ball-by-ball detail in those files is not included here.

## Caveats

- **Coverage.** Cricsheet covers matches it has ball-by-ball data for: Tests from December 2001, ODIs from 2002 and T20Is from 2005, with gaps in the early years, so counts before about 2007 understate the matches played.
- **Afghanistan is missing.** Cricsheet withholds matches involving the Afghanistan men's team, so their matches are not in this table.
- **Men's internationals only.** Women's matches and domestic leagues are on Cricsheet but not in this table.

## Source and licence

Source: Cricsheet (https://cricsheet.org), men's Test, ODI and T20I match data in JSON (format 1.3), downloaded from https://cricsheet.org/downloads/ on 19 December 2026. `archive/SHA256SUMS` records the zips' checksums (the zips themselves, about 50 MB, are not stored here) and `archive/licensing.html` Cricsheet's licensing page.

Licence: Open Data Commons Attribution License 1.0 (ODC-By), as Cricsheet states for its match data. Please credit Cricsheet.

## Upkeep

Frozen snapshot. Cricsheet adds matches within days; to update, run `scripts/fetch.sh` and `python3 scripts/build.py` and update the figures quoted here.
