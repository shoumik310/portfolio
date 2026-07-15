#!/usr/bin/env python3
"""Static portfolio build script.

Scans content/{projects,certifications,experience,education}/*.md, parses simple
frontmatter, and writes content/manifest.json. Stdlib only.

Exit non-zero only on unreadable file I/O; malformed frontmatter is warned about
but never fatal.
"""

import datetime
import json
import os
import sys

COLLECTIONS = ["projects", "certifications", "experience", "education"]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")


def strip_quotes(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def parse_frontmatter(text):
    """Return (meta dict, body str). Lenient: never raises on bad input."""
    meta = {}
    body = text
    lines = text.split("\n")
    # Find opening --- (allowing a leading BOM / blank lines)
    idx = 0
    while idx < len(lines) and lines[idx].strip() == "":
        idx += 1
    if idx < len(lines) and lines[idx].strip() == "---":
        # Find closing ---
        close = None
        for j in range(idx + 1, len(lines)):
            if lines[j].strip() == "---":
                close = j
                break
        if close is not None:
            for line in lines[idx + 1:close]:
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                if ":" not in line:
                    continue
                key, _, val = line.partition(":")
                key = key.strip()
                if not key:
                    continue
                meta[key] = strip_quotes(val)
            body = "\n".join(lines[close + 1:])
    return meta, body.strip("\n")


def first_summary_line(body):
    for raw in body.split("\n"):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#"):
            continue
        if line.startswith(("-", "*", ">")):
            line = line.lstrip("-*> ").strip()
        if not line:
            continue
        return line
    return ""


def truncate_words(text, limit=180):
    text = text.strip()
    if len(text) <= limit:
        return text
    cut = text[:limit]
    if " " in cut:
        cut = cut[:cut.rfind(" ")]
    return cut.rstrip() + "…"


def is_draft(meta):
    return str(meta.get("draft", "")).strip().lower() == "true"


def load_item(path):
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    meta, body = parse_frontmatter(text)
    item = dict(meta)
    item["id"] = os.path.splitext(os.path.basename(path))[0]
    item["body"] = body
    if "summary" not in item or not str(item.get("summary", "")).strip():
        item["summary"] = truncate_words(first_summary_line(body))
    else:
        item["summary"] = str(item["summary"]).strip()
    return item


def date_key(item):
    return str(item.get("date", "")) or ""


def end_key(item):
    end = str(item.get("end", "")).strip()
    if end == "" or end.lower() == "present":
        return "9999"
    return end


def build():
    manifest = {
        "generated": datetime.datetime.now(datetime.timezone.utc)
        .replace(microsecond=0)
        .isoformat()
    }
    counts = {}
    for name in COLLECTIONS:
        folder = os.path.join(CONTENT, name)
        items = []
        if os.path.isdir(folder):
            for fname in sorted(os.listdir(folder)):
                if not fname.endswith(".md"):
                    continue
                path = os.path.join(folder, fname)
                try:
                    item = load_item(path)
                except OSError as exc:
                    sys.stderr.write("ERROR reading %s: %s\n" % (path, exc))
                    raise
                except Exception as exc:  # malformed content, not I/O
                    sys.stderr.write("WARN could not fully parse %s: %s\n" % (path, exc))
                    continue
                if is_draft(item):
                    continue
                items.append(item)
        if name in ("projects", "certifications"):
            items.sort(key=date_key, reverse=True)
        else:
            items.sort(key=end_key, reverse=True)
        manifest[name] = items
        counts[name] = len(items)

    out = os.path.join(CONTENT, "manifest.json")
    # Keep the previous timestamp when content is unchanged, so re-runs (and
    # the CI job) don't produce a diff for the timestamp alone.
    try:
        with open(out, "r", encoding="utf-8") as fh:
            previous = json.load(fh)
        if all(previous.get(name) == manifest[name] for name in COLLECTIONS):
            manifest["generated"] = previous.get("generated", manifest["generated"])
    except (OSError, ValueError):
        pass
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    print(
        "Built manifest: projects=%d certifications=%d experience=%d education=%d"
        % (
            counts["projects"],
            counts["certifications"],
            counts["experience"],
            counts["education"],
        )
    )


if __name__ == "__main__":
    build()
