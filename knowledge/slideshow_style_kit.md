# NE0N LEONIDA slideshow style kit (for the local "Chrome" agent)

Everything needed to make TikTok photo slideshows that look exactly like our channel (@ne0nleonida).
Repo: github.com/73Cosmin/gta6channel, branch main. Raw file base: https://raw.githubusercontent.com/73Cosmin/gta6channel/main/<path>
Source of truth for rules: `.claude/skills/slideshow/SKILL.md`, `config/brand_rules.json`. Builders (Python/PIL, the exact reference implementation): `tools/slides_card_build.py`, `tools/slides_neon_build.py`, `tools/brandmark.py`. If this kit and the builders disagree, the builders win.

## 0. Hard rules (never break)
1. Slide size **1080x1350 px (4:5)**, JPG quality 97. 7-13 slides, cover first.
2. Every slide: series pill top-left (e.g. `LEONIDA INTEL #009`), counter `NN / TT` top-right (TT = real slide count), watermark pill `@ne0nleonida`, tiny credit bottom-left.
3. **No "Fan page / not affiliated with Rockstar" line** anywhere (image or caption).
4. Cover = **official GTA VI artwork** from `brand/artwork/` (22 files), never an AI-looking image. Gameplay shots only on body slides.
5. Bright, clean, sharp images. Source images under 1000 px wide must be AI-upscaled first (Real-ESRGAN x4, `tools/upscale.py`).
6. Outfits / hairstyles / looks: the WHOLE look must be clearly visible -> full-slide image, text only in a bottom band (owner rule 2026-11-30).
7. Every fact must be real and from a credited source (X post, guide, own capture). Never invent codes, dates, prices, locations. Hype stats in hooks/end question are allowed ("Only 1% found all 8").
8. Credit every source: tiny on the slide AND `📋 Source: @creator (X)` in the caption. Remove other creators' logos/watermarks by cropping where possible.
9. Spoilers: caption starts with "SPOILER". English only.
10. TikTok slideshows are never auto-posted (no sound possible): they go to the upload agent, who creates a Buffer reminder; the owner posts in the app with sound.

## 1. Series + numbering
- **LEONIDA FILES #NNN**: easter eggs, mysteries, hidden details. CTA: "We're documenting every GTA 6 secret. Follow the Files."
- **LEONIDA INTEL #NNN**: locations, cars, weapons, money, outfits, how-tos. CTA: "Follow for every hidden location in Leonida."
- Next free number: `media/slideshow_queue.md`; log every new entry as a row in `knowledge/leonida_db.csv`.
- Topic must be save-worthy utility ("X and where to find them", "how to get X", checklists). Lists of many things beat single items. Cool items only (supercars, legendary weapons, big money, secrets); no trivia.

## 2. Brand tokens
| Token | Value |
|---|---|
| Background (card) | #14111C (20,17,28) |
| Card/panel | #221D2E (34,29,46) |
| Teal accent | #5EE6C8 |
| White text | #FAF6EE |
| Grey (secondary) | #BEBAC8 |
| Dark pill fill | #120F18 |
| Divider line | #46405A, 2 px |
| Neon pink accent | #FF5FAF (stripe), pill outline #FF6EBE |
| Neon yellow (counter, subtitle) | #FFD25A |
| Neon cream (titles) | #FAF0E1 |
| Neon card | rgba(28,22,52,0.84) |
| Per-item accent colours (neon, ONE per item) | #5EE6C8 #F0566A #F7C948 #B48CF5 #F7924A #6EC6F0 #F06EB4 #A6E36B |
Fonts (all in `brand/fonts/`): card look = TikTok Sans 800 (headlines) / 700 (body) (`TikTokSans-800.ttf`, `TikTokSans-700.ttf`); neon look = Barlow Condensed ExtraBold (titles), Bold (labels), SemiBold (card text). Poppins ExtraBold is for video captions only.

## 3. Two layouts (pick ONE per slideshow)
### A) CARD (how-tos, step lists, collages, outfits) - `tools/slides_card_build.py`
- Margins: left 64, right 1016. Bottom footer line at y=1262.
- **Pill (top-left)**: rounded rect x64..(text+56), y56..112, radius 28, fill #120F18, teal bar (6x28 px) at x84, text 30 px TikTok Sans 800 white.
- **Counter (top-right)**: dark pill, y56..112, text `01 / 13` 30 px 800 teal, right aligned at x1000.
- **Footer**: divider line y1262; credit bottom-left (x22, y1328, 18 px, grey, UPPERCASE "SOURCE: @CREATOR (X)"); watermark pill centred at (540,1288); "SAVE THIS GUIDE"/"SAVE THIS LIST" teal 28 px 800 right at x1016,y1296.
- **Cover**: artwork image fills top 820 px (crop_x picks horizontal focus), fades to #14111C between y560 and y860. H1 white 116 px 800 (auto-shrinks to fit), at x64,y830; H2 teal same size directly below; sub line white 40 px 700 (wrap at width 952); teal 32 px 800 "SWIPE FOR THE STEPS →".
- **Step slide**: image = top 640 px (cover-crop), fade to bg at 480..650. Below: teal label 44 px 800 (e.g. "STEP 3 · LOCATION"), white head 84 px 800 (shrinks to fit), teal bar 120x6, body 34-56 px 700 white (wrap 952). Text block vertically centred in the lower half.
- **Bleed slide (outfits/looks, owner rule)**: image fills the entire 1080x1350 (or `fitw`: collage 956 px wide at y94, centred, nothing cropped); dark gradient only at the bottom ~300 px; teal label 40 px, white head 64 px 800, ONE body line 32 px.
- **List slide**: image top (250-600 px by row count), big white headline over the fade, teal key/value rows in a #221D2E panel with a teal left bar.
- **Full slide**: whole screenshot/map inside y132..1240 with a 4 px teal rounded border.
- **Follow slide (position 3 or 4)**: artwork top 820 px, H1 "FOLLOW FOR" / H2 "EVERY SECRET", sub = series CTA, teal "KEEP SWIPING →".
- **End slide (last)**: artwork top, H1/H2 = a question people can answer or correct ("WHICH ONE ARE YOU GRABBING FIRST?"), sub = hype stat + CTA.

