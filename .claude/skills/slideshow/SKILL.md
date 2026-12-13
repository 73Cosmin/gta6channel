---
name: slideshow
description: >-
  Build and publish a branded GTA 6 TikTok photo-mode slideshow (4:5 carousel, 1080x1350) for @ne0nleonida:
  card-style cover, branded body slides, save-worthy utility topic, caption, sound, Buffer REMINDER.
  Use for "slideshow", "Slides", "carousel", "photo post", "X and their locations", checklist / how-to /
  "all collectibles" / "free cars" posts, or when a content run fills a slot with a slideshow.
---

# slideshow

> **WHO BUILDS (owner 2026-12-13):** the owner's slideshow agent builds slideshows. The scheduled content run does NOT
> run this skill: it writes topic orders into `media/slideshow_queue.md` and schedules hand-overs. Target: 3 per day (slots in config/publishing_schedule.json).
> The slideshow agent runs as its own routine (`routines/slideshow_run.md`, times = `slideshow_runs` in config/publishing_schedule.json).

> **Slideshows are THE TikTok format** (strategy/current_strategy.md): every slideshow belongs to the series
> **LEONIDA FILES** (easter eggs, mysteries, hidden details) or **LEONIDA INTEL** (locations, cars, weapons, money, how-tos).
> Slots + count: config/publishing_schedule.json. Series tag, numbering, CTA, watermark, cover: config/brand_rules.json.

Our biggest posts are slideshows: Platinum checklist 412K, Hurricane how-to 30K (re-upload, 498 saves @8.5 h),
Collectibles 5.7K, "10 hidden controls" 3.6K. Reference account @gta6clips114 ('CARS AND THEIR LOCATIONS' 4.9M /
406K saves). They travel via **saves + shares**, not comments, and grow in waves for days.

## 0. Hard rules (owner)
1. **Topic = save-worthy utility** people WANT: "X and their locations", "how to get/trigger X", money spots,
   checklists ("everything for 100%"), step-by-step secrets. Items must be cool (supercars, luxury, legendary
   weapons, big money) - no beaters/bikes/trivia ("5 things that happen" = worst slideshow ever, 2026-11-22).
   Lists of many THINGS beat single-item guides.
2. **Every fact real and checked** (own capture or credited guide/stream; read menus/maps from frames, never guess).
   No invented cheat codes/dates (CLAUDE.md hard rule 2).
