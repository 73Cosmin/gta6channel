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