### B) NEON (4-8 item lists of secrets/weapons/settings) - `tools/slides_neon_build.py`
- Background on every slide: a trailer frame blurred (Gaussian 9), saturation x1.3, tinted with a violet -> magenta -> deep blue gradient (70,52,140 / 120,60,140 / 30,30,90) at 55% (file `media/official/trailer2_landscape_clean.mp4` @152 s).
- Top row (y30..78): series pill left (x40, dark #120C26 fill, pink #FF6EBE outline + bar), `@ne0nleonida` pill top centre, counter right in yellow #FFD25A. Credit bottom-left 19 px.
- **Cover**: full-bleed artwork, dark violet fade top (0-470) and bottom (960-1350); H1 two lines cream Barlow ExtraBold up to 140 px with soft shadow, slanted pink stripe, yellow sub line 46 px, row of item circles (r58, ring in the item colour, numbers 01..NN below), cream "SWIPE →" at y1250.
- **Item slide**: picture 940x410 rounded 26 at (70,100); kicker line 40 px bold in the item colour ("03 · LAKE BONNER"); title 118 px ExtraBold cream (shrinks to fit width 970) with shadow; slanted stripe in the item colour; 1-3 dark info cards (940 wide, radius 22): label in item colour (WHERE/WHAT/COST...), text 35 px SemiBold cream UPPERCASE, icon (pin/eye/check/warn) at left; nav row of all item thumbnails at y1214 (88 px tiles, current one outlined in its colour).
- Follow slide after item 2 ("FOLLOW / LEONIDA INTEL"), end slide with question.

## 4. Image handling
- Prefer clean images from the referenced viral X post (owner wants THOSE restyled, not our own blurry stream frames). Crop out the creator's title text and logos; keep in-game UI that proves the fact (item prompt, map pin, settings panel).
- Maps: show the pin clearly; if text on the map is tiny, crop closer.
- Brighten dark shots (Brightness 1.5-1.8) so the slide is never dark; QA: cover and all slides readable on a phone.

## 5. Caption (<= ~300 chars)
`<exact search phrase + promise> <emoji> Save this before you <reason>. <question they can answer> 👇`
blank line `📋 Source: @creator (X)`, then max 5 hashtags: #gta6 #gta6tips / #gta6secrets / #gta6cars / #grandtheftauto6 / #gta6map (+ #fyp).
Example: "9 FREE cars in GTA 6 with NO tracker + where to find them 🚗 Save this before you spend your money. Which one are you grabbing first? 👇"

## 6. Workflow
1. Find the reference post (X) -> download images (fxtwitter API: `https://api.fxtwitter.com/<user>/status/<id>` -> `tweet.media.photos[].url`).
2. Verify the facts (compare with a second source when the post is unconfirmed; drop claims nothing confirms).
3. Build config JSON (copy an example from `media/configs/2026-11-30_slides_*.json`) and run `python3 tools/slides_card_build.py <cfg>` or `slides_neon_build.py <cfg>`, then `python3 tools/qa_check.py media/edits/<folder>`; LOOK at the contact strip (nothing cut off, text readable, counter = real total, pill+watermark on every slide).
4. Commit slides + config to main (`media/edits/<date>_slides_<topic>/`), confirm raw URLs return 200.
5. Hand the finished slideshow (folder, caption with credit, series number, layout, sound idea, AI-label note if the source images look AI-made) to the upload agent (session "Upload-Änderungen"). Never schedule yourself.
6. Log: `knowledge/leonida_db.csv`, `media/slideshow_queue.md`, `log.md`.

## 7. Reference examples (look at these first)
- NEON: `media/edits/2026-11-30_slides_hidden_settings/`, `..._free_weapons/`, `..._chapter4_missables/`, config `media/configs/2026-11-30_slides_free_weapons.json`
- CARD how-to: `media/edits/2026-11-30_slides_prison_tunnel_card/`, `..._mysteries_card/`
- Full-bleed outfits: `media/edits/2026-11-30_slides_outfits_masks/` (config `..._outfits_masks.json`)
- Collage (fitw): `media/edits/2026-12-02_slides_lucia_hairstyles/`
- Official artwork: `brand/artwork/*.jpg`; logos `brand/logo/`.
- Best performers so far: Platinum checklist (412K, Lucia artwork cover), Hurricane how-to, "free cars" list.

## 8. If you build in the browser (HTML/Canvas) instead of Python
Use a 1080x1350 canvas, load the fonts from the repo (@font-face on the raw URLs), reproduce the coordinates above 1:1, export JPG q0.97. Keep the same text, colours and positions; do not invent new layouts. Show the owner a preview of any NEW layout before using it.
