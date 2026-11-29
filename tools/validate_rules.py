#!/usr/bin/env python3
"""Rule-conflict check for the NE0N LEONIDA agent setup (strategy v7). Run at the start of every run and before every commit.

  python3 tools/validate_rules.py        -> status block, exit 0 = READY, 1 = conflicts / broken references

Checks: config files exist + parse; slot times appear ONLY in config/publishing_schedule.json; no deprecated rules in active
files (old content plans, fake 'Part n+1' teasers, old voices, story-clip arrow, watermark switched off); the voice ID matches
config/brand_rules.json; every tools/<x>.py named in active files exists; media/configs/*.json parse; scoreboard.csv has
the v7 columns; analytics/experiments.csv is well-formed.
History (history/, learning.md log, log.md, scoreboard notes) is NOT checked - it may mention old rules.
"""
import csv, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
problems, warnings = [], []

CONFIGS = ["config/publishing_schedule.json", "config/platform_rules.json", "config/brand_rules.json",
           "config/quality_standards.json", "analytics/growth_targets.json"]
ACTIVE = ["CLAUDE.md", "playbook.md", "strategy/current_strategy.md", "strategy/analytics_rules.md",
          ".claude/skills/slideshow/SKILL.md", ".claude/skills/edit/SKILL.md", ".claude/skills/guide-video/SKILL.md",
          ".claude/skills/story-clip/SKILL.md", ".claude/skills/sfx/SKILL.md", "media/slideshow_queue.md"]
NEED_FILES = ["strategy/current_strategy.md", "strategy/analytics_rules.md", "facts.md", "owner_feedback.md",
              "history/changelog.md", "analytics/experiments.csv", "knowledge/leonida_db.csv", "scoreboard.csv",
              "log.md", "learning.md", "takedowns.md", "media/guides_used.csv"]
# (pattern, message, allowed-if-line-matches)
DEPRECATED = [
    (r"CONTENT PLAN v[0-9]", "old content-plan reference (current: strategy v7)", None),
    (r"FOLLOW FOR PART|Part n\+1|PART n\+1", "fake 'Part n+1' teaser (v7: series value CTA)", None),
    (r"\bNicholas\b|Roman Voss", "old voiceover voice", None),
    (r"AHc7z8dzjrGlVbbQ8enm|TFmrsRqiMPIeENU66yUi", "old voice ID", None),
    (r"red arrow|the arrow", "story-clip arrow (owner rejected it)", r"(?i)no (red )?arrows?|disliked|komischer Pfeil|arrows. option"),
    (r'"watermark":\s*""', "watermark switched off (brand_rules: never)", None),
    (r"Slide 1 is ALWAYS the card", "card-only cover rule (neon cover is allowed)", None),
    (r"Cover = real frame", "old cover rule (cover = official artwork)", None),
    (r"section\.mp4\",", "guide config built from section.mp4 (use src.mkv + footage_offset)", None),
    (r"(?i)story tweets? per run", "X story tweets are off", None),
]
SLOT_TIME = re.compile(r"\b(0[0-9]|1[0-9]|2[0-3]):(00|30)\b")
SLOT_ALLOW = re.compile(r"(?i)\b(ago|@|read|posted|scheduled|sent|fired|built|at ~|~|utc|owner 20|20\d\d-\d\d-\d\d)")


def read(p):
    try:
        return open(p, encoding="utf-8").read()
    except FileNotFoundError:
        problems.append(f"missing file: {p}")
        return ""


# 1 configs
cfg = {}
for p in CONFIGS:
    try:
        cfg[p] = json.load(open(p))
    except FileNotFoundError:
        problems.append(f"missing config: {p}")
    except json.JSONDecodeError as e:
        problems.append(f"broken JSON {p}: {e}")
for p in NEED_FILES:
    if not os.path.exists(p):
        problems.append(f"missing file: {p}")

# 2 one schedule: slot times only in publishing_schedule.json
schedule_times = set()
sch = cfg.get("config/publishing_schedule.json", {})
for plat in sch.get("platforms", {}).values():
    for s in plat.get("slots", []):
        schedule_times.add(s["time"])
for p in ACTIVE:
    if p == "media/slideshow_queue.md":
        continue
    for i, line in enumerate(read(p).splitlines(), 1):
        for m in SLOT_TIME.finditer(line):
            t = m.group(0)
            if t in schedule_times and not SLOT_ALLOW.search(line):
                problems.append(f"{p}:{i}: slot time {t} outside config/publishing_schedule.json -> refer to the schedule")

# 3 deprecated rules in active files
for p in ACTIVE:
    for i, line in enumerate(read(p).splitlines(), 1):
        for pat, msg, allow in DEPRECATED:
            if re.search(pat, line) and not (allow and re.search(allow, line)):
                problems.append(f"{p}:{i}: {msg}: {line.strip()[:90]}")

# 4 voice id
voice = cfg.get("config/brand_rules.json", {}).get("voice", {}).get("voice_id")
for p in ACTIVE:
    for i, line in enumerate(read(p).splitlines(), 1):
        for vid in re.findall(r"`([A-Za-z0-9]{20})`", line):
            if "voice" in line.lower() and vid != voice:
                problems.append(f"{p}:{i}: voice ID {vid} != brand_rules {voice}")

# 5 tools referenced exist
for p in ACTIVE + CONFIGS:
    if not os.path.exists(p):
        continue
    for t in set(re.findall(r"tools/([A-Za-z0-9_]+\.(?:py|sh))", read(p))):
        if not os.path.exists(os.path.join("tools", t)):
            problems.append(f"{p}: names tools/{t}, which does not exist")

# 6 media configs parse
bad = []
for p in glob.glob("media/configs/*.json"):
    try:
        json.load(open(p))
    except Exception:
        bad.append(os.path.basename(p))
if bad:
    warnings.append(f"{len(bad)} media config(s) not valid JSON: {', '.join(bad[:5])}")

# 7 scoreboard + experiments
try:
    head = next(csv.reader(open("scoreboard.csv", newline="")))
    for c in ["views_3h", "views_24h", "views_72h", "views_7d", "profile_visits", "follows", "series", "metrics_source"]:
        if c not in head:
            problems.append(f"scoreboard.csv lacks column {c}")
except (FileNotFoundError, StopIteration):
    pass
try:
    ex = list(csv.DictReader(open("analytics/experiments.csv", newline="")))
    for r in ex:
        if r.get("status") not in ("planned", "active", "done", "dropped"):
            problems.append(f"experiments.csv {r.get('test_id')}: bad status '{r.get('status')}'")
    active = [r for r in ex if r.get("status") == "active"]
except FileNotFoundError:
    active = []

v = lambda p: cfg.get(p, {}).get("version", "?")
print("NE0N LEONIDA CONFIG VALIDATION")
print(f"Strategy: v7 | Schedule: v{v('config/publishing_schedule.json')} | Platform rules: v{v('config/platform_rules.json')} | "
      f"Brand: v{v('config/brand_rules.json')} | Quality: v{v('config/quality_standards.json')}")
print(f"Active tests: {len(active)} ({', '.join(r['test_id'] for r in active)})")
for w in warnings:
    print("WARN", w)
for pr in problems:
    print("CONFLICT", pr)
print(f"Conflicts / broken references: {len(problems)}")
print("STATUS:", "READY" if not problems else "NOT READY - fix the conflicts above (or report them) before producing")
sys.exit(1 if problems else 0)
