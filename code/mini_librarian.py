#!/usr/bin/env python3
"""Mini-librarian, phase 1: script + log. Original code.
It does not import or run an external graph project. No network. Inputs are
read-only; writes happen only inside this folder (verified by real path).

EXPLICIT BRIDGE (mechanical definition, before coding):
Positives:
  1. Markdown link to a local file: [text](path/file.md)
  2. Wikilink: [[name]] or [[name|alias]]
  3. Backtick path ending in .md/.jsonl/.txt: `docs/note.md`
  4. Bare path docs/note.md or ~/docs/note.md
  5. Special type: a line with 'contradicts:' + wikilink/link -> contradiction
Negatives (never EXTRACTED):
  - http/https/mailto URLs, bare anchors (#...), images ![..](..)
  - Inside a fenced code block (```)
  - Lines marked example/hypothetical/do not use/do not look/vetoed/do not open
  - Prose mentions with no path or link, titles, loose dates
Mechanical resolution: an exact existing path = EXTRACTED; a name matching
several corpus files = AMBIGUOUS with ALL candidates; no match = incomplete
AMBIGUOUS, empty candidates. No ranking.
no_scene: no YYYY-MM-DD date on the line or within +-2 lines.
The date is scene metadata, never weight or ordering.
"""
import hashlib, json, os, re, sys
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
HOME = Path.home()
# Private files/folders that are never opened. Configure per deployment.
FORBIDDEN = [HOME / "private"]
PRIVATE_NAMES = {"identity.md", "private-memory.md", "profile.md"}
OPENINGS = []           # register of opened files (test 6)
FAILURES = []           # fails open: reported, not hidden
NEGATIVES = re.compile(
    r"\b(example|hypothetical|do not use|do not look|vetoed|do not open|"
    r"do not follow)\b", re.I)
DATE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")
MDLINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
WIKI = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]")
BACKTICK = re.compile(r"`([^`\s]+\.(?:md|jsonl|txt))`")
BARE = re.compile(r"(?<![\w/`])((?:~/)?[\w./-]+\.(?:md|jsonl|txt))")


def is_forbidden(p: Path) -> bool:
    rp = Path(os.path.realpath(p))
    return any(rp == q or q in rp.parents for q in FORBIDDEN)


def read_file(p: Path):
    """Read only if not forbidden; record the opening; fail open."""
    if is_forbidden(p):
        FAILURES.append({"case": "forbidden_path", "path": str(p),
                         "action": "not opened", "reports": "private core"})
        return None
    try:
        OPENINGS.append(str(p))
        return p.read_bytes()
    except OSError as e:
        FAILURES.append({"case": "unreadable", "path": str(p),
                         "action": "skipped", "reports": str(e)})
        return None


def safe_output(name: str) -> Path:
    target = BASE / name
    real = Path(os.path.realpath(target))
    if BASE not in real.parents and real != BASE:
        raise SystemExit(f"ABORT: output outside the allowed folder: {real}")
    if target.is_symlink():
        raise SystemExit(f"ABORT: output is a symlink: {target}")
    return target


def write_output(name: str, text: str):
    safe_output(name).write_text(text, encoding="utf-8")


def extract(path: Path, corpus_by_name: dict, search_root: Path):
    data = read_file(path)
    if data is None:
        return [], None
    st = path.stat()
    meta = {"path": str(path), "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data),
            "created": datetime.fromtimestamp(
                getattr(st, "st_birthtime", st.st_ctime), timezone.utc).isoformat(),
            "modified": datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat()}
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        FAILURES.append({"case": "broken_utf8_file", "path": str(path),
                         "action": "indexed empty", "reports": "invalid utf8"})
        return [], meta
    if not text.strip():
        FAILURES.append({"case": "empty_file", "path": str(path),
                         "action": "no bridges", "reports": "empty"})
        return [], meta
    lines = text.splitlines()
    bridges, in_code = [], False
    for i, line in enumerate(lines, 1):
        if "```" in line:
            in_code = not in_code
            continue
        if in_code or NEGATIVES.search(line):
            continue
        kind = "contradiction" if "contradicts:" in line.lower() else "reference"
        raws = ([m.group(1) for m in MDLINK.finditer(line)] +
                [m.group(1) for m in WIKI.finditer(line)] +
                [m.group(1) for m in BACKTICK.finditer(line)] +
                [m.group(1) for m in BARE.finditer(line)])
        window = "\n".join(lines[max(0, i - 3):i + 2])
        d = DATE.search(line) or DATE.search(window)
        for raw in dict.fromkeys(raws):
            dest, confidence, candidates = resolve(raw, path, corpus_by_name, search_root)
            if dest is None and confidence is None:
                continue  # mechanical negative: url/anchor/image
            bridges.append({
                "origin": str(path), "destination": dest, "type": kind,
                "confidence": confidence, "candidates": candidates,
                "incomplete": confidence == "AMBIGUOUS" and not candidates,
                "source": f"{path}:{i}", "scene_date": d.group(1) if d else None,
                "no_scene": d is None, "raw": raw})
    return bridges, meta


