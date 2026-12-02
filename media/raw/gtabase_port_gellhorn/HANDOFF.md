# Handoff: LEONIDA INTEL #008 - "Port Gellhorn: everything to do" (owner request 2026-12-02)

The owner wants a full slideshow built from these map screenshots. Built and collected by the local Chrome agent.

## Idea (from the owner)
Reference: TikTok photo post by @gta6_clips_365 (https://vm.tiktok.com/ZGd4j7Le5/), "everything you can do in Hamlet":
each slide = one category, numbered title on top ("5. SAFES", "6. ROBBERIES", "7. COLLECTIBLE CARDS", "13. ATMS",
"15. RACES & STUNT JUMPS", "16. DRUG FLAMINGOS"), the same city map crop below with ONLY that category's icons.
Caption hook there: "Think you've discovered everything GTA 6 has to offer? ... How many of these have you discovered?"
Owner: do the same for another city -> **Port Gellhorn** (Kelly County, west coast on the GTABase map).

## Screenshots (this folder)
Source: GTABase interactive map, https://www.gtabase.com/gta-6/map (credit: `SOURCE: GTABASE.COM MAP`).
All 9 use the **identical** crop and zoom (Leaflet zoom 3, "PORT GELLHORN" label left, city centred), 924x1154 px (4:5).
Width < 1000 px -> run `tools/upscale.py` (Real-ESRGAN) first, per style kit rule 5.

| File | GTABase categories shown |
|---|---|
| 01_safes.png | Tresore (safes) |
| 02_robberies.png | Smash 'n' Grabs, Banken, Zahltagkredite (payday loans), Illegale Geschäfte, Hehler (fences), Kitty-Litter-Labore |
| 03_collectible_cards.png | all collectible card sets (Backyard Wrestling, Delights Dancers, Jack of Hearts Dancers, Liberty City Swingers, Los Santos Pounders, Nine1Nine Dancers, Legends of Ratface, VC Club De Fútbol, VC Flamingos, VC Manatees, VC Narcos) |
| 04_cocaine_flamingos.png | Cocaine Flamingos |
| 05_hidden_loot_collectibles.png | Schätze (treasure chests), Luxury Watches, Comics, Meteoriten, Style Magazines, 1010 murals, unique playlists, underwater finds, Waink billboards/sculptures, hidden package |
| 06_vehicles.png | Besondere Fahrzeuge (special vehicles), Fahrzeugaufträge (vehicle jobs), Wymans Oldtimer, Fahrzeugverleih (rental) |
| 07_weapons.png | Unique Weapons, Waffen zum Aufsammeln (weapon pickups), Ammu-Nation, parachute pickups |
| 08_stunt_jumps_races.png | Stuntsprünge, Rennen, Race Challenges, Drohnenrennen |
| 09_activities.png | Basketball, gym, shooting range, slot machines, BASE jumps, knife flights, gang compound, pool, fishing, golf, minigolf, hunting, meditation, car meets |

Visual icon counts inside the crop (my count from the screenshots, not from GTABase data, so treat as approx - better use
no exact numbers or re-count): safes ~19, collectible cards ~19, cocaine flamingos 9, stunt jumps 6 + 1 race start (south airfield).
Categories checked with nothing/very little in the crop (skipped): ATMs to tow (3), Pay 'n' Spray/tuning (4), bus stops.

## Probe already shown to the owner (approved: "Super")
`probe/01-04.jpg`, config `probe_config.json`: CARD layout via `tools/slides_card_build.py`, tag `LEONIDA INTEL #008`,
cover = `brand/artwork/Port_Gellhorn_Postcard.jpg` (H1 "PORT GELLHORN", H2 "EVERYTHING TO DO"),
map slides = `"bleed": true` (full map, text band: teal step line, white head = category, one body line).
Keep this look; numbering in the step line ("01 · ...", "02 · ...") like the reference's numbered titles.

## What to build
Full slideshow 7-13 slides per the style kit: cover, map slides 01-09 (drop the weakest if over 13), follow slide at
position 3 or 4 ("FOLLOW FOR / EVERY HIDDEN LOCATION IN LEONIDA"), end slide with a question
("HOW MANY HAVE YOU FOUND?" / "WHICH CITY NEXT?"). Counter = real total. Caption per kit section 5,
e.g. "Everything you can do in Port Gellhorn, GTA 6 🗺️ Save this before you explore Kelly County. How many have you found? 👇"
+ "📋 Source: GTABase map" + max 5 hashtags (#gta6 #gta6map #gta6tips #grandtheftauto6 #fyp).
Then follow the normal workflow: QA, commit to main (media/edits/2026-12-02_slides_port_gellhorn/), hand to the upload
agent, log in knowledge/leonida_db.csv + media/slideshow_queue.md (INTEL #008) + log.md. Show the owner the slides.
