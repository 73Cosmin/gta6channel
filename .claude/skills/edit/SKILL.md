---
name: edit
description: >-
  Build a cinematic GTA 6 beat EDIT in the exact style of @hoboedits1 'best mission..?' (TikTok, 3.3M views / 679K likes):
  4:3 landscape, hard beat cuts with white-flash / whip-blur / zoom transitions, every shot zooming + tilting, GTA
  wanted-star HUD that climbs to 6 stars, red/blue police glow on the top edge, Pricedown lyric words ('wanted', 'down'),
  a match cut to official artwork, black 'MADE BY' end card. Use for "/edit", "edit", "mach einen Edit", "im hobo Stil",
  "beat edit", "cinematic edit", or when the owner sends clips/a scene for an edit.
---

# edit

Reference (owner 2026-11-28: "ich will Edits genau in diesem Stil"): https://vm.tiktok.com/ZN8HXX3h8/ = @hoboedits1
"best mission..? #gta6 #grandtheftauto #gtaedit", 21 s, **3.3M views / 679K likes**, original sound (rap).
Copy of the analysis frames: media/raw/yt/editref/ (gitignored).

## What makes the style (analysis 2026-11-28)
| Element | Reference | Builder field |
|---|---|---|
| Format | 1440x1080 (4:3) landscape, 60 fps, dark cinematic teal/orange grade | `size`, `fps`, `grade` |
| Pace | 21 s total: 4 cuts exactly on the bar (~1.05 s each) for the intro, then longer 2-5 s holds for the story beats, 2 s end card | `segments[].dur` |
| Movement | NO static shot: every shot slowly punches in AND tilts a few degrees (black corners show), some shake on impacts | `zoom`, `tilt`, `shake` |
| Transitions | white/orange FLASH on explosions, horizontal WHIP blur, zoom-through | `trans`: flash / whip / zoom / fade / cut |
| HUD | GTA wanted stars top-right climbing 1 -> 6 over the edit (escalation = story), small red icons appear under them | `stars` per segment |
| Glow | red + blue police light bleeding in from the top edge, pulsing on the beat | `lights` |
| Text | only 1-3 WORDS, synced to the song (lyric or impact): 'down', 'wanted' + stars - GTA Pricedown font, white with dark outline | `word` |
| Match cut | gameplay pose -> official ARTWORK of the same character/pose ('wanted ★★★★') -> back to gameplay | image `src` from brand/artwork + `crop` |
| Story | one mission/scene start -> chaos -> escalation -> calm/dramatic ending (hospital), the HUD tells the escalation | segment order |
| End | black card 'MADE BY / HOBO' 2 s (ours: 'MADE BY / NE0N') | `end_card` |
| Sound | music only (rap, hard drops); cuts on the beat | `music` (owner swaps to the trending sound in-app) |

## Workflow
1. **Material**: owner clips (`/root/.claude/uploads/...` -> media/raw/clips/<dir>/, add the dir to .gitignore) or our 4K
   sources (media/raw/yt/**, media/official/trailer2_landscape_clean.mp4). Text/overlays in a source: crop to the clean
   gameplay area first; low-res source (<1080p) -> AI upscale (see 'Quality').
2. **Pick 8-12 shots** (contact sheet `ffmpeg -i in -vf fps=2,scale=240:-1,tile=8x8 sheet.jpg`): one story/mission, bright
   action peaks (explosions, jumps, chases, kills), 1-2 close-ups of the character, a calm ending. Find an artwork in
   brand/artwork/ with the same character for the match cut.
3. **Beat map**: tempo of the music (`ffmpeg ... ebur128` or count bars by ear), intro cuts on every bar (~1 s at ~115 BPM),
   then holds of 2-4 s. Total 15-25 s + 1.5-2 s end card.
4. **Config** `media/configs/<date>_edit_<slug>.json` (format: docstring of tools/edit_build.py), stars ramp 1 -> 6,
   flash on explosions, whip between locations, words max 2-3, artwork match cut in the middle.
5. **Build**: `python3 tools/edit_build.py media/configs/<date>_edit_<slug>.json` (~1 min for 20 s).
6. **Check**: `python3 tools/qa_check.py <out.mp4>`, then read 4+ frames (first frame bright, a transition, the artwork cut, the end) and play the audio sync.
7. **Publish** (owner-requested edits only; the content run never starts an AFTER DARK edit by itself, owner rule 2026-12-09) (series **LEONIDA AFTER DARK**, end card 'MADE BY / NE0N' + 'LEONIDA AFTER DARK'): TikTok VIDEO at the AFTER DARK
   slot from config/publishing_schedule.json (automatic; the owner can swap the sound in-app - suggest the trending sound in the final
   message), YouTube Shorts only if it is OWN footage (no creator footage on YT). Caption = short tease/question like
   the reference ("best mission..?" style) + max 4 hashtags (#gta6 #gtaedit #grandtheftauto6 #fyp). Credit footage
   owners (`🎥 @creator`) when it is not ours. AI-upscaled footage is still real footage (isAiGenerated false).

## Quality
- Build from the best source (rule 9). Low-res uploads: crop the clean area, then AI upscale every frame with the
  compact Real-ESRGAN model (`/tmp/realesr-general-x4v3.pth`, ~1.6 s/frame at 576x284 on 4 CPUs; `tools/vup/upscale_frames.py <frames> <out>`;
  extract frames with ffmpeg first), re-encode CRF 16.
- Watermark: the builder adds @ne0nleonida bottom-left (stars own the top-right).

## Rules
- Pricedown font (Typodermic) is downloaded to /tmp by the builder; NEVER commit the font file (EULA: no redistribution).
- No 'fan page / not affiliated' line. Spoiler scenes -> caption starts with "SPOILER".
- No AI voice in edits.
