#!/usr/bin/env python3
"""Streamer inbox: finished clips handed off by the owner's local clip chat (media/streamer_inbox/README.md).

  python3 tools/streamer_inbox.py                      # list ready clips, check JSON + takedowns, run qa_check
  python3 tools/streamer_inbox.py --no-qa              # list only
  python3 tools/streamer_inbox.py --move <file.mp4> used
  python3 tools/streamer_inbox.py --move <file.mp4> rejected "reason"

Exit code 0 always for listing; the per-clip verdict is printed (READY / FIX / FAIL).
"""
import datetime, glob, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INBOX = os.path.join(ROOT, "media", "streamer_inbox")
REQUIRED = ["creator", "creator_handle", "source_url"]
BLOCKED = {"rewinside"}  # playbook: no rewinside clips


def test_active():
    """Owner's streamer-inbox test (config/quality_standards.json): QA FAIL is reported, not blocking."""
    t = json.load(open(os.path.join(ROOT, "config", "quality_standards.json"))).get("streamer_inbox_test") or {}
    today = datetime.date.today().isoformat()
    return bool(t) and not t.get("qa_fail_blocks", True) and t.get("from", "9999") <= today <= t.get("until", "0000")


def takedown_names():
    p = os.path.join(ROOT, "takedowns.md")
    if not os.path.exists(p):
        return set()
    txt = open(p, encoding="utf-8").read().lower()
    return set(re.findall(r"@([a-z0-9_.]+)", txt))


def check(mp4, run_qa):
    side = mp4[:-4] + ".json"
    issues = []
    meta = {}
    if not os.path.exists(side):
        issues.append("no JSON sidecar")
    else:
        try:
            meta = json.load(open(side, encoding="utf-8"))
        except json.JSONDecodeError as e:
            issues.append(f"broken JSON: {e}")
    for k in REQUIRED:
        if not meta.get(k):
            issues.append(f"missing '{k}'")
    who = str(meta.get("creator", "")).lower().lstrip("@")
    handle = str(meta.get("creator_handle", "")).lower().lstrip("@")
    if who in BLOCKED or handle in BLOCKED:
        issues.append("blocked creator (rewinside)")
    if who in takedown_names() or handle in takedown_names():
        issues.append("creator is in takedowns.md -> never use")
    cap = meta.get("caption") or ""
    if cap and "🎥" not in cap:
        issues.append("caption has no '🎥 @creator' credit line")
    if meta.get("spoiler") and cap and not cap.startswith("SPOILER"):
        issues.append("spoiler clip: caption must start with SPOILER")
    mb = os.path.getsize(mp4) / 1e6
    if mb > 50:
        issues.append(f"file {mb:.0f} MB > 50 MB")
    qa = "skipped"
    if run_qa:
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "qa_check.py"), mp4],
                           capture_output=True, text=True)
        qa = "PASS" if r.returncode == 0 else "FAIL"
        tail = (r.stdout + r.stderr).strip().splitlines()[-6:]
        if qa == "FAIL" and test_active():
            print("    ~ qa_check FAIL waived (streamer_inbox_test): " + " | ".join(tail))
            qa = "FAIL (waived)"
        elif qa == "FAIL":
            issues.append("qa_check FAIL: " + " | ".join(tail))
        else:
            print("    qa: " + " | ".join(tail))
    verdict = "READY" if not issues else ("FAIL" if qa == "FAIL" else "FIX")
    return verdict, meta, issues, qa


def move(name, dest, reason=None):
    if dest not in ("used", "rejected"):
        sys.exit("dest must be 'used' or 'rejected'")
    src = os.path.join(INBOX, "ready", os.path.basename(name))
    if not os.path.exists(src):
        sys.exit(f"not in ready/: {src}")
    side = src[:-4] + ".json"
    if os.path.exists(side) and reason:
        try:
            meta = json.load(open(side, encoding="utf-8"))
        except json.JSONDecodeError:
            meta = {}
        meta["rejected_reason"] = reason
        json.dump(meta, open(side, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    for f in (src, side):
        if os.path.exists(f):
            shutil.move(f, os.path.join(INBOX, dest, os.path.basename(f)))
    print(f"moved {os.path.basename(src)} -> {dest}/")


def main():
    a = sys.argv[1:]
    if a[:1] == ["--move"]:
        if len(a) < 3:
            sys.exit(__doc__)
        return move(a[1], a[2], a[3] if len(a) > 3 else None)
    run_qa = "--no-qa" not in a
    if test_active():
        print("streamer_inbox_test ACTIVE: QA failures are reported, not blocking; tell the owner about every clip")
    clips = sorted(glob.glob(os.path.join(INBOX, "ready", "*.mp4")))
    if not clips:
        print("STREAMER INBOX: empty (no clips in media/streamer_inbox/ready/)")
        return
    rows = []
    for mp4 in clips:
        print(f"- {os.path.basename(mp4)}")
        verdict, meta, issues, qa = check(mp4, run_qa)
        rows.append((meta.get("priority", 9), os.path.basename(mp4), verdict, meta, issues))
        for i in issues:
            print(f"    ! {i}")
        print(f"    => {verdict} (creator {meta.get('creator_handle', '?')}, priority {meta.get('priority', '-')}, qa {qa})")
    ready = [r for r in sorted(rows, key=lambda r: (r[0], r[1])) if r[2] == "READY"]
    print(f"STREAMER INBOX: {len(clips)} clip(s), {len(ready)} READY"
          + (": " + ", ".join(r[1] for r in ready) if ready else ""))


if __name__ == "__main__":
    main()
