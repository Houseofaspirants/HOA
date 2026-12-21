#!/usr/bin/env python3
"""recruitment_inbox.py - collect recruitment notices sent to your private Telegram bot.

No server needed: Telegram keeps unread bot messages for 24 hours, and this script
pulls them (getUpdates) into inbox/recruitment/ when you run it.

Setup (once):
  1. In Telegram open @BotFather -> /newbot -> copy the token.
  2. Create the file .env.recruitment.local in the repo root (it is git-ignored):
        TELEGRAM_RECRUIT_BOT_TOKEN=123456:ABC...
        TELEGRAM_RECRUIT_CHAT_ID=          (fill in after step 4)
  3. Open your new bot in Telegram and press Start.
  4. python3 scripts/recruitment_inbox.py --whoami     -> prints your chat id; paste it above.

Daily use:
  python3 scripts/recruitment_inbox.py                 -> fetch new messages and PDFs
  python3 scripts/recruitment_inbox.py --list          -> show what is waiting
  python3 scripts/recruitment_inbox.py --done <id>...  -> mark items as processed
  python3 scripts/recruitment_inbox.py --reply "text"  -> send you a Telegram message

Only messages from TELEGRAM_RECRUIT_CHAT_ID are accepted; everything else is ignored.
The token is never printed.
"""
import argparse, json, os, re, sys, time, urllib.request, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV = ROOT / ".env.recruitment.local"
INBOX = ROOT / "inbox" / "recruitment"
STATE = INBOX / "state.json"
ITEMS = INBOX / "items.json"


def load_env():
    env = {}
    if ENV.exists():
        for line in ENV.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    for k in ("TELEGRAM_RECRUIT_BOT_TOKEN", "TELEGRAM_RECRUIT_CHAT_ID"):
        if os.environ.get(k):
            env[k] = os.environ[k]
    return env


def api(token, method, **params):
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = urllib.parse.urlencode(params).encode()
    with urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=60) as r:
        out = json.load(r)
    if not out.get("ok"):
        raise SystemExit(f"Telegram error: {out.get('description')}")
    return out["result"]


def jload(p, default):
    return json.loads(p.read_text()) if p.exists() else default


def jsave(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2))


def safe_name(s):
    s = re.sub(r"[^A-Za-z0-9._-]+", "-", s).strip("-")
    return s[:80] or "file"


def need(env):
    tok = env.get("TELEGRAM_RECRUIT_BOT_TOKEN")
    if not tok:
        raise SystemExit("Missing TELEGRAM_RECRUIT_BOT_TOKEN in .env.recruitment.local (see the top of this file).")
    return tok


def whoami(env):
    tok = need(env)
    seen = {}
    for u in api(tok, "getUpdates", timeout=0):
        m = u.get("message") or {}
        c = m.get("chat") or {}
        if c.get("id"):
            seen[c["id"]] = (c.get("first_name") or c.get("title") or "?")
    if not seen:
        print("No messages yet. Open your bot in Telegram, press Start, send 'hi', run this again.")
    for cid, name in seen.items():
        print(f"chat id {cid}  ({name})")


def fetch(env):
    tok = need(env)
    owner = env.get("TELEGRAM_RECRUIT_CHAT_ID")
    if not owner:
        raise SystemExit("Set TELEGRAM_RECRUIT_CHAT_ID first (run with --whoami).")
    state = jload(STATE, {"offset": 0})
    items = jload(ITEMS, [])
    ups = api(tok, "getUpdates", offset=state["offset"], timeout=0)
    added = 0
    for u in ups:
        state["offset"] = u["update_id"] + 1
        m = u.get("message") or u.get("channel_post")
        if not m or str(m.get("chat", {}).get("id")) != str(owner):
            continue
        text = m.get("text") or m.get("caption") or ""
        item = {"id": f"m{m['message_id']}", "date": m.get("date"), "text": text,
                "urls": re.findall(r"https?://\S+", text), "pdf": None, "status": "new"}
        doc = m.get("document")
        if doc and (doc.get("mime_type") == "application/pdf" or str(doc.get("file_name", "")).lower().endswith(".pdf")):
            if doc.get("file_size", 0) > 19 * 1024 * 1024:
                item["note"] = "PDF over 20 MB: Telegram bots cannot download it. Send a link instead."
            else:
                f = api(tok, "getFile", file_id=doc["file_id"])
                dest = INBOX / "pdfs" / f"{item['id']}-{safe_name(doc.get('file_name', 'notice.pdf'))}"
                dest.parent.mkdir(parents=True, exist_ok=True)
                urllib.request.urlretrieve(f"https://api.telegram.org/file/bot{tok}/{f['file_path']}", dest)
                item["pdf"] = str(dest.relative_to(ROOT))
        if text or item["pdf"]:
            items.append(item)
            added += 1
    jsave(STATE, state)
    jsave(ITEMS, items)
    print(f"{added} new item(s). Waiting in total: {sum(1 for i in items if i['status'] == 'new')}")


def show():
    for i in jload(ITEMS, []):
        if i["status"] == "new":
            print(json.dumps(i, ensure_ascii=False))


def done(ids, status="done"):
    items = jload(ITEMS, [])
    for i in items:
        if i["id"] in ids:
            i["status"] = status
    jsave(ITEMS, items)
    print("marked", ", ".join(ids), "as", status)


def reply(env, text):
    api(need(env), "sendMessage", chat_id=env["TELEGRAM_RECRUIT_CHAT_ID"], text=text, disable_web_page_preview="true")
    print("sent")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--whoami", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--done", nargs="+")
    ap.add_argument("--skip", nargs="+")
    ap.add_argument("--reply")
    a = ap.parse_args()
    env = load_env()
    if a.whoami: whoami(env)
    elif a.list: show()
    elif a.done: done(a.done)
    elif a.skip: done(a.skip, "skipped")
    elif a.reply: reply(env, a.reply)
    else: fetch(env)
