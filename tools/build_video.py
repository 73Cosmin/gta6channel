#!/usr/bin/env python3
"""One entry point for all builders (strategy v7): picks the builder from the config's "format", builds, then runs QA.

  python3 tools/build_video.py media/configs/<file>.json [--skip-qa]

"format" values: guide, edit, race_edit, story, quote, top5, mentality, info, clip, meme,
slides_card, slides_v2, slides_neon. Without "format" the builder is guessed from the file name
(_guide_ / _edit_ / _story_ / _quote / _top5_ / _mentality / _slides_). The builders stay as they are; this only
centralises the call + QA (config/quality_standards.json).
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILDERS = {
    "guide": "guide_build_v2.py", "edit": "edit_build.py", "race_edit": "race_edit.py", "story": "story_build.py",
    "quote": "quote_cut.py", "top5": "top5_build.py", "mentality": "mentality_build.py", "info": "info_build.py",
    "clip": "info_build.py", "meme": "meme_build.py",
    "slides_card": "slides_card_build.py", "slides_v2": "slides_v2_build.py", "slides_neon": "slides_neon_build.py",
}
GUESS = [("_guide_", "guide"), ("_edit_", "edit"), ("_story_", "story"), ("_quote", "quote"), ("_top5_", "top5"),
         ("_mentality", "mentality"), ("_slides_", None)]


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    cfg_path = sys.argv[1]
    C = json.load(open(cfg_path))
    fmt = C.get("format")
    if not fmt:
        name = os.path.basename(cfg_path)
        for key, f in GUESS:
            if key in name:
                fmt = f
                break
    if fmt is None:
        sys.exit(f"no 'format' in {cfg_path} and none guessable - add \"format\": one of {sorted(BUILDERS)}")
    if fmt not in BUILDERS:
        sys.exit(f"unknown format '{fmt}' - one of {sorted(BUILDERS)}")
    builder = os.path.join(ROOT, "tools", BUILDERS[fmt])
    print(f"build: {fmt} -> tools/{BUILDERS[fmt]}")
    r = subprocess.run([sys.executable, builder, cfg_path], cwd=ROOT)
    if r.returncode:
        sys.exit(f"builder failed ({r.returncode})")
    if "--skip-qa" in sys.argv:
        return
    out = C.get("out") or C.get("out_dir")
    if not out:
        print("no 'out'/'out_dir' in config - run tools/qa_check.py on the result yourself"); return
    qa = [sys.executable, os.path.join(ROOT, "tools", "qa_check.py"), os.path.join(ROOT, out) if not os.path.isabs(out) else out]
    if fmt in ("quote",):
        qa.append("--no-audio-ok")
    sys.exit(subprocess.run(qa, cwd=ROOT).returncode)


if __name__ == "__main__":
    main()
