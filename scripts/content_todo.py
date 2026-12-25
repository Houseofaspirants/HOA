#!/usr/bin/env python3
"""content_todo.py | House of Aspirants - what is uploaded but not finished?

    python3 scripts/content_todo.py          # what is left, by section
    python3 scripts/content_todo.py --all    # also the study notes that are good but not complete

A dropped file publishes by itself. This lists what still needs a person or
Claude, by "Finishing every upload" in CLAUDE.md:

    current affairs   an issue whose page is still the machine-made summary,
                      or that has only one language
    MCQs              a set with a question that has no explanation, or with
                      only one language; a category with no writing of its own
    study notes       weak pages (scripts/chapter_page_check.py)

It only reports: it never changes a file and never stops a publish.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# The opening line pdf_to_page.py writes on an issue it summarised by itself.
MACHINE = re.compile(r"summary of the \d+ key news items|ਅੰਕ ਦੀਆਂ \d+ ਮੁੱਖ ਖ਼ਬਰਾਂ ਦਾ ਛੋਟਾ ਸਾਰ")


def current_affairs():
    out, base = [], ROOT / "content" / "current-affairs"
    for pdf in sorted(base.rglob("*.pdf")):
        name = pdf.relative_to(base).as_posix()
        page = pdf.with_name(pdf.stem + ".page.md")
        md = page.read_text(encoding="utf-8") if page.exists() else ""
        if not md or MACHINE.search(md):
            out.append(f"{name}: page not written by the rule")
        lang, _, rest = name.partition("/")
        twin = {"english": "punjabi", "punjabi": "english"}.get(lang)
        if twin and not any((base / twin / Path(rest).parent).glob("*.pdf")):
            out.append(f"{name}: no {twin} issue")
    return out


def questions(path):
    data = json.loads((ROOT / path).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = data.get("questions") or data.get("mcqs") or data.get("quiz") or []
    return data


def blocks(folder, subject):
    path = ROOT / "config" / folder / f"{subject}.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    return set(re.findall(r"^=== (\S+)", text, re.M))


def mcqs():
    out = []
    for s in json.loads((ROOT / "data" / "index.json").read_text(encoding="utf-8"))["subjects"]:
        used = {"en": set(), "pa": set()}
        for t in s["topics"]:
            if t.get("empty"):
                continue
            for lang, path in t["variants"].items():
                if t.get("category") and lang in used:
                    used[lang].add(t["category"])
                bare = sum(not str(q.get("explanation") or "").strip() for q in questions(path))
                if bare:
                    out.append(f"{path}: {bare} question(s) without an explanation")
            missing = {"en", "pa"} - set(t["variants"])
            # The English and Punjabi subjects are taught in their own language.
            if missing and s["id"] not in ("english", "punjabi"):
                out.append(f"{s['id']}/{t['id']}: no {'/'.join(sorted(missing))} version")
        for lang, folder in (("en", "category-copy"), ("pa", "category-copy-pa")):
            for cid in sorted(used[lang] - blocks(folder, s["id"])):
                out.append(f"{s['id']}/{cid}: no writing in config/{folder}/{s['id']}.md")
    return out


def study():
    args = ["--todo"] if "--all" in sys.argv else []
    run = subprocess.run([sys.executable, str(ROOT / "scripts" / "chapter_page_check.py"), *args],
                         capture_output=True, text=True)
    return [line.strip() for line in run.stdout.splitlines() if line.startswith("  ")]


def main():
    for title, rows in (("Current affairs", current_affairs()), ("MCQs", mcqs()),
                        ("Study notes", study())):
        print(f"{title}: {len(rows) or 'nothing'} to finish")
        for row in rows:
            print(f"  {row}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
