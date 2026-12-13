# Playbook: NE0N LEONIDA (@ne0nleonida)

This file covers production processes for formats without their own skill, plus account and tools setup. It holds no slots, limits or strategy: those are in config/ and strategy/ (see CLAUDE.md §2). The old full playbook is in history/archive/playbook_2026-11-28.md.

## Account
- **Display name:** NE0N LEONIDA · GTA 6 · **Handle:** @ne0nleonida (all platforms). Owner time zone Europe/Vienna; audience mostly US + EU (US Eastern = Vienna − 6 h).
- **Voice of the writing:** hype but clean, short punchy headlines, sentence case, write "GTA 6". Brand, series and voiceover: `config/brand_rules.json`.
- **Approvals:** none (full autonomy); hard rules in CLAUDE.md.

## Buffer channels (organization "My organization" `6afcf0868c801967b08f19e7`)
| Platform | Channel ID |
|---|---|
| X | `6afcf657ece6dfde5f025182` |
| YouTube | `6afcf55bece6dfde5f024aa4` |
| TikTok | `6afcf409ece6dfde5f0240d5` |
| Instagram (Business) | `6afcf28bece6dfde5f0234a2` |

## Format index
| Format | Where it's defined | Builder |
|---|---|---|
| Slideshow (FILES / INTEL) | skill `/slideshow` | slides_card_build / slides_v2_build / slides_neon_build |
| Guide video (YouTube) | subagent `guide-video` (.claude/agents/guide-video.md, sonnet) runs skill `/guide-video` | guide_build_v2.py |
| AFTER DARK beat edit | skill `/edit` | edit_build.py (race_edit.py for montages) |
| Story clip | skill `/story-clip` (on hold: the owner rejected the first build) | story_build.py |
| Sound effects | skill `/sfx` | sfx.py |
| Streamer / creator clip | below | info_build.py + replay_extend.py |
| Streamer clip from the local clip chat | below (streamer inbox) | built locally; tools/streamer_inbox.py |
| Quote cut | below | quote_cut.py |
| Top-5 / supercut / versus | below | top5_build.py |
| Mentality edit | below | mentality_build.py |
| Info / news video | below | info_build.py / news_build.py |
| MP4 slideshow (test TT-MP4-004) | below | slides_to_mp4.py |
`python3 tools/build_video.py <config>` reads `"format"` from the config, runs the right builder and then `tools/qa_check.py`.

## Streamer / creator clips (only clear bangers; never on YouTube or Instagram)
- **Layout stacked** (ref media/references/ref_stacked_monte.png): facecam full-width on top (y 0-700), gameplay full-width below (y 700-1920). Set `"facecam": [x,y,w,h]` (source px, aspect ~1.54) in the config and info_build.py builds it. Without a facecam: blurred fill + sharp 16:9 band. Never black bars.
- **Hook title box** on the seam (y ≈ 700): black bold TikTok Sans on white rounded boxes, one box per line, 2 short lines, often a question ("GTA 6 MONTE RÄCHT SICH AN SCHRADIN?"). It runs the whole video, or at least the first 5-10 s.
- **Bright first frame**, never a dark opening.
- **One-word captions** whenever someone talks: bold yellow, key words red, below the band, never over a face. Word timings come from ElevenLabs Scribe.
- **No AI voice** on creator clips (owner: "nicht gut"). Instead: `python3 tools/replay_extend.py <cfg> <cfg_rp> <payoff_start> <payoff_end>` gives a slow-mo replay of the payoff, total 20-30 s, never under 15 s (TikTok flagged a 12 s re-cut as "unoriginal, low-quality").
- Quiet music bed (`media/music/`, ducked); TikTok may add a trending sound in-app. Credit `🎥 @creator` on its own line.
- German re-cut captions get a keyword line in natural German ("GTA 6 MontanaBlack Krokodil | GTA 6 deutsch lustige Momente") + #gta6 #gta6deutsch #<creator> #fyp. TikTok's in-app "Manage keywords" can't be set through Buffer.
- Look for: funny fails, rage, wholesome reactions, jaw-drop moments, the game reacting to the player. No rewinside clips.

