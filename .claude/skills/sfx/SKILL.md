---
name: sfx
description: >-
  Sound-effect library for edits (meme sounds, gun shots, fails, reactions, transitions). Shows the owner the list /
  soundboard to pick from, places chosen sounds at exact seconds on a video, or adds new sounds from a YouTube link or
  upload. Use for "/sfx", "soundeffekt", "sound effect", "SFX", "pack einen Sound drauf", "metal pipe bei 3 s",
  "welche Sounds haben wir", "speicher den Sound", or whenever an edit/meme/quote-cut needs a sound at a moment.
---

# SFX library (owner 2026-11-28)

Everything lives in the repo, so it is there in every session:
- `media/sfx/<name>.wav` - 48 kHz stereo, silence trimmed, peak -1 dBFS
- `media/sfx/catalog.json` - name, description, tags, when to use it, source, duration
- `media/sfx/_sampler_all.mp3` + `_sampler_all.txt` - all sounds back to back (timestamps in the txt) to listen through
- Soundboard page (click to play): see `media/sfx/README.md` for the link
- Older stings stay in `media/music/` (swoosh, sting_whoosh_boom, mentality_*) and are listed in the catalog too.

## 1. Owner wants to pick ("/sfx", "welche Sounds gibt's")
Run `python3 tools/sfx.py list [tag]` and answer with a SHORT list grouped by tag (fail / reaction / meme / gun /
impact / transition / money / love / outro). Give the soundboard link. Tags: `python3 tools/sfx.py list fail` etc.
If the owner sends a video/scene, SUGGEST 2-4 concrete placements ("3.2 s metal_pipe when he falls, 7.5 s sad_trumpet
on 'wasted'") and let them say yes / swap.

## 2. Put sounds on a video
Finished video: `python3 tools/sfx.py place in.mp4 out.mp4 metal_pipe@3.2 sad_trumpet@7.5:-8`
(`@seconds`, optional `:dB`, default -4 dB; video is copied 1:1 = no quality loss; original audio stays).
Rules of thumb:
- Hit the sound on the exact frame of the action (impact frame, cut, ragdoll start) - check with a frame grab.
- Max ~1 meme sound every 3-4 s; too many = cringe. Short ones (pew, oof, punch, ok, wow, anime_ah) for fast beats,
  long ones (oh_no_no_laugh, ocean_meme, meme_final, wee_wee_wee) under a whole scene at -8 to -12 dB.
- Gun SFX (fortnite_sniper_shot / fortnite_pump_shotgun) on beat drops / hard cuts in /edit beat edits.
- Under an AI voiceover keep SFX at -8 dB or lower so the voice stays clear.
- Quote cuts: one sound max, on the dumb moment (ive_got_this_fah, metal_pipe, roblox_oof, wrong_buzzer).
Inside a builder (ffmpeg filter graph) mix the wav directly:
`[k:a]volume=-4dB,adelay=3200|3200[s];[base][s]amix=inputs=2:duration=first:normalize=0`.

## 3. Owner sends a new sound (upload or YouTube link) -> "speicher ab"
- Single sound: `python3 tools/sfx.py add <url|file> <name> --tags gun,impact --use "when to use it" [--start s --end s]`
- Compilation video ("30 best sound effects"): download audio + a 480p video, read the on-screen names from frames,
  find the label changes, cut each sound at the audio dip next to the label change (see git history of this skill:
  2026-11-28 NCSE compilation), then `add` each part from the downloaded file with --start/--end.
- Then rebuild the sampler (`python3 tools/sfx.py sampler media/sfx/_sampler_all.mp3 > media/sfx/_sampler_all.txt`),
  update the soundboard page, commit + push to main.
- Names: lowercase_snake, say what you hear (metal_pipe, sad_trumpet), not where it is from.

## Copyright note
Meme sounds from "no copyright" compilations and game SFX (Fortnite) are fine for short edits on TikTok/Shorts, but
YouTube Content ID can claim the Fortnite sounds - on YT Shorts prefer the meme/NCSE sounds.
