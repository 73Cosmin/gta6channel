# Analytics rules (v7, 2026-11-29)

## Measuring windows
| Read | Purpose | Allowed conclusion |
|---|---|---|
| **3 h** | technical check (did it post, sound ok, early signal) | none. A post is never a loser at 3 h |
| **24 h** | standard comparison point for all videos | video winner or loser |
| **72 h** | slideshows (they grow in waves for days) | slideshow winner or loser |
| **7 d** | long-term, follow effect, search tail | series and format decisions |

Only compare reads from the same window. Never compare a 3 h read with a 24 h read. Never delete a post before its 24 h read (slideshows: 72 h).

## KPIs (per post, where available)
views · profile visits / views · follows / views · follows / profile visits · shares / views · saves / views · comments / views · avg watch time · completion rate.
- Slideshows: weight **saves + shares** and profile visits most.
- Edits: watch time, completion, shares.
- Instagram: follows per 1,000 accounts reached and saves.

## Data sources
Every number in `scoreboard.csv` names its source in `metrics_source`: `buffer`, `tiktok_owner` (screenshot or Studio read from the owner), `yt_studio` or `ig_insights`. Never mix sources silently, and never guess.
**Buffer shows nothing for 0-24 h on the posts that matter** (owner-posted slideshows, YouTube). So at 24 h and 72 h the run's final message asks the owner for a one-line read of those posts (views / saves / shares / profile visits), instead of carrying zeros.

## scoreboard.csv columns
`views_3h, views_12h, views_24h, views_72h, views_7d` hold the reads per window. `profile_visits, follows, avg_watch_s, completion_pct` are filled when known. `series` is FILES, INTEL, AFTER DARK or none. A read that doesn't fit a window goes in `notes` with its age (e.g. `9.1K @31 h owner`). The old rows keep their notes as they are.

## Tests (`analytics/experiments.csv`)
- One variable per test. Write the hypothesis, control, variant and success metric down before building.
- At least 6 posts per group, evaluated at the test's window. That's a practical minimum, not statistical proof. With very different topics, treat the result as a hypothesis.
- Use the big hits as reference points (Platinum 433K, Hurricane 38.7K), not as the expected value. Outliers (Delfin 120K, Monte mentality 15K) are not norms.
- When a test ends, set `status` to done, fill in `result`, and write one line in learning.md. A rule change still needs the owner (strategy/current_strategy.md → autonomy model).

## learning.md entry format (new entries)
```
- (YYYY-MM-DD HH:MM, source) OBSERVATION: what happened, with numbers and read window
  HYPOTHESIS: why it might have happened
  EVIDENCE: n posts that support it (and which)
  ACTION: what we test next (test_id)
  APPROVAL: owner-approved rule? yes / no (no = stays a hypothesis)
```