def resolve(raw, origin: Path, by_name: dict, root: Path):
    c = raw.strip().strip("<>")
    if re.match(r"(https?|mailto):", c) or c.startswith("#"):
        return None, None, []
    c = c.split("#")[0]
    if not c:
        return None, None, []
    if Path(c).name in PRIVATE_NAMES:
        FAILURES.append({"case": "forbidden_destination", "path": c,
                         "action": "not followed", "reports": "private_core"})
        return None, "AMBIGUOUS", []
    # Paths with .. that escape: never EXTRACTED, they get reported.
    path_candidates = []
    if c.startswith("~/"):
        path_candidates = [HOME / c[2:]]
    elif not c.startswith("/"):
        path_candidates = [origin.parent / c, root / c]

    for cand in path_candidates:
        real = Path(os.path.normpath(cand))
        if is_forbidden(real):
            FAILURES.append({"case": "forbidden_destination", "path": c,
                             "action": "not followed", "reports": "private_core"})
            return None, "AMBIGUOUS", []
        if real.is_file() and not real.is_symlink():
            return str(real), "EXTRACTED", []
    name = Path(c).name
    if not name.endswith((".md", ".jsonl", ".txt")):
        name += ".md"
    matches = sorted(by_name.get(name, []))
    if len(matches) == 1:
        return matches[0], "EXTRACTED", []
    if len(matches) > 1:
        return None, "AMBIGUOUS", matches
    return None, "AMBIGUOUS", []


def index_files(files, search_root: Path):
    by_name = {}
    for a in files:
        by_name.setdefault(Path(a).name, []).append(str(a))
    all_bridges, metas = [], []
    for a in sorted(str(x) for x in files):
        b, m = extract(Path(a), by_name, search_root)
        all_bridges += b
        if m:
            metas.append(m)
    # also_seen: same (origin, destination/raw, type) groups evidence; nothing
    # is deleted.
    grouped = {}
    for b in all_bridges:
        key = (b["origin"], b["destination"] or b["raw"], b["type"], b["confidence"])
        if key in grouped:
            grouped[key]["also_seen"].append(b["source"])
        else:
            q = dict(b)
            q["also_seen"] = [b["source"]]
            grouped[key] = q
    bridges = sorted(grouped.values(),
                     key=lambda x: (x["origin"], x["destination"] or x["raw"], x["type"]))
    return bridges, metas


def corpus_from_args(argv):
    """Corpus = files/paths passed on the CLI. No personal default paths."""
    files = []
    for a in argv:
        p = Path(a).expanduser()
        if p.is_dir():
            files += sorted(p.rglob("*.md")) + sorted(p.rglob("*.jsonl"))
        elif p.is_file():
            files.append(p)
    return files


def summarize(bridges, metas):
    return {"files_read": len(metas), "bridges": len(bridges),
            "EXTRACTED": sum(b["confidence"] == "EXTRACTED" for b in bridges),
            "AMBIGUOUS": sum(b["confidence"] == "AMBIGUOUS" for b in bridges),
            "ambiguous_with_candidates": sum(bool(b["candidates"]) for b in bridges),
            "no_scene": sum(b["no_scene"] for b in bridges),
            "contradictions": sum(b["type"] == "contradiction" for b in bridges),
            "failures": FAILURES}


def log_append(entry: dict):
    """Append-only with a hash chain. Fixed schema."""
    path = safe_output("log.jsonl")
    prev = "GENESIS"
    if path.exists() and path.stat().st_size:
        last = path.read_text(encoding="utf-8").strip().splitlines()[-1]
        prev = json.loads(last)["hash"]
    base = {"date": datetime.now(timezone.utc).isoformat(),
            "reason": "", "target_epoch": None, "difficulty": None,
            "visible_cutoff": None, "observed_compactions": None,
            "bridges_by_confidence": {}, "no_scene": 0, "ambiguous": 0,
            "contributed_new_bridge": None, "hit_or_miss": None,
            "approx_cost_tokens": None, "accumulated_no_scene": 0,
            "citations": [], "prev": prev}
    base.update(entry)
    base["hash"] = hashlib.sha256(
        json.dumps(base, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(base, ensure_ascii=False) + "\n")
    return base


if __name__ == "__main__":
    files = corpus_from_args(sys.argv[1:])
    if not files:
        raise SystemExit("Usage: mini_librarian.py <file-or-folder> [...]")
    root = Path(os.path.commonpath([str(a.resolve()) for a in files]))
    bridges, metas = index_files(files, root)
    index = {"generated": datetime.now(timezone.utc).isoformat(),
             "summary": summarize(bridges, metas), "sources": metas,
             "bridges": bridges, "openings": OPENINGS}
    write_output("bridge-index.json",
                 json.dumps(index, ensure_ascii=False, indent=1))
    print(json.dumps(index["summary"], ensure_ascii=False, indent=1))
