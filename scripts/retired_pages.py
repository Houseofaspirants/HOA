#!/usr/bin/env python3
"""retired_pages.py - the pages the owner removed stay removed, and their old
addresses keep answering.

config/site-pages.json -> `retired` maps each removed URL to the page that
replaces it. apply() (called by build_landing_pages.py, after every page is on
disk) writes one 301 per URL into vercel.json:

  * a URL whose page exists again (an empty MCQ category that got its first
    set) loses its 301, or the redirect would hide the page;
  * a category of data/index.json with no set, and a URL that was published
    once, answers with its subject page;
  * an older redirect that pointed at a removed page points straight at the
    final one, so no visitor is sent through two hops.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config" / "site-pages.json"
VERCEL = ROOT / "vercel.json"


def retired():
    """{old path: new path}, from the config."""
    out = {}
    for group in json.loads(CONFIG.read_text(encoding="utf-8")).get("retired", []):
        out.update(group["redirects"])
    return out


def has_page(path):
    rel = path.strip("/")
    return (ROOT / f"{rel}.html").is_file() or (ROOT / rel / "index.html").is_file()


def empty_categories():
    """{/category-<s>-<c>: /subject-<s>} for published categories with no set."""
    ledger = set((ROOT / "config" / "published-urls.txt")
                 .read_text(encoding="utf-8").splitlines())
    index = json.loads((ROOT / "data" / "index.json").read_text(encoding="utf-8"))
    out = {}
    for s in index.get("subjects", []):
        for c in s.get("categories", []):
            path = f"/category-{s['id']}-{c['id']}"
            if not c.get("topics") and path in ledger:
                out[path] = f"/subject-{s['id']}"
    return out


def apply():
    moves = {**empty_categories(), **retired()}
    moves = {a: b for a, b in moves.items() if not has_page(a)}
    ours = set(moves) | set(retired()) | set(empty_categories())
    cfg = json.loads(VERCEL.read_text(encoding="utf-8"))
    rows = []
    for r in cfg.get("redirects", []):
        if r.get("source") in ours and not r.get("has"):
            continue
        dest = str(r.get("destination", "")).split("#", 1)[0]
        if dest in moves:
            r = {**r, "destination": moves[dest]}
        rows.append(r)
    rows += [{"source": a, "destination": b, "statusCode": 301}
             for a, b in sorted(moves.items())]
    if rows != cfg.get("redirects", []):
        cfg["redirects"] = rows
        VERCEL.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n",
                          encoding="utf-8")
    print(f"  \u2714 retired pages: {len(moves)} old URL(s) -> 301 in vercel.json")
    return moves


if __name__ == "__main__":
    apply()
