# Changelog

This is history only, never a rule source. Current rules live in CLAUDE.md, config/, strategy/ and the skills. Old full versions are in history/archive/.

## 2026-11-29: Strategy v7 + new rule structure (owner: "alles umsetzen außer Punkt 7 Risiken", ChatGPT review)
Changed:
- **One rule, one place.** CLAUDE.md now holds only role, sources of truth, hard rules, publishing authority and the run order. Slots and limits are in config/publishing_schedule.json, platforms in config/platform_rules.json, brand/watermark/series/voice in config/brand_rules.json, technical quality and QA in config/quality_standards.json, priorities in strategy/current_strategy.md, measuring in strategy/analytics_rules.md.
- Old slot plans (content plans v3, v4, v5, v6 and the Platinum-hold rules) were removed from the active files. The full old CLAUDE.md and playbook.md are in history/archive/*_2026-11-28.md.
- **Daily plan v7:** TikTok 11:30 FILES slideshow, 14:30 INTEL slideshow, 18:30 optional 3rd slideshow, 22:00 AFTER DARK edit (Wed/Fri/Sat). YouTube 07:00 guide + optional 20:00. Instagram 1 per day (Reel 20:00 or INTEL carousel 14:30). X news only. The 10:00 YouTube slot was dropped.
- **Three series:** LEONIDA FILES / INTEL / AFTER DARK with a running number (FILE #001 …). Value CTAs replace the "FOLLOW FOR PART n+1" teasers. No fake "Part 2".
- **Measuring windows** 3 h / 24 h / 72 h / 7 d. A post is never judged at 3 h. scoreboard.csv got new columns: views_3h, views_7d, profile_visits, follows, avg_watch_s, completion_pct, series, metrics_source.
- New files: analytics/experiments.csv (5 tests), analytics/growth_targets.json, owner_feedback.md, knowledge/leonida_db.csv.
- New tools: tools/qa_check.py (automatic video/slide QA), tools/validate_rules.py (rule-conflict check, runs before every commit), tools/build_video.py (format dispatcher + QA), tools/slides_to_mp4.py (MP4-slideshow test TT-MP4-004).
- New learning.md entry format: OBSERVATION / HYPOTHESIS / EVIDENCE / ACTION / APPROVAL. The agent's own lessons stay hypotheses until the owner approves them.
- Contradictions fixed: Instagram carousels allowed (30-day test); the slideshow cover is official artwork; the Neon cover counts as a branded cover; the guide config template uses src.mkv + footage_offset; the story clip has no arrow and its watermark is always on; the voice is Cosmin everywhere (Roman Voss and Nicholas are gone); X story tweets are no longer in the playbook.
Not adopted (owner excluded "Punkt 7 Risiken"): removing the made-up hype-stats permission, a fan-page/not-affiliated line, a sound licence register, a source-permission gate before publishing.

## 2026-11-30: Streamer-inbox test (3 days)
- Owner: take what the local clip chat delivers, QA (dark start, length) not blocking until 2026-12-02; owner is told about every clip. `streamer_inbox_test` in config/quality_standards.json.

## 2026-11-29: Streamer inbox (owner: local clip chat → TikTok plan)
- Two optional TikTok streamer-clip slots per day (times in config/publishing_schedule.json), TikTok max_per_day 4 → 6.
- Hand-off folder media/streamer_inbox/ (ready / used / rejected) + tools/streamer_inbox.py (sidecar check, takedowns, qa_check). Playbook section "Streamer inbox".

## Before 2026-11-29 (summary; details in history/archive/ and learning.md)
- 11-18: launch, full autonomy, TikTok automatic, same-time posting, stacked layout, one-word captions.
- 11-19/20: no AI voice on creator clips (slow-mo replay instead), Top-5 without music, TikTok safe zone, quote cuts, mentality edits, IG originality warning → no single re-cuts on IG.
- 11-21: day-by-day only, no rewinside, TikTok max 3 per day.
- 11-24: Platinum push (TikTok only strong videos).
- 11-25: rules loosened (AI content with label, clickbait/ragebait, leaks with source).
- 11-26: content plan v3 (6 TikTok slots a day, mainly guides), guide layout v2, hook title box + bright start, slideshows as reminders (an automatic photo post went out silent), no fan-page line.
- 11-27: v4 (TikTok max 4), YouTube = every own video, X story tweets off, quality rule (max resolution), story clip (rejected).
- 11-28: v5 (no guide videos on TikTok, guides → YT), 2-3 slideshow reminders a day, official artwork covers, watermark, own voice clone Cosmin, glitches allowed, v6 (series, one identity, easter eggs/locations, search, comment bait, 22:00 slot), made-up hype stats allowed in hooks.
- 11-30: owner: outfits must be fully visible -> card builder 'bleed' slide type + slideshow skill rule 6c (owner_feedback.md).
- 12-01: owner relayed free-cars comments: location slides need city names + readable, equal-effort maps -> slideshow skill rule 6d (owner_feedback.md).
- 12-05: owner screenshot: free cars slideshow = best post, 1.0M views / 78K likes / 79K saves / 7.3K shares, +672 followers, account ~1,100 followers (scoreboard.csv).
- 2026-12-06: slideshow skill 6b: GTA artwork cover no longer mandatory (owner).
- 2026-12-07: TT-COVER-003 closed as inconclusive (owner approved; artwork 2/6 vs gameplay 1/6, rule dropped Dec 6) (analytics/experiments.csv).

- 2026-12-09 OWNER: AFTER DARK edits paused. Content run builds/schedules none on its own (only on explicit owner request/hand-over). 22:00 slot disabled (days []), strategy + platform_rules + /edit skill updated. Deleted the 22:00 edit 6b1906e2 from Buffer.
- 2026-12-13 OWNER: content run = analysis + scheduling only; slideshows are built by the slideshow agent (orders via media/slideshow_queue.md). TikTok slideshows 3 per day: 18:30 slot now required. strategy, publishing_schedule, slideshow skill, queue updated.
- 2026-12-13 OWNER: slideshow agent = cloud chat 'slideshows'; YT guides built by new subagent guide-video (.claude/agents/guide-video.md, sonnet), content run only schedules; 3 slideshows/day confirmed.
- 2026-12-13 OWNER: variant A - slideshow agent = own routine 'ne0nleonida slideshow run' (routines/slideshow_run.md, 06:04 + 11:04 Vienna); slideshow_runs in publishing_schedule; strategy, slideshow skill, queue updated.
