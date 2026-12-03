# late-again-excuse — candidates log

Bounty: Late Again: Funniest One-Line Excuse (u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c), $2 winner-takes-all, Tier C light build.
Gate (no explicit char cap in requirements): one line, ≤ 140 chars. Entry: main.py writes LINE to /output/entry.txt.
Judge criteria (from the winning meeting-email bounty): laugh lands on its own, turn by last word, surprise, economy, recognition.

## Candidates (5, one device each)

| # | Device | Line | Chars |
|---|--------|------|-------|
| C1 | Specific odd number | Sorry I'm late again — my GPS sent me through three school zones and a parade for a man named Earl. | 99 |
| C2 | Self-reference | This is my third 'sorry I'm late' text this week, and I'm still typing it from the parking lot. | 95 |
| C3 | Deadpan literal | I'm late again because the snooze button keeps exactly its promise: nine minutes, every time. | 93 |
| C4 | Dialogue fragment | 'You said nine.' 'I did. The cat said eleven.' | 46 |
| C5 | Absurd exaggeration, true detail | I was on time until my neighbour's goose held the driveway hostage for forty minutes. | 85 |

## Pairwise tournament (10 pairs)

- C1 vs C2: C1 (parade for Earl is more surprising than the parking-lot text)
- C1 vs C3: C1 (snooze is a near-worn motif; GPS parade is fresher)
- C1 vs C4: C1 (dialogue is cute but thin, no measured detail)
- C1 vs C5: C5 (goose hostage is a stronger visual + "forty minutes" measured detail)
- C2 vs C3: C3 (deadpan snooze promise is a neater twist)
- C2 vs C4: C2 (parking-lot self-reference has more recognition)
- C2 vs C5: C5
- C3 vs C4: C3
- C3 vs C5: C5 (goose fresher than snooze)
- C4 vs C5: C5

Wins: C5 = 4, C1 = 3, C3 = 2, C2 = 1, C4 = 0. Top 2: C5, C1.

## Polish (3 tightened variants each)

C5:
- V5a: I was on time until my neighbour's goose held the driveway hostage for forty minutes. (85)
- V5b: I left on time; my neighbour's goose held the driveway hostage for forty minutes. (81)
- V5c: On time until my neighbour's goose took the driveway hostage for forty minutes. (79)

C1:
- V1a: Sorry I'm late again — my GPS sent me through three school zones and a parade for a man named Earl. (99)
- V1b: Late again — the GPS routed me through three school zones and a parade for a man named Earl. (92)
- V1c: My GPS took me through three school zones and a parade for a man named Earl. Sorry I'm late. (92)

Re-duel: V5b beats V1b, V5a beats V1a, V5c beats V1c — the goose line is tighter and its twist ("hostage") lands on the last word.

## Stress test vs 3 decent baselines

- B1: "Traffic was terrible, and my alarm didn't go off — again, I know, I'm sorry." → V5b wins (B1 is a worn motif, no twist)
- B2: "Sorry I'm late — I got stuck behind a tractor on a one-lane road for half an hour." → V5b wins (goose hostage is more absurd and surprising than a tractor)
- B3: "My car wouldn't start, the bus was full, and then I walked into the wrong building." → V5b wins (B3 is a list with no punchline; V5b is one twist, tighter)

Result: 3/3 wins. No re-polish needed.

## Final

**"I left on time; my neighbour's goose held the driveway hostage for forty minutes."** — 81 chars, one line. In main.py as LINE.
