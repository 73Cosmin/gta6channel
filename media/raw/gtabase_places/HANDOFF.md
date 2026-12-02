# Handoff: "Everything to do in <PLACE>" slideshows for all named GTABase places (owner request 2026-12-02)

Same idea and look as INTEL #008 Port Gellhorn - read `media/raw/gtabase_port_gellhorn/HANDOFF.md` (branch claude/port-gellhorn-maps) first:
reference TikTok by @gta6_clips_365, CARD layout via `tools/slides_card_build.py`, cover = official artwork, map slides as `"bleed"`,
numbered step line per category, credit `SOURCE: GTABASE.COM MAP`, caption + workflow per `knowledge/slideshow_style_kit.md`.

## Screenshots
`media/raw/gtabase_places/<place>/<NN_category>.jpg`, **1080x1350 (4:5), already full size, no upscale needed**. Per place all 9 categories
use the identical crop/zoom (centre = median of all marker positions near the GTABase place label). Towns: Leaflet zoom 3;
Vice City districts: zoom 4; `vice_city` = whole-city overview at zoom 2.2 (very crowded - better as a teaser/overview slide).
Categories (same GTABase filters as Port Gellhorn): 01 safes, 02 robberies (smash 'n' grabs, banks, payday loans, illegal businesses, fences, Kitty Litter labs),
03 collectible cards (all sets), 04 cocaine flamingos, 05 hidden loot & collectibles (treasure, luxury watches, comics, meteorites, style magazines,
1010 murals, playlists, underwater finds, Waink, hidden package), 06 vehicles (special vehicles, vehicle jobs, Wymans classics, rentals),
07 weapons (unique weapons, weapon pickups, Ammu-Nation, parachutes), 08 stunt jumps & races (incl. race challenges, drone races),
09 activities (basketball, gym, shooting range, slots, BASE jumps, knife flights, gang compound, pool, fishing, golf, minigolf, hunting, meditation, car meets).

## Icon counts per screenshot (`data.json`)
Counted by script from the GTABase markers inside each 4:5 frame (includes icons at the frame edges that belong to neighbouring areas,
so use them to RANK categories, not as exact on-slide claims). Rule of thumb: skip a category with < 4 icons.

| place | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | usable |
|---|---|---|---|---|---|---|---|---|---|---|
| VICE CITY | 117 | 65 | 85 | 20 | 73 | 77 | 64 | 43 | 106 | 9 |
| VICE BEACH | 30 | 14 | 25 | 5 | 18 | 28 | 12 | 19 | 26 | 9 |
| AMBROSIA | 15 | 5 | 12 | 6 | 7 | 28 | 8 | 21 | 12 | 9 |
| MILLPORT | 13 | 1 | 12 | 1 | 14 | 9 | 6 | 9 | 8 | 7 |
| BELVILLE | 16 | 12 | 12 | 5 | 8 | 20 | 9 | 11 | 12 | 9 |
| WANING SANDS | 15 | 3 | 11 | 7 | 9 | 18 | 5 | 8 | 12 | 8 |
| CAPRI | 17 | 2 | 18 | 7 | 38 | 25 | 6 | 5 | 5 | 8 |
| WATSON BAY | 10 | 7 | 18 | 8 | 23 | 15 | 18 | 7 | 10 | 9 |
| HAMLET | 26 | 11 | 14 | 8 | 17 | 10 | 27 | 13 | 20 | 9 |
| KEY LENTO | 10 | 6 | 11 | 6 | 83 | 14 | 34 | 4 | 19 | 9 |
| GOOSE KEY | 3 | 0 | 1 | 3 | 9 | 1 | 4 | 3 | 4 | 3 |
| GLORIANA KEY | 5 | 0 | 5 | 2 | 12 | 5 | 0 | 6 | 20 | 6 |
| DALTON ISLAND | 14 | 5 | 11 | 2 | 8 | 8 | 5 | 10 | 8 | 8 |
| CATALAN KEY | 16 | 6 | 20 | 5 | 19 | 8 | 7 | 11 | 50 | 9 |
| DOWNTOWN | 28 | 18 | 17 | 5 | 14 | 10 | 10 | 1 | 22 | 8 |
| LITTLE CUBA | 26 | 16 | 9 | 2 | 13 | 7 | 15 | 7 | 17 | 8 |
| CROSSTOWN | 28 | 23 | 18 | 6 | 23 | 24 | 13 | 4 | 14 | 9 |
| LA PERLE | 32 | 27 | 20 | 7 | 22 | 24 | 16 | 6 | 10 | 9 |
| STOCKYARD | 19 | 16 | 13 | 4 | 17 | 14 | 14 | 7 | 7 | 9 |
| TEQUESTA | 15 | 11 | 17 | 4 | 11 | 4 | 8 | 4 | 21 | 9 |
| BAYSIDE | 22 | 16 | 15 | 6 | 20 | 20 | 12 | 3 | 12 | 8 |
| ROCKRIDGE | 29 | 24 | 20 | 5 | 24 | 17 | 19 | 2 | 7 | 8 |
| SALTON | 21 | 10 | 20 | 4 | 11 | 2 | 12 | 11 | 17 | 8 |
| SOUTHSIDE | 9 | 9 | 11 | 5 | 4 | 3 | 5 | 4 | 11 | 8 |
| BALSERO | 11 | 5 | 6 | 1 | 4 | 6 | 6 | 2 | 1 | 6 |
| PEACOCK BAY | 14 | 11 | 9 | 3 | 7 | 7 | 5 | 3 | 19 | 7 |
| DECOR DISTRICT | 16 | 12 | 10 | 2 | 12 | 13 | 11 | 6 | 4 | 8 |
| OCEAN BEACH | 15 | 10 | 16 | 3 | 5 | 9 | 3 | 9 | 6 | 7 |
| WASHINGTON BEACH | 4 | 1 | 4 | 1 | 4 | 8 | 5 | 5 | 15 | 7 |

Columns 01-09 = categories above.

## Notes / suggestions
- Port Gellhorn is already handed off separately (INTEL #008). Each place = its own INTEL number, next free numbers from media/slideshow_queue.md.
- Strongest standalone towns: Vice Beach, Hamlet, Key Lento, Capri, Watson Bay, Ambrosia, Belville, Catalan Key, Waning Sands, Millport, Dalton Island.
- Weak (few icons): Goose Key, Washington Beach, Gloriana Key, Balsero, Southside - merge with a neighbour or skip.
- Vice City districts (Downtown, Little Cuba, Crosstown, La Perle, Stockyard, Tequesta, Bayside, Rockridge, Salton, Southside, Balsero, Peacock Bay,
  Decor District, Ocean Beach, Washington Beach) have no visible borders on the map - say the district name on the slide, maybe a 'Vice City part X' series.
- Official artwork for covers: brand/artwork has postcards for Vice City, Leonida Keys, Grassrivers, Ambrosia, Mt Kalaga, Port Gellhorn; others use a fitting key art.
- Owner wants these built one by one in the usual slots - do NOT schedule them all at once; queue them in media/slideshow_queue.md and build per the schedule.
