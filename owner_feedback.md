# Owner feedback

The owner's feedback lands here first, one block per item, newest at the top. Once a block is `APPROVED: YES` (the owner said it, or confirmed it), the agent puts the change into the one file it belongs to (config/, strategy/, a skill), writes one line in history/changelog.md and sets `APPLIED:`. The agent never derives a permanent rule from its own data without an approved block here.

```
DATE: YYYY-MM-DD HH:MM
CONTENT: <post / format / file>
FEEDBACK: <owner's words, quoted>
ACTION: <what changes>
SCOPE: <which future posts>
APPROVED: YES / NO
APPLIED: <file(s) changed, date>
```

---

DATE: 2026-11-29
CONTENT: whole rule system
FEEDBACK: "Bitte alles umsetzen (außer Punkt 7 RISIKEN)" - ChatGPT review of the rule set (strategy v7)
ACTION: new config/strategy structure, v7 schedule, three series, measuring windows, QA + rule validator, MP4-slideshow test
SCOPE: everything from now on. The risk proposals (remove the hype-stats permission, add a fan-page line, licence register, source-permission gate) were NOT adopted.
APPROVED: YES
APPLIED: 2026-11-29 (see history/changelog.md)

DATE: 2026-11-29
CONTENT: streamer clips from the owner's local clip chat (PC, Documents folder)
FEEDBACK: "wenn da fertige streamer clips sind du die auch automatisch in den Upload Plan für Tiktok mitreinnimmst" + chose "several per day"
ACTION: TikTok streamer-clip slots (2 optional per day, max_per_day 4 -> 6), hand-off folder media/streamer_inbox/, tools/streamer_inbox.py, playbook section
SCOPE: TikTok only (YouTube/Instagram rules unchanged)
APPROVED: YES
APPLIED: 2026-11-29 (see history/changelog.md)

DATE: 2026-11-30
CONTENT: streamer inbox clips (local clip chat)
FEEDBACK: "Lass beide clips drinnen. Wir testen jetzt mal 3 Tage ohne die Regeln bzgl. zu dunkel etc. Nimm erstmal das meiste was der agent dir gibt, außer du denkst eins geht garnicht. Benachrichtige mich dann und ich prüfe es"
ACTION: streamer_inbox_test in config/quality_standards.json (2026-11-30..12-02): QA FAIL reported not blocking, 1-per-creator limit waived; CLAUDE.md §4 names the exception; tools/streamer_inbox.py honours it; every run tells the owner about each scheduled/rejected inbox clip
SCOPE: streamer inbox clips only, 3 days
APPROVED: YES
APPLIED: 2026-11-30 (see history/changelog.md)

DATE: 2026-11-30
FEEDBACK: "achte darauf dass die Outfits gut sichtbar sind, beim letzten Outfit video hat man die nicht gut gesehen" (Nov 29 Lucia outfits slideshow: outfits cropped into a short 940x410 NEON box, only heads/shoulders visible)
ACTION: slides_card_build.py new slide type "bleed" (image fills the whole 1080x1350 slide, text only in a bottom band); slideshow skill rule: outfits/hairstyles/characters (anything where the whole look matters) = full-bleed slides, never wide cropped boxes
SCOPE: slideshows showing outfits/looks
APPROVED: YES
APPLIED: 2026-11-30 (see history/changelog.md)

DATE: 2026-12-01
CONTENT: TikTok slideshow '9 FREE CARS' (569K views, 195 comments, 49K likes) - owner relayed viewer comments (screenshot)
FEEDBACK: viewers: "Wish there was better pics of locations smh" / "You don't describe what cities they're in. You just say location. I can't just tell from the highway." / "The one truck I'm interested in you put zero effort on the map lol" / "'Head here' and you zoomed in as much as humanly possible. Thanks!" (42 likes; owner replied)
ACTION: slideshow skill rule 6d: city/area named in text on every location slide, map crops zoomed out with readable context, same map effort for every item, no weak/missing map
SCOPE: all slideshows with locations (cars, collectibles, secrets)
APPROVED: YES (owner asked to pass it to the slideshow agent)
APPLIED: 2026-12-01 (see history/changelog.md)

2026-12-06 OWNER: official-artwork cover rule dropped (more flexible); use the tweet's own images incl. its first slide as cover. -> SKILL.md 6b updated.

DATE: 2026-12-07
CONTENT: test TT-COVER-003 (official artwork vs gameplay covers)
FEEDBACK: "Ja" to closing TT-COVER-003 as inconclusive (artwork-cover rule dropped Dec 6)
ACTION: analytics/experiments.csv TT-COVER-003 status -> done, result inconclusive
SCOPE: this test only; no rule change
APPROVED: YES
APPLIED: 2026-12-07 (see history/changelog.md)

## 2026-12-09
- AFTER DARK edits: owner does not want the content run to build them on its own ("sowas nicht mehr"). Applied to: config/publishing_schedule.json (22:00 slot disabled), strategy/current_strategy.md, config/platform_rules.json, .claude/skills/edit/SKILL.md.

## 2026-12-13
DATE: 2026-12-13
CONTENT: content run (05:34 run built FILES #005 itself)
FEEDBACK: "Du solltest am besten nur die analysen machen und bspw. die erstellung der slideshows an meinen slideshow agenten übergeben. Und 1 Slideshow pro Tag ist zu wenig"
ACTION: content run no longer builds slideshows: it analyses, writes topic orders for the slideshow agent into media/slideshow_queue.md (section "ORDERS FOR THE SLIDESHOW AGENT") and schedules the slideshows the agent hands over. TikTok slideshow target = 3 per day: 11:30, 14:30 and 18:30 all required (config/publishing_schedule.json). Applied to strategy/current_strategy.md, config/publishing_schedule.json, .claude/skills/slideshow/SKILL.md, media/slideshow_queue.md.
SCOPE: slideshows (FILES / INTEL). YouTube guide building unchanged until the owner says otherwise (asked Dec 13).
APPROVED: YES (owner, live)
APPLIED: 2026-12-13 (see history/changelog.md)

DATE: 2026-12-13 (2)
FEEDBACK: "Mein slideshow agent ist ein chat in dem cloud env, der 'slideshows' heißt. Für Video Guides sollst du bitte einen eigenen agenten mit passender Modellwahl erstellen. Und ja 3 slideshows pro tag reichen"
ACTION: slideshow agent named ("slideshows" cloud chat; orders via media/slideshow_queue.md + SendMessage when reachable); new subagent .claude/agents/guide-video.md (model sonnet) builds YT guides, content run schedules; 3 slideshows/day confirmed. Applied to strategy/current_strategy.md, guide-video skill.
APPROVED: YES (owner, live)
APPLIED: 2026-12-13 (see history/changelog.md)

DATE: 2026-12-13 (3)
CONTENT: TT slideshow slots 14:30 + 18:30 empty (the "slideshows" chat only works when someone opens it)
FEEDBACK: "bitte dauerhaft variante A" (= slideshow agent gets its own scheduled routine)
ACTION: routine prompt routines/slideshow_run.md (06:04 builds 11:30 + 14:30, 11:04 builds 18:30; hand-over via READY line); slideshow_runs in config/publishing_schedule.json; strategy autonomy model, slideshow skill, slideshow_queue updated; 18:34 run / evening review writes next-day orders. Owner creates the routine in claude.ai/code (the agent cannot create durable schedules).
APPROVED: YES (owner, live)
APPLIED: 2026-12-13 (see history/changelog.md)
