# Learning

## Current Rules
Operating rules are NOT kept here any more (v7, 2026-11-29): they live in CLAUDE.md, config/, strategy/ and the skills.
This file is the chronological log of observations and tests. New entries use the format in strategy/analytics_rules.md
(OBSERVATION / HYPOTHESIS / EVIDENCE / ACTION / APPROVAL), newest first, directly under "## Log".
An entry that changes how we work needs owner approval (owner_feedback.md) and then goes into the file it belongs to.
Older entries may name slots, voices or formats that are no longer current - they are history, never instructions.

## Log
> Archived (read only on purpose): Log entries before 2026-11-27 and the Wins / Losses / Weekly reviews sections -> history/archive/learning_2026-11-18_to_2026-11-26.md. Do NOT read this file in full: read "Current Rules" + the first ~40 lines of "## Log", or grep.
- (2026-11-28 21:45 EVENING REVIEW; no Buffer refresh since the 18:35 run: TT 13:59 / IG 13:40 / YT 05:09 UTC; 0 error posts) BEST today with numbers: TikTok health guide (07:00) = **547 views / 20 likes / 4 shares @8 h, 12.1 s avg**; best quality signal = money glitch TT 217 @1.5 h with 15.1 s avg + 10.6% like rate. WORST: IG crab lab Reel = 143 / 0 likes / 3 saves @4.7 h. All 4 YT guides of today (health, crab, money glitch, 3 mechanics) still show 0 = Buffer YT not refreshed since 05:09 UTC, not real zeros. The owner-posted slideshows (Bonnie & Clyde 14:30 reminder, Cheetah manual 19:20) are NOT in Buffer yet -> today's real TT winner is unknown. Test `guide_topic_slideshow_vs_video` NOT run (the slot went to the fresher Bonnie & Clyde slideshow) -> dropped; v5 already settles the format question.
  LESSON/RULE: **Buffer is blind for 0-24 h on exactly the posts that matter (owner-posted slideshows, YT).** Judge slideshows from the owner's TikTok numbers: the final message asks for a 1-line TikTok read (views/saves) of the day's slideshows when Buffer has none; never call a day's winner from guide-only data.
  TOMORROW'S TEST `slideshow_slot_time` (one variable = POST TIME, same neon slideshow style, same owner-with-sound posting): BuckMe 11:30 vs Dark Mysteries 14:30 vs Lucia outfits 18:30 (Nov 29) - compare views + saves at ~3 h and ~24 h; winner slot becomes the slot for the strongest slideshow of the day.
- (2026-11-28 18:35, Buffer TT 13:59 + IG 13:40 UTC) **v5 CONFIRMED + AVG-WATCH SIGNAL FROM THE LONG STEP-BY-STEP GUIDE.** TT guides final-ish: health 547 @8 h, Porsche 445 @29 h, RR 351 @19 h, serial killer 1,284 @32 h vs supercars slideshow **10,078 / 477 likes / 54 shares @24.5 h**. The 83 s money glitch guide (owner one-time TT exception) has the best TT guide avg watch ever: **15.1 s @1.5 h, 10.6% like rate** (others 7.8-12.1 s) -> button-by-button steps hold people longer than 35-44 s 'route' guides. IG: crab lab Reel 143 / 3 saves @4.7 h vs serial killer 504 / 36 saves -> IG saves come from a clear numbered procedure (posters -> map -> clues), not a monster ambush. RULES: (1) keep TikTok guide-free (v5) - one-time exceptions excepted; (2) next YT guide picks favour exact step-by-step procedures (buttons/codes/order) over 'go there, fight, loot'; (3) IG Reel of the day = the guide with the most numbered steps.
- (2026-11-28 08:35, Buffer TT 06:03 + YT 05:09 UTC) Same guide, two platforms: serial killer QUEST 17,803 YT vs 1,158 TT; pink Porsche 5,821 YT vs 425 TT; RR car 1,412 YT vs 325 TT. TikTok reach comes from SLIDESHOWS (hurricane 38.8K/528 shares @48 h, supercars 9.4K/54 shares @16.5 h). RULES: (1) secret-QUEST guides (puzzle/monster/ritual + reward) beat plain car guides ~3-12x on YT -> pick quest-style points first (applied: crab lab -> VF5 + $10K, 10:00); (2) TT guides stall at 8-12 s avg watch on 32-44 s -> keep route explanation but make the hook moment (monster/reward) the card + first frame.
- (2026-11-27 21:45 EVENING REVIEW; latest Buffer refresh TT 14:57-15:43 UTC / IG 14:39 / X 14:52 / YT 06:44; 0 error posts) BEST today: TikTok supercars slideshow v3 (owner-posted with sound) = **1,321 views / 102 likes (7.7%) / 5 shares @2.2 h**; on YouTube the serial killer guide = 2.5K @~4 h (owner Studio). WORST: TikTok Rolls Royce guide v8_hq 20:00 = 170 @1.5 h, 5.9 s avg (owner read; Buffer no numbers yet). Test `guide_secret_quest_vs_car` RESULT: secret quest did NOT beat the car - pink Porsche quest TT 322 @6 h vs Emerus car 441 @2.4 h -> 1,193 @21 h; serial killer quest 686 @9 h. Topic is not the lever on TikTok - the FORMAT is (all TT guides 170-1.2K, 29-31% avg watch; slideshows 1.3K-37K). Long tail: hurricane slideshow 37,412 / 512 shares @32.8 h.
  LESSON/RULE: **ON TIKTOK, UTILITY = SLIDESHOW; THE SAME GUIDE AS A VIDEO GOES TO YOUTUBE SHORTS (+ IG for saves).** A guide video is built for YT (where it does 3-7x TikTok); TikTok gets that topic as a card slideshow (owner posts with sound) unless a video has a story/payoff.
  TOMORROW'S TEST `guide_topic_slideshow_vs_video` (one variable = FORMAT on TikTok, same topic): turn one already-built guide topic (Emerus hypercar or serial killer side quest - both have TT video baselines 1,193 @21 h / 686 @9 h) into a card slideshow (/slideshow, steps + map, reminder) in a free Nov 28 TT slot; compare views + shares + saves at ~3 h and ~24 h vs the video baseline.