## Streamer inbox (clips from the owner's local clip chat)
The owner runs a second Claude chat on their PC that builds streamer clips automatically and pushes finished ones to `media/streamer_inbox/ready/` (MP4 + JSON; format in media/streamer_inbox/README.md). Every content run: `python3 tools/streamer_inbox.py`, look at the preview frames, then fill the TikTok streamer-clip slots from config/publishing_schedule.json with READY clips (priority order, max 1 per creator per day, only clear bangers; while `streamer_inbox_test` in config/quality_standards.json runs, its waivers apply instead). Move the clip to `used/` and push before the Buffer post (raw URL), or to `rejected/` with a reason. The rules above (credit, 15-30 s, no AI voice, transformed, TikTok only) apply to these clips too.

## Quote cut (low effort, TikTok only, rare)
Facecam on top, gameplay below, ONE caption = the streamer's own ironic line in „quotes“ + emoji. The video ends HARD on the dumb moment (5-12 s). `python3 tools/quote_cut.py <cfg>` (ref media/references/quote_cut_eli.mp4). Only for scenes where a confident line comes right BEFORE something stupid happens. Exempt from word captions, replay, music and the hook box; the tiny bottom-left credit stays. Max one SFX (`/sfx`).

## Top-5 / supercut / versus (creative compilations)
"Top 5 <theme> in GTA 6" from several credited creator clips around ONE idea: our ranking + countdown graphics are the original angle. `tools/top5_build.py` (example: media/configs/2026-11-20_top5_streamer_fails.json). The title boxes sit on the seam. **No music bed:** original audio + `media/music/sting_whoosh_boom.wav` on every rank change (`"music": null, "sting": ...`). 40-70 s, the first frame = title + teaser ("WAIT FOR #1"). Variants: "Every streamer when…" supercut, Streamer A vs B, DE vs US, day recap. Ragebait rankings (fan favourite last) are allowed. Keep the file < 50 MB.

## Mentality edit
'<Name> GTA 6 Mentality': `tools/mentality_build.py`. Always open with the black '<Name> GTA 6 Mentality' card + card hit at 0.0 s. No music bed: `media/music/mentality_card_hit.wav` on every black card, `mentality_end_hit.wav` on the last one, original audio in between. Facecam on top, gameplay below, ~35 s. It only works with a strong creator moment (Monte 15K vs Eli 328).

## Info / news video
AI voice (brand_rules voice, [excited]), stacked or band layout, one-word captions, music bed under the voice (-14 LUFS). Facts only from facts.md or visible, credited footage. Official breaking news on X: shareNow.

## MP4 slideshow (test TT-MP4-004)
`python3 tools/slides_to_mp4.py <slides_dir> <out.mp4> [--music media/music/<bed>.mp3] [--secs 2.6]` renders the 4:5 slides into a 9:16 video: blurred background, slow push-in, crossfades, baked-in music, so it can post **automatically**. It runs against the native photo post (owner + sound) per analytics/experiments.csv: same topic class, 6+ posts per group, 72 h read. Never upload the same slideshow twice in a row.

## Tools setup
- **YouTube downloads:** `tools/yt.sh <url> -o media/raw/...` (owner cookies from env `YT_COOKIES`, base64). If they're missing or blocked: "⚠️ ACTION NEEDED: YouTube cookies expired - export new cookies and update YT_COOKIES in the gta6 environment".
- **Guide sources:** `python3 tools/guide_scout.py --hours 72 --top 12`; rank a video's chapters with `--chapters <id>` (one chapter = one guide, `(USED)` = done).
- **Twitch:** tools/twitch_top.py, tools/twitch_clips.sh (env `TWITCH_TOKEN`).
- **/watch** (`.claude/skills/watch`): frames + transcript of a URL/file. Per session: `python3 -m venv /tmp/venv && /tmp/venv/bin/pip -q install "yt-dlp[default]"`, `export PATH=/tmp/venv/bin:$PATH`, `python3 .claude/skills/watch/scripts/setup.py --engine gemini` (if `GEMINI_API_KEY` is set, else `--engine local`). Uses: find the exact second of an easter egg, verify a rumor is visible, screen clips before Scribe, study competitor hooks.
- **YouTube long-form toolkit** (`.claude/skills/yt-*`, MIT, channel voice in `.claude/youtube/voice.md`): /yt-viral → /yt-script (hookscore.py) → VO + build → /yt-chapters + /yt-seo → /yt-package → /yt-shorts. Nothing publishes by itself.
- **Upscaling:** Real-ESRGAN (`tools/upscale.py`, `tools/vup/`); the model stays outside the repo in /tmp.
- **Reference studies** (what top accounts do) are in history/archive/playbook_2026-11-28.md (@gta6clips114 slideshow recipe, @1deflay guides) and learning.md.
