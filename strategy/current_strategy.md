# Current strategy: v7 (2026-11-29)

This file is the only source for content priorities. Slots and limits are in `config/publishing_schedule.json`, platform rules in `config/platform_rules.json`, brand in `config/brand_rules.json`. The history of how we got here is in `history/changelog.md`, which is not a rule source.

## Situation (TikTok analytics, Oct 31 – Nov 27)
726K views, but only 1.5K profile views (0.2 %) and +239 followers (0.03 %). Fewer than 1,000 followers in total. Reach is not the bottleneck. Conversion is: 99.8 % of viewers never open the profile. The goal for the next 30 days is to turn existing reach into returning viewers, not to post more. The owner's long-term goal is both community and income.

## Three series (one brand, one look, English)
| Series | Content | Goal | Main platform |
|---|---|---|---|
| **LEONIDA FILES** | easter eggs, mysteries, hidden details | reach + follows | TikTok slideshow (FILES slot) |
| **LEONIDA INTEL** | locations, cars, weapons, money spots, lists, how-tos | saves + search | TikTok slideshow (INTEL slot), IG carousel |
| **LEONIDA AFTER DARK** | cinematic /edit vibe edits, atmosphere, trailer moments | brand identity | TikTok AFTER DARK slot (paused, owner request only) |

Every post must visibly belong to a series (series tag + number on the cover). FILES and INTEL are numbered as one running database (`FILE #004`). A new entry is recorded in `knowledge/leonida_db.csv` when it is built. Follow CTAs promise the series' value (see brand_rules), not a fake "Part 2".

## Priorities (in this order)
1. **TikTok slideshows**: FILES and INTEL, **3 per day** (owner 2026-12-13: 1 per day is too few). Built by the owner's **slideshow agent**, not by the content run (see autonomy model). This is our strongest repeatable format: Platinum 433K, Hurricane 38.7K @48 h, Supercars 10K @24 h. Lists of many cool things beat single items. Topics first: easter egg locations, secret/gold weapons, hidden cars, money spots.
2. **YouTube guide Shorts**: YouTube is the guide platform (Serial killer quest 17.8K, Porsche 5.8K, vs 425-1.2K for the same guides on TikTok). Secret quests and concrete hidden rewards win.
3. **Instagram, 30-day test**: own Reels (3-4 per week) plus INTEL carousels with their own captions, measured by follows per 1,000 accounts reached and saves. Best IG so far: serial killer guide, 504 views / 36 saves.
4. **AFTER DARK edits**: PAUSED by owner 2026-12-09. The content run never builds or schedules one on its own; only on explicit owner request or hand-over (high quality, consistent end card).
5. **X**: official breaking news only.

Effort split (a guide, not a measured optimum): TikTok 50 % · YouTube 30 % · Instagram 17 % · X 3 %.

## 30-day experiment (2026-11-29 → 2026-12-28)
| Format | Frequency | Goal |
|---|---|---|
| FILES slideshow | 1-2 per day | reach + follows |
| INTEL slideshow | 1-2 per day | saves + search |
| (FILES + INTEL together) | 3 per day (owner 2026-12-13) | built by the slideshow agent |
| Own YouTube Short | 1 per day (target, not mandatory) | YT growth |
| Instagram Reel / carousel | 3-4 per week | platform test |
| AFTER DARK edit | paused (owner request only) | brand |
| X news | when there is news | info channel |

The tests are in `analytics/experiments.csv` and the targets in `analytics/growth_targets.json`. Run one test per audience at a time, never all of them together.

## Still true (owner-proven, kept)
- Streamer re-cuts (German) only for a clear banger. They bring views, not followers.
- Hooks: clickbait, ragebait and made-up hype stats are allowed in hooks and end questions. Game facts are never invented (CLAUDE.md hard rules).
- End questions must give people something to correct or argue about ("Which one did I miss? 👇"), never a neutral A/B.
- Search: the exact search phrase goes on the cover and is the first words of the caption.
- No rewinside clips.

## Autonomy model
The agent decides within the strategy. The owner decides the strategy.
- **Agent alone:** research, ideas, building, QA, publishing within the schedule, metrics, tests already listed in experiments.csv, learning notes.
- **Division of work (owner 2026-12-13):** the content run focuses on ANALYSIS (metrics, scoreboard, learning, topic orders) and on SCHEDULING. It does NOT build slideshows: it writes data-backed topic orders for the slideshow agent into `media/slideshow_queue.md` ("ORDERS FOR THE SLIDESHOW AGENT": slot, series, topic, source link, why) and schedules the finished slideshows the agent hands over (QA first). If a slideshow slot has no hand-over, it stays empty and the final message says so.
  - Slideshow agent = its own scheduled routine **"ne0nleonida slideshow run"** (owner 2026-12-13, variant A; prompt: `routines/slideshow_run.md`, runs at `slideshow_runs` in config/publishing_schedule.json). It builds from the ORDERS and hands over with a READY line; the 08:34 content run schedules 11:30 + 14:30, the 13:34 run schedules 18:30. The 18:34 content run (or the evening review) writes the NEXT day's orders so the 06:04 slideshow run has them; without orders the slideshow run picks topics itself. The "slideshows" chat stays available for owner requests.
  - YouTube guide Shorts are built by the subagent **guide-video** (`.claude/agents/guide-video.md`, model sonnet), which the content run starts with the Agent tool for an open YT guide slot; it builds + QAs + pushes and returns file, title and caption, the content run checks the preview and schedules.
- **Owner:** new formats, brand or identity changes, strategy and schedule changes, new publishing rules, unclear copyright cases, safety limits. Money is never spent.
- Owner feedback goes into `owner_feedback.md` first. Once the owner has approved it there, the agent puts it into the one config, skill or strategy file it belongs to and adds a line to `history/changelog.md`. A lesson the agent draws from its own data stays a hypothesis in learning.md until the owner approves it.