- (2026-11-27 21:40, OWNER Studio + Buffer TT refresh 14:57 UTC) **GUIDE VIDEOS DON'T WORK ON TIKTOK, SLIDESHOWS DO.** TikTok guides: Rolls Royce v7 (42 s, exact route) 170 views @1.5 h, avg 5.9 s, 3.8% full; Porsche 322 @6 h (11.2 s); serial killer 686 @9 h (12.1 s); Emerus 1,193 @20 h (9.3 s). Same 2 days, same topics as SLIDESHOWS: supercars slideshow 1,321 @2 h / 102 likes / 8.2% eng; Hurricane how-to slideshow 37,412 / 2,121 likes / 512 shares. People leave guide videos after the hook (6-12 s of 30-42 s); the longer route explanation made it worse (5.9 s). YouTube is the opposite: guides 0.5-1.5K there. RULE (proposed to owner): on TikTok the utility content goes out as SLIDESHOWS (list or step-by-step, like Hurricane), guide VIDEOS go mainly to YouTube Shorts.
- (2026-11-27 21:00, OWNER ref) @toastergta posted almost the SAME SWAT-stash scene as our own clip: **2.02M views / 25.3K likes / 7.8K bookmarks** vs ours 1.1K. Differences: full-screen 9:16 crop (ours = small 16:9 band + blur bars), daylight (ours night), the whole raid kept as tension with every police radio line subtitled (ours cut to 29 s without setup), non-spoiler hook 'It's free money at this point 😭' (ours spoiled 'BRO YOINKED FROM SWAT'), game audio only, red arrow + punch-in zooms. RULE: own-gameplay story scenes = /story-clip format; never the band layout for own captures.
- (2026-11-27 18:35, Buffer refresh TT 14:57-15:43 UTC / IG 14:39 / X 14:52) **SLIDESHOW > GUIDE ON TIKTOK AGAIN, GUIDES WIN SAVES ON IG + VIEWS ON YT.** Supercars slideshow v3 (17 slides, card cover, owner-posted with sound) = **1,321 views / 102 likes (7.7%) / 5 shares @2.2 h** - already 2x the best guide TT of the day (serial killer 686 / 32 likes / 6 shares / 3 comments @9 h; pink Porsche 322 / 28 likes @6 h; Emerus 1,193 @21 h). All three TT guides sit at **29-31% avg watch** (9-12 s of 32-40 s) -> TikTok still drops them early; the same guides do 0.5-2.5K on YT and the serial killer IG Reel got **36 saves on 490 views (7.3%)** = best IG save rate ever. RULES: (1) keep the daily slideshow (14:30) - it is the TT reach driver; (2) next TT guides target <=30 s and say the payoff + first step inside 3 s (cut the intro sentence) to lift the 30% watch; (3) IG Reel of the day = the guide with the most steps/codes (save-worthy secret quest > plain car).
- (2026-11-27 11:03, OWNER YT screenshot) **YOUTUBE SHORTS WORKS NOW - with OUR OWN videos.** Serial killer guide 2.5K @~4 h, pink Porsche guide 582 @~1 h, Emerus guide 1.5K @16 h, own-capture Lucia roast **9.1K**, cashier 1.1K, SWAT 1.1K - vs 0-5 views for every stream re-cut / creator clip / Top-5 compilation on YT (Nov 21-25). Owner: "Es lag wirklich daran, dass es nur Stream-Ausschnitte und keine eigenen wirklich gemachten Videos waren." RULE: YouTube distributes original, made-by-us videos (own captures, guides with our VO/edit/brand look) and buries stream clips. -> Never post stream re-cuts on YT; every guide and own capture is a YT candidate. The old 'YT is a channel-level problem, max 1/day' rule (Nov 22-25) is WRONG - it was the content type.
- (2026-11-27 10:15, Buffer YT refresh 06:44 UTC; TT not refreshed since 15:55 UTC Nov 26) **GUIDES BREAK THE YOUTUBE ZERO:** Emerus hypercar guide YT mirror = **1,534 views / 29 likes @12.7 h** vs the same file on TikTok 441 @2.4 h (owner Studio); serial killer secret-quest guide YT = **507 views / 13 likes @0.7 h** (fastest YT start we ever had); SWAT own clip YT 931 @14.7 h. YouTube Shorts now rewards our search-style guides (TT Emerus already had 47.5% SEARCH traffic) - YT is no longer 'channel-level zero'. RULE: every day's 2 strongest guides keep going to YT at the TikTok time (07:00 + 10:00 today); YT titles = exact search phrase ('How to get X in GTA 6'). Next test `yt_guide_third_mirror`: if serial killer YT >2K @12 h, add a 3rd daily YT guide mirror (16:00 car guide) from Nov 28.
- (starting hypotheses — test, don't treat as law) Official trailer clips beat text-only number posts;
  countdowns are the cheapest reliable format; credited creator clips and HOW TO posts pull saves/shares;
  emotional era-ending one-liners pull high like ratios.

- OWNER STYLE BRIEF (2026-11-18, from 6 reference TikToks; these override the hypotheses above):
  1. Never a static/plain background. Always moving GTA 6 footage behind the text (official trailer
     footage credited "Footage: Rockstar Games", or credited creator gameplay after launch).
  2. Info videos = catchy topic hook + moving background + editing graphics: arrows, circles,
     highlight boxes, pop-in/slide animations on text and images, fast cuts. Owner's favourite format.
  3. Slideshows work: image + bold text per slide with useful info (e.g. "5 things to do first").
  4. Vibe edits: little or no speech, footage + music + mood. Voiceover optional for these.
  5. MEMES are top priority: relatable, shareable GTA 6 memes (format jokes, reactions, "me when...").
     Aim for many. Rules still apply: no fake news/quotes, no leaks, no AI art passed off as gameplay,
     no story spoilers, nothing that implies we are Rockstar.
  - Reference files are in media/references/ (studied 2026-11-18). Concrete recipe:
    * INFO (info_word_captions_arrows.mp4, owner's favourite): 9:16 frame = blurred zoomed copy of the
      footage as full background + sharp 16:9 footage band in the middle; GTA VI logo at top; ONE word
      at a time captions, bold yellow, centre of band, a key word in red; red arrow pointing at the
      subject; a new shot every 2-3s; ~25s. Hook topic is a relatable "did you know" angle.
    * MEME (meme_lucia_apologize.mp4, meme_wake_up_bro.png): one relatable line in white TikTok-style
      text with emoji over a short scene, 10-35s, no voiceover, trending sound. "Wake up bro..." style
      text-over-clip memes.
    * VIBE (vibe_trailer_montage.mp4): 25s fast montage of the best trailer shots (aerial city, airboat,
      boat, parachute, chase), music only, no text.
    * SLIDES (img_*): bold infographic carousels: big headline, GTA VI logo, labels/icons, comparisons
      (GTA V vs GTA VI). Post as image carousel / photo-mode TikTok.
  - CAUTION about the references: copy the STYLE, not the content. Several are AI-made images/clips
    with unverified claims ("170+ animals", "50+ brands confirmed", travel times, scenes not in any
    trailer) and one implies relationship mechanics. Our versions use only official footage and only
    facts in facts.md; anything AI-made is branding/meme art, never shown as real gameplay.
- OpusClip trial exports carry an "OpusClip" watermark top-left (~x120-480, y250-335 on 1080x1920):
  always cover it (solid header band) or crop it out. Download host signed-ext.cdn.opus.pro is allowed.

- ⛔ MEMES DROPPED (owner, 2026-11-18, after seeing 3 AI-skit memes): never make memes again. Only
  streamer/creator clips, news, HOW TO/info videos. The brief below is kept for reference only.
- (archived) OWNER HUMOR BRIEF (2026-11-18, 6 more refs in media/references/: export_*.mov, v1*/v2*.mp4; 2 German).
  Owner verdict on our first memes (meme_nz_wait): "very bad". Why: it was an INFOGRAPHIC with a joke title
  (timetable, yellow word captions, trailer footage, no person, nothing funny happening). Real memes are:
  * ONE short relatable line in a WHITE TikTok pill (black bold text, rounded white box per line), top third,
    1 emoji max. Formats that work: "Me trying to sleep on November 18th 😭", "POV: the first day of GTA 6
    release", "POV: you're booting up GTA 6 on Nov 19", "Everyone on Nov 19 at 00:01 🤣", "Me and the boys".
    NO yellow one-word captions, NO voiceover, NO lists, NO numbers, NO explaining the joke.
  * A HUMAN REACTING is the joke (the face sells it): guy giggling/kicking in bed, screaming streamer with a
    crown over GTA key art, soldiers cheering "me and the boys", guy boots GTA 6 and instantly gets "WASTED"
    and faceplants, a whole apartment building where every window is a guy on a couch with a controller.
  * Exaggeration + shared moment (sleepless night, release midnight, calling in sick, girlfriend/mom/boss,
    GTA 5 Online grinders, the wait). Self-own > dunking on people.
  * Short: 7-23 s, one beat (or setup -> punchline at ~60%). Music/trending sound only.
  * Visual: full-screen 9:16 scene. Allowed: AI-generated PEOPLE and ROOMS (clearly a skit, labelled
    "AI-generated scene"), official Rockstar key art/trailer as backdrop (credited). NEVER AI fake gameplay,
    never AI images of GTA 6 screens shown as real, never AI versions of Jason/Lucia passed off as official.
  * Build: `tools/meme_build.py media/configs/<name>.json` (white pill caption, pops for punchline, footer
    with AI label + fan-page line, music loudnorm -14). AI clips: ElevenLabs kling-2.5-turbo, 9:16, 5 s,
    ~2.1k credits each (Seedance 2.5 = 14k, too pricey). Keep raw AI clips in media/raw/ai/ for reuse.
  * Write 5 captions per idea, pick the one a 19-year-old would send to the group chat. If you have to
    explain it, kill it.

- TWITCH CLIP PULL (tested 2026-11-18): yt-dlp works per channel (list top clips by views, range 24hr/7d,
  download 1080p mp4). `tools/twitch_clips.sh` loops over Twitch creators in watchlist.md. NOT working:
  whole GTA 6 category listing (yt-dlp unsupported; unofficial Twitch API rejected). Full-category
  discovery: `python3 tools/twitch_top.py <hours> <n> <langs>` (official API, WORKS since 2026-11-18;
  token = env var TWITCH_TOKEN in the CLOUD gta6 environment, verified working 2026-11-18; expires ~60 days (~mid-Jan 2027) -> on 401 tell owner to redo the authorize link with redirect_uri https://github.com/73Cosmin/gta6channel and update the variable). Download a clip with
  yt-dlp <clip url>. Skip anything claiming to play early / before release (hard rule 4).

- OWNER (2026-11-18): don't filter clips for crude/dark/edgy humor; owner likes black humor (e.g. MontanaBlack).
  Only reject for the hard rules (leaks/play-early, spoilers, unverified facts, takedown list) or content
  that would get the post removed by the platform (slurs, nudity, real threats).

- Trailer 2 file ends (~2:40) on the OLD date card "MAY 26, 2026". Never use frames/clips from ~2:35 on.


## Notes
- 2026-11-18 04:15 run: no GTA 6 posts sent yet (first goes out 08:15), so nothing to score. Test set up for
  this run: a no-VO text-over-clip MEME (meme_nz_wait, 11 s) vs the VO info videos (launch v4, how-to v5),
  same platforms, same day. Compare shares+comments per view at the next run.
- Build env: system Pillow is broken in fresh containers; run info_build.py with a venv python
  (`python3 -m venv /tmp/venv && /tmp/venv/bin/pip install pillow`). Memes without voice: pass a silent
  mp3 (media/raw/silence_10s.mp3) as `vo` and `words: []`; keep title2 at size <=46 for long lines.
- 2026-11-18: The TikTok account still shows older Fortnite posts (Sep–Nov 2026) from a previous niche.
  Expect early GTA 6 reach to come from non-followers; judge posts on reach, not follower count.

## Tools (2026-11-18)
- `media/official/trailer2_landscape_clean.mp4`: official GTA 6 Trailer 2, 1920x772, watermark + black bars
  cropped, no audio. Use as background footage (credit "Footage: Rockstar Games (Trailer 2)").
  Avoid ~0-6 s (rating card/fade), ~10 s and ~155 s (OpusClip emoji stickers), ~70-74 s ("Rockstar presents").
- `tools/info_build.py`: builds the owner's favourite info style (blurred bg + sharp band, one-word
  captions from ElevenLabs Scribe word timings, red arrow pop-ins, checklist). Pass PRECROP=null for the
  clean trailer file. Edit the `steps` list per video.
- 2026-11-18 07:18 run: still no GTA 6 post old enough to score (first sends 06:58-07:02). Old Fortnite TikToks
  show the pattern to copy: posts with a question/claim caption ("Do you also think I am the best console
  player?", 8.6k views) out-reach plain emoji captions ~8x; avg watch 7-20 s -> keep clips <=20 s.

- 2026-11-18 19:15 run: still no fresh numbers (Buffer metrics frozen at send time for YT/IG/X and recent TikToks), so no new winner/loser yet. Applied existing lesson: clip cut to 13.6 s, fail lands at ~9 s, A/B question in caption. NEW craft rule: Twitch clips often fade to BLACK after a WASTED screen -> always end the cut on the WASTED card (check the last 3 s for black before publishing). Fallback when ElevenLabs is down: `python3 -m pip install faster-whisper` + model 'small' with word_timestamps (wrap the loop in try/except, it can crash on the final segment).

- ELEVENLABS VIA ENV (owner, 2026-11-18): the MCP connector failed (400), so the owner added the API key as env var ELEVENLABS_TOKEN
  in the cloud gta6 environment (same as TWITCH_TOKEN). Use `tools/eleven.py` (check/tts/scribe/music). It only
  reaches sessions started after the variable was added. Run `python3 tools/eleven.py check` at the start of a run;
  on 'No ElevenLabs key' or HTTP 401 -> tell owner (ACTION NEEDED) the variable is missing/expired.

- 2026-11-18 22:15 run: still no real reads (Buffer frozen at send for all but Monte TikTok) -> no new winner/loser; rule stands.
  NEW craft lesson: many top Twitch "GTA 6" clips are (a) muted/silent re-uploads or (b) the game's own story dialogue, not
  the streamer talking (Speed robbery: lines are Lucia's, in-game subs visible). Check volumedetect (> -60 dB) and the in-game
  subtitle line before picking; prefer clips where the STREAMER reacts. Applied: rejected silent Kai clip; Speed clip labelled SPOILER.
  Twitch clip "uploader" in yt-dlp is the clipper, not the streamer -> name files by the clip URL, credit the channel.
- 2026-11-19 04:10 (owner + data): NIGHT POSTING LOSES. TikToks at 00:30/02:00/03:30 Vienna: 19/4/4 views after 1-3 h, vs
  715-782 for daytime clips (Monte TikTok had 376 within 40 min at 07:00). Even US-evening timing doesn't help: TikTok's
  first test audience for this account is EU. RULE: no videos 00:00-08:00 Vienna; clip slots 12:30/17:30/21:00 (+15:00 TikTok).
- 2026-11-19 OWNER: thirst/vibe posts on X (ref 'Mandy in GTA 6 🥵🔥' went viral). Rule added to playbook: real footage only (official or credited streamer gameplay), no AI fakes, no nudity, adults only, 1 per run on X in 16:45-22:45.
- 2026-11-19 07:15 run: Buffer still frozen since 23:42 UTC -> no new winner/loser. Only new data = owner's night TikTok reads (19/4/4)
  already turned into the no-night rule. APPLIED: first "impressive/jaw-drop" creator clip (CaseOh seaplane crash that floats) vs our
  funny/fail clips, same 12-15 s length, payoff line kept, rating-style A/B ("10/10 or 0/10?"). Test impressive_vs_funny: compare
  likes+shares/view vs CaseOh respray (Nov 19 17:30) once reads exist. Craft: X hot takes must not presuppose unconfirmed modes
  (e.g. "GTA 6 Online") - keep to official places/characters from the trailers.
- 2026-11-19 10:15 run: Buffer STILL frozen since 23:42 UTC (11 h) -> no new winner/loser; the TikTok metric feed seems to refresh
  only about once a day, so judge clips on the next nightly refresh, not per run. APPLIED the standing winners' pattern (full
  setup->payoff, DE big streamer, punchline line in the first 1 s, A/B end card "Mutig oder dumm?"): Papaplatte gas-station crash,
  12.3 s, cut ends ON the WASTED card (frame-checked at 13.9 s source, no black). New test fail_payoff_prime_time: first clip in the
  21:00 slot -> compare with the 12:30/17:30 clips once reads exist. Craft: info_build uppercases words and strips .,!? before
  matching red_words, and "ß" becomes "SS" (write red_words as e.g. "SCH*ISSE").
- 2026-11-19 13:00 OWNER REFERENCE (media/references/ref_stacked_monte.png, a Monte/Schradin repost with 8.9k likes, 958 saves,
  6k shares): STACKED layout looks much better than our blurred band -> new default for streamer clips: facecam full width on top,
  gameplay below, title = black TikTok Sans on white rounded line boxes on the seam, phrased as a question. Built into
  info_build.py ("facecam" key). Craft: pick a facecam rect with aspect ~1.54 that keeps the whole head (cap included); the
  gameplay half is a centre crop, so check that the action isn't at the far left/right. NOTE the reference got 958 saves +
  6k shares on the SAME Monte/Schradin moment we posted -> moment choice is right, packaging was the gap.
- 2026-11-19 13:15 run: Buffer still frozen since 23:42 UTC (13.5 h) -> no new winner/loser. Standing winners (Monte 30 s full arc 34 likes,
  HOW TO info 43 likes) say: full setup->payoff + a pick-a-side question. APPLIED: CaseOh "Grandma Peggy" keeps the whole callback arc
  (prediction at 1.5 s -> payoff at 9-14 s), black-humor A/B "Too far or funny?". New test morning_slot_dark_humor: first clip in the
  07:00 TikTok slot -> compare with the 12:47/16:15 clips once reads exist. Craft: top Twitch clips repeat across days (the 17k
  "How did they survive" = our seaplane clip) -> check media/raw/clips + Scribe text against earlier cuts before building.
- 2026-11-23 09:19 (owner screenshot): Platinum checklist slideshow (EN, card style, 10 slides 4:5, posted MANUALLY in the TikTok app with trending sound 'burn this shit down') = **13.6K views + >700 likes after ~1 h**. That's the fastest start we've had (controls slideshow 3.6K @13.8 h; Monte Mentality 16.3K total). Same day: Eli Mentality 338, Papaplatte Mentality 307, Versus 241.
  LESSON: a save-worthy EN checklist/guide slideshow + an in-app trending sound beats our single streamer clips by about 40x. Next: 1 such slideshow every morning (07:00 or 12:00). Hand the owner the slides as files to post manually with a sound (Buffer photo reminders failed). Topics must be facts.md-backed or credited lists (like @kikegames97), never invented numbers.
- 2026-11-23 10:06: Platinum slideshow 29K @~2 h (still on FYP). Research (Buffer 11M-post study, Quso, Social Media Examiner): no solid evidence that a new post cannibalizes a viral one - each video is tested on its own seed audience. The 'wait 6-8 h' advice comes only from vendor blogs with no data. RULE: keep the normal slots while a post is viral. The best follow-up is the SAME theme within 24-48 h (EN guide/checklist slideshow) to keep the new viewers.
- 2026-11-23 13:30 OWNER pulled the Top-3 Tier compilation (17:00) before it went out: 'nicht gut'. Second compilation rejected/flopping this week (Top-5 726 median). Until a compilation clearly beats the slideshow baseline, the daily 'creative' slot goes to an EN guide/checklist slideshow (owner-picked source), not a Top-3/5 re-cut.
- 2026-11-25 13:33 (owner reads): own-gameplay DIALOGUE clip (Lucia roasts Jason, 53 s, no music, full 16:9 band with game subs + our word captions) = 221 views / 3 likes @1 h -> flop vs cashier fake robbery (908 @1.5 h). Difference: cashier had an ACTION payoff (punch, slow-mo, sting) and a question hook; Lucia = 53 s of talking while driving, no visual event, no music, double subtitles. LESSON: own gameplay needs a visible payoff in the first 3-5 s and <=35 s; pure dialogue scenes only as a tight 10-15 s cut ending on the best line. Also: owner rated our Monte cow clip 'schlecht' (weak payoff = small poop) -> don't build creator clips whose payoff is a tiny detail.
- 2026-11-25 23:12 (owner read): hurricane how-to slideshow 543 views / 17 saves / 0 shares, 3.7/10 photos @~6 h vs Platinum 270K. Saves>likes ratio is fine (utility content), but the cover didn't stop the scroll: AI-looking thumbnail art (glossy, PS5-Pro-ad style) reads as fake to GTA viewers. LESSON: slideshow covers = real in-game frames (HUD/in-game UI visible is a plus), one clear subject; test A/B covers on re-upload.
- 2026-11-26 13:15 (Buffer TT 10:36 UTC): hurricane slideshow RE-UPLOAD with cover A (real in-game frame, Jason in the storm) = **2,748 views / 128 likes (4.7%) / 8 shares @4.4 h** vs 543 / 13 likes @5.7 h for the same slides with the AI-looking cover = **5x**, only the cover changed. LESSON (confirmed): slideshow cover = real in-game frame with a character + one promise headline; never glossy/AI-looking art on a cover. A flopped slideshow is worth ONE re-upload with a new real-frame cover. Apply to the owner's mysteries slideshow covers (check they are real frames before the owner posts).
- (2026-11-26 22:15 run) No new Buffer numbers since 15:55 UTC -> no new winner/loser. Process lesson: chapter titles can hide duplicates - dkdynamite's 'Purple Nitrous McLaren' is in-game the Progen Purple Drank Emerus (same model we posted 19:00 + in the 22:00 slideshow). RULE: read the in-game name plate (frame check) BEFORE picking a chapter and compare it with guides_used + recent slideshows. Test started: `guide_short_car_24s` (Urus, 24 s, payoff at 0.2 s) vs Emerus 31.6 s / 24% avg watch - does a shorter guide lift avg watch % above 40%?
- (2026-11-27 01:15 run) Only new read: IG SWAT Reel 131 views / reach 109 / 10.5 s avg @7.5 h - IDENTICAL to the Lucia Reel (131 / 111) -> IG Reels sit at a ~130-view floor whatever the content. LESSON: IG is not where reach comes from right now; keep IG to the 1 strongest guide/day and spend effort on TikTok. Process lesson: Buffer had TWO TikTok posts at 19:00 (Urus guide + SWAT moved there by a manual swap) and the Urus caption still had the banned 'Fan page, not affiliated' line -> RULE: every run lists today's scheduled TT posts, checks for two posts in one slot and greps captions for 'affiliated'/'Fan page' before building anything.

- 2026-11-28 OWNER: slideshows with an OFFICIAL GTA VI ARTWORK on slide 1 always performed best (Platinum 278K Lucia artwork, Hurricane 37K Jason) vs gameplay/map covers (controls 3.6K, collectibles 4.7K, supercars 10K). Rule: every slideshow cover = artwork from brand/artwork/ (22 official Rockstar wallpapers).

## TikTok analytics read (owner screen recording 2026-11-28, period Oct 31 - Nov 27, 28 days)
- 726.4K post views, 565K viewers (565.1K NEW = ~100%), 40.1K likes, 464 comments, 6.1K shares, 1.5K profile views, followers 273 (+239).
- Traffic: For You 94.0%, Search 4.1%, profile 1.8%. Hit-driven: Platinum slideshow 433K = 60% of all views; MontanaBlack Delfin 128K; Hurricane 38K; Monte mentality 16K; everything else 3.5-6.3K.
- CONVERSION IS THE BOTTLENECK: 0.2% of views -> profile visit, 0.03% -> follow. Shares/views 0.84% (good), comments/views 0.06% (weak).
- Viewers 75% male (followers 61/39). Active peak Sat 00-01h; daily views peaked Nov 22 (19.2K).
- Our viewers also watch: Overtime, Typical Gamer, SpectreX Gaming, DarkFire; their top posts = EASTER EGG LOCATIONS (TMNT 8.8M, 4 secret gold guns 8M, Scarface 3.4M) and VIBE EDITS with music ('the reason is you #gta6 #miami' 8.3M/2.8M).
- Actions: series + 'Part 2' CTA, pin the 3 best posts, one consistent identity (English, same cover look), search keywords on the cover + caption, easter-egg location lists, /edit vibe edits, a late slot ~21:30-23:00.

- (2026-11-29 05:34, buffer) OBSERVATION: IG crab guide Reel 144 views / reach 134 / 3 saves / 8.6 s avg @14.6 h, vs 143 @4.7 h = no growth after the first hours (IG read, not a 24 h verdict yet).
  HYPOTHESIS: IG still caps our Reels at the ~130-150 floor (SWAT 131, Lucia 131, crab 144); serial killer (504 / 36 saves) is the only one above it.
  EVIDENCE: 4 Reels (Lucia, SWAT, crab, serial killer); 3 of 4 at the floor.
  ACTION: keep IG to the IG 30-day test in config (own Reels 3-4/week + INTEL carousels), measure follows per 1,000 reached + saves; no new test.
  APPROVAL: no (hypothesis)

- (2026-11-29 08:37, buffer) OBSERVATION: YT refresh 05:00 UTC Nov 29. 3 money mechanics list guide (52 s, specific last-point tease, bank-app card) = 3,372 views / 81 likes @12.0 h, the fastest YT guide since serial killer (18,495 @47 h). Same day: money glitch 1,919 @16.5 h, crab lab 1,637 @20 h, health 1,319 @23 h. TikTok copies of the same files: 3 mechanics n/a, money glitch 217 @1.5 h, health 547 @8 h.
  HYPOTHESIS: on YT a list guide with a concrete money payoff + specific tease beats single-item quests of the same day (2-2.5x at comparable or earlier windows).
  EVIDENCE: 1 list guide vs 3 single guides on one day (one post, different windows: needs the 24 h reads to compare).
  ACTION: compare all four at their 24 h/7 d YT reads; next YT guide picks prefer a list/money angle when the source offers one. No new test.
  APPROVAL: no (hypothesis)

- (2026-11-29 18:37, buffer) OBSERVATION: first TikTok 24 h guide read under v7: money glitch guide (83 s, glitch, step by step) = 671 views / 40 likes / 10 shares / 16.5 s avg @24.5 h; same file on YT 1,919 @16.5 h. Other TT guides at later windows stay low: health 859 @31 h, Rolls Royce 408 @42 h, pink Porsche 495 @52 h, serial killer 2,027 @55 h (YT 18,495). Owner-posted neon slideshows at the 3 h check: BuckMe 3,028 @2.4 h (22.1 s avg), Dark Mysteries 1,130 @3.0 h (18.7 s avg).
  HYPOTHESIS: on TikTok guides stay 3-10x below their YouTube copies even when shares are good, so the v7 split (guides on YT, slideshows on TT) fits the data; slideshows reach guide 24 h numbers within 3 h.
  EVIDENCE: 5 TT guides vs their YT copies (serial killer, pink Porsche, health, money glitch, Rolls Royce); 2 slideshows at 3 h only (no verdict before 72 h).
  ACTION: no new test; compare BuckMe vs Dark Mysteries vs Lucia outfits at 72 h (Dec 2) for the series/cover tests.
  APPROVAL: no (hypothesis)

- (2026-11-29 21:45, buffer) OBSERVATION: daily read (evening review). Best by window: Hurricane re-upload slideshow (real-frame cover) 40,539 views / 534 shares / 2,189 likes @78.8 h (closest read to 72 h; 37,412 @32.8 h = still growing slowly). Weakest 24 h video read today: money glitch TT guide 671 @24.5 h. New late reads: Lucia roast YT 16,946 / 774 likes @85 h (TT copy 548 @97.8 h = 31x), owner-posted mysteries Part 1/3 TT 5,154 @103.6 h. Today's posts (BuckMe 3,028 @2.4 h, Dark Mysteries 1,130 @3.0 h, 3 mechanics TT 300 @7 h, Urus YT, IG 3 mechanics, Lucia outfits, owner YT Short) have no window read yet.
  HYPOTHESIS: on YouTube even non-guide own-gameplay Shorts with a character hook can break out late (Lucia: 2,004 @11 h -> 16,946 @85 h), so YT reads before 72 h understate winners.
  EVIDENCE: 2 YT late climbers (Lucia roast, serial killer 18,495 @47 h) vs flat YT copies (SWAT 1,218 @61 h, cashier 1,170 @109 h).
  ACTION: no new test; read YT at 7 d as well before calling a YT loser.
  APPROVAL: no (hypothesis)

- (2026-11-29 21:45, buffer, WEEKLY REVIEW Nov 22-29) OBSERVATION: views_24h column, 42 posts with a number (some cells are 24-33 h reads, YT send-time zeros excluded from verdicts).
  TOP 3: Platinum slideshow 278,299 (TT, Nov 23) · Hurricane re-upload slideshow 37,412 (TT, Nov 26) · serial killer guide 17,803 (YT, Nov 27). BOTTOM 3 (real reads): X story threads 2 / 3 / 4 impressions (Kai Cenat runs, Kai vs Speed, Monte Hebel); worst non-X: IG Reels ~131-133 (Lucia, SWAT) and Monte vs Papaplatte versus TT 263.
  MEDIANS (24 h): by platform TikTok 671 (n17) · YouTube 1,218 (n6) · Instagram 208 (n6) · X 8 (n13). By format: TT slideshows ~23.7K (n4: Platinum, Hurricane, Supercars, Collectibles) · guides 915 (n10) · own gameplay 373 (n6) · creator clips 291 (n6) · versus 263 (n3) · X story 9 (n12). By slot: 07:00-07:21 starts lead (07:00 median 1,319 n5 + Platinum/Hurricane/Collectibles); 10:00 88 (n6, mostly X/IG); 16:45 + 22:45 = X only (10 / 7). Series: none yet (v7 started today, 0 series-tagged posts).
  GROWTH TARGETS: profile visits/views and follows/views can't be read from Buffer -> owner's TikTok analytics read needed (baseline 0.20 % / 0.03 %, targets 0.35 % / 0.05 %).
  HYPOTHESIS: the v7 split holds: TT slideshows ~25x TT guides, guides belong on YT (median 1.8x TT), X story threads and IG Reels add almost no reach.
  EVIDENCE: 42 posts across 4 platforms (slideshow n4 is small and hit-driven: Platinum is an outlier, not a norm).
  ACTION: keep to experiments.csv (TT-SERIES-001, TT-COVER-003 running). PROPOSAL for owner (not applied): consider a 07:00 slideshow slot as the main slideshow start (all 3 top slideshows started 07:00-07:21); this is a schedule change and needs an approved owner_feedback block.
  APPROVAL: no (hypothesis / proposal)
- 2026-11-30 OWNER: hybrid (card cover + neon body) rejected ('gefällt mir nicht'). Running a 3-day A/B test card vs neon (plan in media/slideshow_queue.md). Early read Nov 29: BuckMe neon 7.0K @12h, Mysteries neon 4.4K @8h, Cheetah neon 2.1K @28h vs card Supercars 9.8K @16h, Collectibles 3.9K @11.5h.

## 2026-11-30 - TikTok slideshow read (owner screenshots, 14:35)
OBSERVATION: 9 FREE CARS (card cover + every car = gameplay frame + MAP 'HEAD HERE', 11 slides) = 87.5K views in ~20 h, still rising
(peak ~10K/h at h18), save rate 7.5%, like 7.0%, shares 576, +43 followers. NEON posts: Side Missions 8.2K at 3 h (save 3.6%),
Darkest Mysteries 5.6K at 23 h (save 3.2%, +7), BuckMe 7.4K at 28 h (save 0.6%, +1, dead after 6 h). Photos viewed ~50% of the deck on ALL
of them (3.4-5.5 slides) -> layout does not change swipe depth; slide 4 follow slide is seen by about half.
HYPOTHESIS: the push comes from SAVES, and saves come from usable LOCATION utility (real screenshot + map = 'I will need this in-game'),
not from the layout skin. Text explainers (BuckMe) get no saves and die. Lore/mysteries spike then stop.
EVIDENCE: 1 strong post + 3 comparisons, different ages (20/3/23/28 h) -> not a rule yet.
ACTION: A/B test (neon vs card) keeps running as the owner asked, but the NEW slots (Dec 1 18:30, Dec 2) get LOCATION topics with real
gameplay frame + map per item; Free Cars Part 2 has priority while Part 1 is still climbing.
APPROVAL: owner informed 2026-11-30.
- (2026-11-30 05:40, buffer) OBSERVATION: owner-posted "9 FREE cars" slideshow (old free-cars v4 file, card style, no series tag) = 13,931 views / 774 likes / 69 shares / 14.7 s avg @5.1 h, the fastest slideshow start since Hurricane. Neon slideshows at similar early windows: BuckMe 3,028 @2.4 h, Dark Mysteries 1,130 @3.0 h. IG 3-mechanics Reel 131 views / 4 saves @4.6 h (same IG floor ~130).
  HYPOTHESIS: concrete "free car / where to find" lists pull harder on TikTok than explainer/mystery topics, independent of layout (supercars 11K, free cars 13.9K @5 h vs BuckMe/mysteries 1-3K early).
  EVIDENCE: 3 car-list slideshows (supercars, free cars, Cheetah 2.1K @28 h = weaker) vs 2 explainer/mystery slideshows; windows differ, no verdict before 72 h.
  ACTION: compare at 72 h (Dec 2); A/B card vs neon keeps running as planned; prefer car/money list topics for new INTEL builds.
  APPROVAL: no (hypothesis)

- (2026-11-30 08:37, buffer) OBSERVATION: YT refresh 05:52 UTC Nov 30. First clean 24 h YT guide read: Urus (single free car, 24 s) 1,436 views / 23 likes @23.9 h. Money list guide (3 mechanics) 14,064 / 323 likes @36.8 h (3,372 @12 h). Serial killer quest 18,586 @71.9 h (views_72h). Same-period single-item guides: money glitch 2,095 @41 h, crab 1,752 @45 h, health 1,346 @48 h, Rolls Royce 2,809 @59 h. Owner-posted Short yAqBu5TtSP4 1,596 @11.3 h.
  HYPOTHESIS: on YT, list/money guides and story quests break out (14-18K) while single free-car/item guides plateau at ~1.3-2.8K.
  EVIDENCE: 2 breakouts (3 mechanics, serial killer) vs 6 single-item guides; windows differ (24-72 h), topics differ -> hypothesis only.
  ACTION: today's YT 20:00 guide picked a money payout angle ($37,500 NPC encounter); compare its 24 h read with Urus/BWE. No new test.
  APPROVAL: no (hypothesis)

- (2026-11-30 13:40, buffer) OBSERVATION: TT refresh 12:02 UTC Nov 30. Owner-posted "9 FREE cars" slideshow (card style, no series tag) = 72,957 views / 4,913 likes / 458 shares / 16.2 s avg @18.0 h (13,931 @5.1 h), 2nd-biggest slideshow ever after Platinum and already above Hurricane's 41,823 @101.8 h. Supercars card list 11,679 @70.5 h (views_72h). Neon explainers at ~2 days: BuckMe 7,370 @49.5 h, Dark Mysteries 5,462 @45.3 h. Side Missions neon (today, A/B) 4,134 @1.2 h = fastest neon start so far.
  HYPOTHESIS: "FREE car + where to find" lists are the strongest TikTok slideshow topic we have (shares/views 0.63 % vs BuckMe 0.05 %); layout is secondary to topic.
  EVIDENCE: 2 car-list slideshows (free cars, supercars) vs 2 neon explainers (BuckMe, mysteries); windows differ, card-vs-neon A/B mixes layout and topic -> hypothesis.
  ACTION: free cars 72 h read Dec 2; next INTEL picks from the queue prefer car/money lists (a FREE cars Part 2 / "more free cars" list if verified sources exist). No new test.
  APPROVAL: no (hypothesis)

## 2026-11-30 - TikTok "unoriginal" restriction on a streamer clip
OBSERVATION: NickEh30 fire-circle (stacked Twitch facecam + gameplay, word captions, 36.6 s, posted 16:30) was marked "Visibility restricted:
Unoriginal, low-quality" within 20 min (no For You). TikTok: "copied from other sources without new, creative edits".
HYPOTHESIS: raw stream cuts of a big streamer get fingerprinted as duplicates (his clip channels post the same moments); captions alone do not count as
transformation. Repeated flags can lower account-level reach.
EVIDENCE: 1 flagged post (first flag on the account per log). Not a rule yet.
ACTION: the 2 other same-stream clips (20:00, 22:00) moved to drafts. Streamer clips need visible own work before posting: own hook title box,
@ne0nleonida watermark, zoom/replay of the key moment, reframed layout (not the 1:1 stream layout). Owner decides whether the inbox test continues.
APPROVAL: pending owner.

## 2026-11-30 - streamer clips on @ne0nleonida (owner screenshot 21:21)
OBSERVATION: NickEh30 fire-circle REMIX (own layout, not restricted) = 121 views @1.3 h, avg watch 7.6 s of 33.8 s, 4.8% full, 0 follows.
All ~20 creator/streamer clips since Nov 18: 24 h views mostly 130-900 (one outlier Monte dolphin 75K, Monte Vice City 3.4K),
vs utility slideshows 5K-87K.
HYPOTHESIS: the account's audience graph is GTA 6 guide/location savers; streamer reaction clips reach the wrong viewers and get no push.
EVIDENCE: ~20 posts over 12 days, consistent. Strong enough to propose a change, owner decides.
ACTION: proposed to owner: no more streamer clips on the main account after the inbox test; a separate clip account instead.
APPROVAL: pending owner.

## 2026-12-01 05:34 run - Instagram 72 h reads + Chapter 4 INTEL #001 early read
OBSERVATION: IG refresh 23:37 UTC Nov 30: serial killer Reel 595 views @89.6 h (504 @24 h, +18 % late, 36 saves); crab/machine-gun 147 @86.6 h, Porsche 167 @86.6 h, 3 mechanics 132 @28.6 h (flat since 4.6 h), Urus 131 @4.6 h with avg watch 4.5 s (3 saves). Owner-posted Chapter 4 missables slideshow (INTEL #001, NEON) 1,618 TT views @10.6 h, 16.6 s avg.
HYPOTHESIS: IG Reels plateau at ~130-170 within 5 h unless the topic is a secret QUEST (serial killer keeps growing via saves); car-location Reels don't travel on IG.
EVIDENCE: 6 IG Reels, 1 outlier; n is small, no rule.
ACTION: keep IG Reel slot for secret quests / high-save guides when one is available; today's 20:00 IG = Black Widow Emerus (car) because no unused quest guide exists - compare at 24 h.
APPROVAL: none needed (inside the running IG 30-day test).

## 2026-12-01 08:34 run - YouTube guide reads (Buffer refresh 06:57 UTC)
- (2026-12-01 08:34, buffer) OBSERVATION: $37.5K burned-man NPC payout guide 1,245 YT views @11.9 h (38 likes, 2 comments) vs Black Widow Emerus car guide 853 @25.0 h (11 likes). Older YT: 3 mechanics 15,221 @61.9 h, money glitch 2,113 @66.5 h, crab VF5 1,791 @70 h, hell health 1,358 @73 h, Urus 1,487 @48.9 h; owner Short yAqBu5TtSP4 2,651 @36.4 h.
  HYPOTHESIS: on YouTube, money / secret-encounter guides beat "free car sitting somewhere" guides (car guides cluster at 850-1,700).
  EVIDENCE: money/quest group 3 mechanics, burned man, money glitch (and serial killer 18.6K) vs car group Urus, BWE, Emerus mirror (1.5-1.7K); topics differ, n small.
  ACTION: prefer money / secret-quest chapters for the next YT 07:00 guide; compare burned man at 24 h (next run).
  APPROVAL: no (hypothesis).

## 2026-12-01 13:34 run - TikTok slideshow reads (Buffer refresh 11:04 UTC)
- (2026-12-01 13:34, buffer) OBSERVATION: owner-posted "7 side missions you shouldn't skip" (NEON, 9 slides) 139,148 TT views @24.3 h (views_24h; 7,946 likes, 352 shares, 92 comments, avg 20.8 s). Free cars (pre-v7) 492,243 @41.1 h. Same-age-ish smaller ones: hidden settings INTEL #007 5,297 @14.0 h, Chapter 4 INTEL #001 1,934 @17.5 h, darkest mysteries 6,773 @44.4 h, BuckMe 8,013 @48.5 h, supercars 12,576 @93.5 h.
  HYPOTHESIS: "you're missing out" lists of rewards/content the viewer can still go and get (free cars, side missions) break out; explainers/settings/mysteries stay at 2-13K. Spoiler-heavy "before Chapter 4" lists reach fewer people than spoiler-light lists.
  EVIDENCE: 2 breakouts vs 5 mid posts, all neon/owner-posted with sound; topics differ, windows differ (no verdict before 72 h for slideshows).
  ACTION: when picking queue drafts for the next open FILES/INTEL slot, prefer "free / don't miss / get it now" reward lists; re-read side missions + settings at 72 h.
  APPROVAL: no (hypothesis).

## 2026-12-01 evening review - first 72 h slideshow reads + breakout growth (Buffer TT refresh 19:46 UTC)
- (2026-12-01 21:50, buffer) OBSERVATION: 72 h window: Grotti Cheetah (neon, official-artwork cover, 6 slides) 2,813 TT views @72.5 h, avg 7.4 s, 3 shares = best of today's window; Bonnie & Clyde (card style, gameplay cover, 10 slides) 2,242 @75.5 h, avg 17.2 s, 6 shares = weakest. Outside windows: free cars 593,094 @49.8 h (4,426 shares, +20 % in 8.7 h), side missions 143,562 @33.0 h (+3 % since 24 h = flattening), hidden settings INTEL #007 6,506 @22.7 h, today's outfits #006 7,798 @7.9 h (fastest start of the day), weapons #005 1,072 @5.8 h, mysteries FILES #001 516 @2.0 h.
  HYPOTHESIS: a 2-3K floor is normal for single-item "how to get X" slideshows; the cover type changes little at that level (artwork +25 % views but less than half the watch time). Breakouts come from multi-item "free / don't miss" lists, not from the cover.
  EVIDENCE: 1 artwork vs 1 gameplay cover at 72 h (TT-COVER-003, 1/6 per group, different topics); 2 list breakouts (free cars, side missions) vs ~8 single-topic posts at 1-13K. Hypothesis only.
  ACTION: keep TT-COVER-003 and TT-SERIES-001 running (BuckMe / Dark Mysteries / Lucia 72 h reads Dec 2; series variant 5/6); free cars 72 h read Dec 2 ~19:00 Vienna; outfits #006 is the one to watch at 72 h (Dec 4).
  APPROVAL: no (hypothesis).

## 2026-12-02 evening review - 72 h slideshow reads + Dec 2 posts (Buffer TT refresh 10:06 UTC, i.e. stale by ~11 h)
- (2026-12-02 22:00, buffer) OBSERVATION: valid 72 h read today: BuckMe explained (neon, artwork cover) 8,359 views @71.5 h (reach 7,395, avg 20.6 s, 4 shares) = best; Darkest mysteries (6 + extra, CARD) 7,600 @67.4 h (reach 5,936, avg 17.0 s, 26 shares) = weakest, not fully 72 h. Outside windows: free cars 705,450 @64.1 h (5,177 shares, 72 h read needs a refresh after 18:00 UTC), side missions 148,046 @47.3 h (flat, +3 % since 33 h), outfits #006 14,129 @22.2 h, settings #007 8,585 @37 h, mysteries FILES #001 3,822 @16.3 h (best start of the FILES/INTEL series after outfits), hairstyles #008 1,346 @3.5 h (avg 11.1 s). #009 Port Gellhorn, #004 side jobs and IG burned-man have no metrics yet (blind, not zero).
  HYPOTHESIS: the mid tier (7-14K) is where "secret / rare / explained" topics land, one tier below the free/don't-miss breakouts; BuckMe has high avg watch (20.6 s) and low shares, mysteries lower watch but 6x the shares.
  EVIDENCE: 2 posts at ~72 h, 4 more at 16-37 h; topics differ, Buffer data stale; no rule.
  ACTION: none; keep running tests. Free cars 72 h and Dark Mysteries 72 h to be re-read after the next Buffer TT refresh.
  APPROVAL: no (hypothesis).
