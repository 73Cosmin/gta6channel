#!/usr/bin/env python3
"""SFX library for edits (owner 2026-11-28). Catalog: media/sfx/catalog.json, files: media/sfx/<name>.wav.

  python3 tools/sfx.py list [tag|word]            show sounds (filter by tag or word in name/desc/use)
  python3 tools/sfx.py sampler out.mp3 [tag]      one preview mp3: spoken-free, each sound + 0.6 s gap (order = list)
  python3 tools/sfx.py place in.mp4 out.mp4 name@sec[:dB] ...
        mix sounds onto a finished video, e.g. metal_pipe@3.2 sad_trumpet@7.5:-6  (default -4 dB under 0 dBFS peak;
        video stream is copied, audio re-encoded AAC 320k; original audio stays as it is)
  python3 tools/sfx.py add <url|file> <name> --tags a,b --use "..." [--start s --end s] [--desc "..."]
        download (YouTube via tools/yt.sh) or take a local file, cut, trim silence, normalize to -1 dBFS peak, add to catalog
In a builder config you can also mix the wav directly (adelay + amix), see .claude/skills/sfx/SKILL.md.
"""
import json, os, subprocess, sys, tempfile, argparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(ROOT, "media/sfx/catalog.json")


def load():
    return json.load(open(CAT))


def path_of(s):
    return os.path.join(ROOT, s.get("path", f"media/sfx/{s['name']}.wav"))


def find(cat, name):
    for s in cat["sounds"]:
        if s["name"] == name:
            return s
    sys.exit(f"unknown sound '{name}' - run: python3 tools/sfx.py list")


def match(s, q):
    q = q.lower()
    return not q or q in s["tags"] or q in s["name"] or q in s["desc"].lower() or q in s["use"].lower()


def cmd_list(q=""):
    for s in load()["sounds"]:
        if match(s, q):
            print(f"{s['name']:<24} {s['dur']:>5.2f}s  [{','.join(s['tags'])}]  {s['desc']}  -> {s['use']}")


def run(cmd):
    subprocess.run(cmd, check=True)


def cmd_sampler(out, q=""):
    sounds = [s for s in load()["sounds"] if match(s, q)]
    args, fl = [], []
    for i, s in enumerate(sounds):
        args += ["-i", path_of(s)]
        fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,apad=pad_dur=0.6[a{i}]")
    fl.append("".join(f"[a{i}]" for i in range(len(sounds))) + f"concat=n={len(sounds)}:v=0:a=1[o]")
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args, "-filter_complex", ";".join(fl), "-map", "[o]",
         "-b:a", "192k", out])
    t = 0.0
    for s in sounds:
        print(f"{int(t // 60)}:{t % 60:05.2f}  {s['name']}")
        t += s["dur"] + 0.6


def cmd_place(inp, out, specs):
    cat = load()
    args, fl, labels = ["-i", inp], [], []
    for i, sp in enumerate(specs, 1):
        name, _, rest = sp.partition("@")
        t, _, db = rest.partition(":")
        s = find(cat, name)
        args += ["-i", path_of(s)]
        ms = int(float(t) * 1000)
        fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={float(db or -4)}dB,"
                  f"adelay={ms}|{ms}[s{i}]")
        labels.append(f"[s{i}]")
    fl.append(f"[0:a]aresample=48000,aformat=channel_layouts=stereo[base]")
    fl.append("[base]" + "".join(labels) + f"amix=inputs={len(labels) + 1}:duration=first:normalize=0,"
              "alimiter=limit=0.95[o]")
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args, "-filter_complex", ";".join(fl),
         "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", out])
    print("ok ->", out)


def cmd_add(a):
    cat = load()
    if any(s["name"] == a.name for s in cat["sounds"]):
        sys.exit(f"'{a.name}' exists already")
    tmp = tempfile.mkdtemp(prefix="sfx_")
    src = a.src
    if src.startswith("http"):
        run([os.path.join(ROOT, "tools/yt.sh"), src, "-f", "ba", "-x", "--audio-format", "wav", "-q",
             "-o", os.path.join(tmp, "dl.%(ext)s")])
        src = os.path.join(tmp, "dl.wav")
    cut = []
    if a.start is not None:
        cut += ["-ss", str(a.start)]
    if a.end is not None:
        cut += ["-to", str(a.end)]
    raw = os.path.join(tmp, "raw.wav")
    trim = ("silenceremove=start_periods=1:start_threshold=-50dB,areverse,"
            "silenceremove=start_periods=1:start_threshold=-50dB,afade=t=in:d=0.01,areverse")
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *cut, "-i", src, "-af", trim, "-ar", "48000", "-ac", "2", raw])
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    peak = float(r.split("max_volume:")[1].split("dB")[0])
    dst = os.path.join(ROOT, f"media/sfx/{a.name}.wav")
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", raw, "-af", f"volume={-1 - peak}dB",
         "-c:a", "pcm_s16le", dst])
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dst]))
    cat["sounds"].append({"name": a.name, "desc": a.desc or a.name.replace("_", " "), "tags": a.tags.split(","),
                          "use": a.use, "source": a.src if a.src.startswith("http") else "owner upload", "dur": round(dur, 2)})
    json.dump(cat, open(CAT, "w"), indent=1, ensure_ascii=False)
    print(f"added {a.name} ({dur:.2f}s) -> media/sfx/{a.name}.wav")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    c = sys.argv[1]
    if c == "list":
        cmd_list(sys.argv[2] if len(sys.argv) > 2 else "")
    elif c == "sampler":
        cmd_sampler(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
    elif c == "place":
        cmd_place(sys.argv[2], sys.argv[3], sys.argv[4:])
    elif c == "add":
        p = argparse.ArgumentParser()
        p.add_argument("src"); p.add_argument("name"); p.add_argument("--tags", required=True)
        p.add_argument("--use", default=""); p.add_argument("--desc", default="")
        p.add_argument("--start", type=float); p.add_argument("--end", type=float)
        cmd_add(p.parse_args(sys.argv[2:]))
    else:
        sys.exit(__doc__)