3. **Branding on EVERY slide** (owner 2026-11-26: "das ist unser Wiedererkennungswert" / "man muss merken dass es von
   meinem account ist"): see 2. DESIGN. Slide 1 is always a branded cover with official artwork (card cover, or the neon builder's cover)
   carrying the series tag + number ('▍LEONIDA FILES #004').
4. **No "Fan page / not affiliated with Rockstar" line** anywhere (hard rule 2026-11-26). Source only TINY bottom-left
   (18 px grey, builders do this). Caption keeps `📋 Source: @creator`.
5. **TikTok = Buffer REMINDER (schedulingType notification), NEVER automatic**: photo posts via Buffer go out with
   NO sound (2026-11-26 cars slideshow, owner took it down). The owner posts in-app and adds the sound.
6b. **COVER = OFFICIAL GTA VI ARTWORK - NO LONGER MANDATORY (owner 2026-12-06: 'die regel mit einem gta 6 cover art kannst du verwerfen, da werden wir etwas flexibler'; use the source post's own first image / a strong real frame when it fits better; artwork is still a good default) (earlier owner 2026-11-28: 'haben immer besser performt wenn auf dem 1. Slide ein GTA Artwork war')**:
   Platinum (Lucia artwork) 278K, Hurricane (Jason key-art look) 37K vs gameplay/map covers 3.6-10K. Use one of the 22 official
   Rockstar artworks in `brand/artwork/` (portrait 1215x2160, from rockstargames.com/VI/downloads): card builder cover `"img"`,
   neon builder cover `"art"` + `"art_y"`. Pick a mood that fits (Robbery = masked/dark topics, Lock_And_Load/Rooftop = weapons,
   Beach/01 = cars/lifestyle, Official_Cover_Art = big lists, postcards = locations). Gameplay frames stay on the BODY slides.
6c. **OUTFITS / LOOKS MUST BE FULLY VISIBLE (owner 2026-11-30: 'beim letzten Outfit video hat man die nicht gut gesehen')**: never squeeze
   outfits into the NEON 940x410 box (Nov 29 Lucia outfits showed only heads). Use card builder `"bleed": true` slides (image fills
   the whole slide, step/head/1 body line in a bottom band; `crop_y` for tall sources). Example: media/configs/2026-11-30_slides_outfits_masks.json.
6d. **LOCATION SLIDES MUST ACTUALLY SHOW THE WAY (owner 2026-12-01, TikTok comments on '9 FREE CARS', 569K views / 195 comments)**:
   viewers complained: "Wish there was better pics of locations", "You don't describe what cities they're in. You just say location.
   I can't just tell from the highway", "The one truck I'm interested in you put zero effort on the map", and (42 likes, sarcastic)
   "'Head here' and you zoomed in as much as humanly possible. Thanks!". Rules for every list-with-locations slideshow:
   (1) Name the CITY / area in text on every location slide ('LEONIDA KEYS - near the airport'), not only 'HEAD HERE' or a road;
   (2) the map crop must show context: zoomed OUT enough that coast, city name and main roads are readable, waypoint clearly marked,
   never zoomed in on a blank patch of road; if needed add a second, wider map frame or a small legend line ('~2 min south of X');
   (3) EVERY item gets the same map effort - no item with a weak/missing map (check the item people care most about, e.g. the truck);
   (4) if no clean map frame exists for an item, find one (other source video/chapter) or drop the item - never a placeholder.
   QA check for location slideshows: read each map slide cold - could a stranger find the spot from the slide alone?
6. Bright, clean images only: real in-game frames, no dark/blurry stream shots, no facecam/HUD junk where avoidable.
   Never an AI-looking cover (one did 543 views vs 10.1K for the same slides with a real image = 18x).

## 0b. SERIES + FOLLOW CTA (strategy v7; analytics: 0.03% follow rate, 0.2% profile visits)
- Every slideshow = one numbered entry of FILES or INTEL (number = next free entry in media/slideshow_queue.md; record the
  entry in knowledge/leonida_db.csv). Cover tag `▍LEONIDA FILES #004` (card `tag` / neon pill text).
- **Follow CTA = SLIDE 3-4** (almost nobody swipes to the last slide), with the SERIES VALUE, not a fake 'Part 2':
  neon builder `"follow_slide": {"after": 2, "h1": ["FOLLOW", "THE FILES"], "sub": "We're documenting every GTA 6 secret", "cta": "KEEP SWIPING"}`
  (INTEL: "FOLLOW FOR EVERY HIDDEN LOCATION IN LEONIDA"); the end slide = correctable question + the same CTA again.
  Announce a 'Part 2' only if it exists or is concretely queued.
- Cover + first caption words = the exact search phrase ('GTA 6 SECRET GOLD GUN LOCATIONS').
- End question = something to correct/argue ('Only 1% found #6 - did you?' (made-up hype stats OK in hooks, owner 2026-11-28), 'Which one did I miss? 👇').
- Topics first: easter egg locations, secret weapons, hidden cars, money spots. English only.

## 1. Material
- Source: owner capture > credited YouTube guide (download with `tools/yt.sh <url> --write-info-json -o media/raw/yt/<n>/src.%(ext)s`,
  chapters in `src.info.json`) > credited streams/X posts. `media/raw/yt/` is gitignored - never commit raw footage.
- Per item you need: a BRIGHT shot of the item (studio/garage/daylight) + the pause-map frame with the waypoint
  (or the key step frame). Find timestamps with a contact sheet:
  `ffmpeg -ss A -t L -i src.mp4 -vf "fps=1/2,scale=300:-1,tile=6x6" sheet.jpg` and read it; zoom single frames to read
  names/prices/locations exactly.
- 8-14 items (list) or 5-9 steps (how-to). Cover + items + end slide.

## 1b. Image quality beats "own frames" (owner 2026-11-27: "maximal schlecht ... Bildqualität katastrophal")
Frames grabbed from a 1080p YouTube video (blurred motion, HUD, tiny map) look bad on a 4:5 slide - the owner rejected
the dkdynamite version. When a viral reference post has clean car shots + clear map crops, the owner wants THOSE images
restyled in our look: `slides_v2_build.py` items take `"car_img": [path, top, bottom]` / `"map_img": [...]` (row crops of
the reference image, the reference's own label band cut out) + unsharp mask; cover via card builder `"img"`.
Credit the reference account (`Source: @account (X)` tiny + `📋 Source:` in the caption).
**LOW-RES SOURCES MUST BE AI-UPSCALED FIRST (owner 2026-11-27: v2 'extrem schlecht, verpixelt' - X images are only ~626 px wide):**
never plain-resize a <1000 px image to a 1080 slide. Run Real-ESRGAN x4 (CPU, ~80 s/image, run in background for many):
`curl -sL -o /tmp/RealESRGAN_x4plus.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth`
(needs `pip install torch --index-url https://download.pytorch.org/whl/cpu`; model stays OUTSIDE the repo), then
`python3 tools/upscale.py /tmp/RealESRGAN_x4plus.pth in.jpg out_x4.png`, and in the config `"img_scale": 4, "sharpen": false`
with the crops still measured on the original. Example: media/configs/2026-11-27_slides_supercars_v3.json.
Example: media/configs/2026-11-27_slides_supercars_v2.json (ref x.com/eliplaysgta, 714K views).
If we use our own frames: only sharp, still, well-lit shots and FULL-SCREEN pause-map frames - never mid-motion frames.

## 2. DESIGN (our look - all builders in `tools/`)
**Cover (slide 1) = card style**, `tools/slides_card_build.py` slide with `"cover": true`:
bright image top (~820 px) fading into dark navy, pill tag top-left `▍GTA VI / <TOPIC>`, teal counter `01 / NN`
top-right, giant white h1 + teal h2 (the promise: 'DID YOU KNOW' / 'YOU CAN TRIGGER A HURRICANE?',
'9 FREE CARS' / 'WITH NO TRACKER'), white sub line, teal `SWIPE FOR ... →`, teal `SAVE THIS LIST/GUIDE` bottom-right,
tiny source bottom-left. Example: `media/configs/2026-11-26_slides_free_cars_v3_cover.json`.

**Body slides** - pick ONE builder per slideshow:
- **List of things + locations** -> `tools/slides_v2_build.py` (item frame top, map bottom, '1. NAME' white + yellow
  info, 'HEAD HERE' + yellow location). ALWAYS set `"brand": {"tag": "GTA VI  /  <TOPIC>"}` -> same pill + teal
  `NN / TT` counter on every slide + teal divider. Its own cover is NOT our style: build the card cover alone
  (`"total": NN` in the card config) and copy it over `01.jpg`.
  Example: `media/configs/2026-11-26_slides_free_cars_v4.json` (+ `_v3_cover.json`) -> `media/edits/2026-11-26_slides_free_cars_v4/`.
- **How-to steps / checklists** -> `tools/slides_card_build.py` all the way (cover + `"step"` slides: image top half,
  teal 'STEP 1', white head, teal bar, body text; `"list"` slides: teal key/value card rows; `"full"` = whole map
  screenshot on a card). Example: `media/configs/2026-11-26_slides_hurricane_reupload.json`.
- **NEON style (owner 2026-11-28: 'in den Farben und Stil hiervon', ref x.com/mtshojib420 528K / 14.7K bookmarks; cover with `"art"`)** ->
  `tools/slides_neon_build.py`: synthwave blurred trailer background (purple/pink), big cream Barlow Condensed titles with
  shadow, slanted colour stripe, ONE accent colour per item, dark info cards (WHERE / WHAT / WHEN + icon), bottom nav row of
  all items with the current one highlighted; our pill + counter on every slide; cover = 6 item circles. Best for 4-8 item
  lists of secrets/mysteries/upgrades. Example: `media/configs/2026-11-28_slides_dark_mysteries.json`.
- Legacy (don't use for new posts): slides_build.py, slides45_build.py.

**End slide**: question the viewer can answer/correct ('WHICH ONE ARE YOU GRABBING FIRST?') + one twist/info line,
branded (pill + counter). Comment trigger must give them something to correct or pick - a neutral A/B gets 0.

## 3. Build + check
```bash
python3 tools/slides_card_build.py media/configs/<date>_slides_<topic>_cover.json   # or the full card slideshow
python3 tools/slides_v2_build.py  media/configs/<date>_slides_<topic>.json          # list body (with "brand")
cp media/edits/<cover_dir>/01.jpg media/edits/<slides_dir>/01.jpg
```
Run `python3 tools/qa_check.py media/edits/<slides_dir>` (size, count, brightness, contact strip) and read the strip; check:
bright images, every name/price/location readable and correct, pill + counter + teal on every slide, nothing cut off,
counter total = real slide count, no disclaimer, credit tiny bottom-left. New design or new topic type -> show the
owner a preview first.

## 4. Caption (≤ ~300 chars)
`<exact search phrase + promise> <emoji> Save this before you <reason>. <question they can answer> 👇`
blank line, `📋 Source: @creator (YouTube)`, then **max 5 hashtags**: #gta6 #gta6cars/#gta6secrets/#gta6tips
#grandtheftauto6 #gta6map (+ #fyp). No fan-page line. Story spoilers -> caption starts with "SPOILER".
Example (cars): "9 FREE cars in GTA 6 with NO tracker + where to find them 🚗 Save this before you spend your money.
Which one are you grabbing first? 👇 / 📋 Source: @subscribefortacos (YouTube) / #gta6 #gta6cars #grandtheftauto6 #gta6map #gta6news"

## 5. Publish
- Commit slides + configs to `main`, confirm each raw URL returns 200
  (`https://raw.githubusercontent.com/73Cosmin/gta6channel/main/media/edits/<dir>/NN.jpg`).
- Buffer TikTok channel `create_post` with all images in order, `schedulingType: "notification"` (REMINDER), at the next open
  slideshow slot from config/publishing_schedule.json (FILES slot or INTEL slot; day-by-day rule). Never automatic.
- In the run's final message tell the owner: slot time, **sound suggestion** (default: official GTA VI soundtrack
  'Flower In A Hurricane'; or a trending GTA sound), and that the caption is in the Buffer reminder.
- If the owner wants to post manually right away: send the slides with SendUserFile (display "attach") + the caption.
- IG (30-day test, config/platform_rules.json): the day's INTEL slideshow also goes out as an IG carousel (automatic) with its
  OWN caption (hook + value + credit + 3-5 hashtags), unless IG already has its 1 post today.
- MP4 variant (test TT-MP4-004 in analytics/experiments.csv): `python3 tools/slides_to_mp4.py <slides_dir> <out.mp4>` -> automatic
  TikTok video; only as part of that test, never the same slideshow twice in a row.
- Log in `log.md`, row in `scoreboard.csv` (format 'Utility slideshow').

## 6. Read + iterate
- Slideshows start slow (Collectibles 137 @30 min -> 3.9K @11.5 h) and grow in waves -> verdict at **72 h**
  (strategy/analytics_rules.md), never delete before. Ask the owner for the 24 h / 72 h TikTok read (Buffer is blind). Key metrics: saves, shares, "photos viewed" (Platinum 5.1/10 = good; 3.2/14 = list too long).
- A flopped slideshow gets ONE re-upload with a new real-frame cover (Hurricane: 543 -> 13.5K with only the cover changed).
- A same-theme "part 2" next to a viral post does not inherit its reach - give it its own strong promise.
- Note wins/losses in `learning.md`; update this skill when the owner changes the look.

## Watermark (owner 2026-11-28)
Every slide/video carries the `@ne0nleonida` watermark from `tools/brandmark.py` (builders add it automatically). Check it is visible in the frame/slide check.
