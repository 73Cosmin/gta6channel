# Streamer inbox: hand-off from the local clip chat to the cloud agent

The owner's local Claude chat (on the PC, Documents folder) builds streamer clips.
Finished clips go here so the scheduled cloud runs put them into the TikTok plan
(streamer-clip slots in `config/publishing_schedule.json`). Streamer clips go to TikTok
ONLY, never to YouTube or Instagram (`config/platform_rules.json`).

## For the local chat: how to hand off a clip
1. Put the finished, final 9:16 MP4 in `media/streamer_inbox/ready/`.
   File name: `YYYY-MM-DD_<creator>_<short-topic>.mp4` (lowercase, no spaces), under 50 MB.
2. Next to it, a JSON with the same name (`.json` instead of `.mp4`):
```json
{
  "creator": "montanablack",
  "creator_handle": "@montanablack",
  "source_url": "https://www.twitch.tv/... or https://www.tiktok.com/...",
  "language": "de",
  "hook": "GTA 6 MONTE RÄCHT SICH AN SCHRADIN?",
  "caption": "GTA 6 MontanaBlack Krokodil | GTA 6 deutsch lustige Momente\n...\n🎥 @montanablack\n#gta6 #gta6deutsch #montanablack #fyp",
  "spoiler": false,
  "ai_generated": false,
  "priority": 1,
  "built_at": "2026-11-29T15:10:00+01:00"
}
```
   `caption` is optional (the cloud agent writes one per `config/platform_rules.json` if it's missing).
   `priority` 1 = best; the cloud run posts lower numbers first.
3. `git add media/streamer_inbox/ready/ && git commit -m "inbox: <clip>" && git pull --rebase && git push` (branch `main`).

What a clip must already have (the cloud agent rejects it otherwise): hook title box, bright first frame,
one-word captions when someone talks, tiny `🎥 @creator` credit bottom-left, 15-30 s (never under 15 s),
transformed (replay / captions / hook), no plain re-upload, a public source, no rewinside, no creator from `takedowns.md`.

## For the cloud run
- `python3 tools/streamer_inbox.py` lists `ready/` clips, checks the JSON and runs `tools/qa_check.py` on each.
  Look at the preview frames yourself as well (CLAUDE.md §6).
- Pick only clear bangers; an empty slot beats a weak post. Max 1 clip per creator per day.
- Schedule via Buffer on TikTok (automatic), credit line in the caption, "SPOILER" first if `spoiler`, `isAiGenerated` if `ai_generated`.
  The MP4 URL is `https://raw.githubusercontent.com/73Cosmin/gta6channel/main/media/streamer_inbox/used/<file>.mp4`:
  move the clip to `used/` and push BEFORE creating the Buffer post.
- `python3 tools/streamer_inbox.py --move <file.mp4> used` or `... rejected "<reason>"` (the reason lands in the JSON).
- Log in `log.md` + `scoreboard.csv` like every post.
