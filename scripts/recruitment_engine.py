"""recruitment_engine.py - the recruitment pages (content/recruitment/).

    content/recruitment/<slug>.md       English page: the facts (front matter)
                                        + our own explanation (body)
    content/recruitment/<slug>.pa.md    Punjabi page: own title, description
                                        and body; the facts are inherited from
                                        the English file, so the two languages
                                        can never state different numbers
    assets/pdfs/recruitment/<slug>.pdf  the official notification (R2)

scripts/build_content.py loads the files like every other collection and calls
this module for what is specific to a recruitment:

    inherit_facts()     Punjabi page <- facts of the English page
    validate()          the fact fields (levels, sectors, dates, URLs)
    front()             at-a-glance table, key dates, official buttons
    sections()          vacancies, fee, age + calculator, selection,
                        notification, downloads
    job_posting()       JobPosting JSON-LD
    directory()         the recruitment.html list with its filters

Nothing here depends on today's date: open / closed / days left are worked
out in the browser by assets/js/recruitment.js from the ISO dates written into
the page, so a rebuild on another day produces the same bytes (ci.sh drift).

Every number on a page comes from the front matter, which is copied from the
official notification. A field that is not filled in renders nothing.
"""
from __future__ import annotations

import html as _html
import json
import re

LEVELS = {"central": ("Central Govt", "ਕੇਂਦਰ ਸਰਕਾਰ"),
          "punjab": ("Punjab", "ਪੰਜਾਬ"),
          "other-state": ("Other states", "ਹੋਰ ਰਾਜ")}

SECTORS = {
    "ssc": ("SSC", "SSC"), "upsc": ("UPSC", "UPSC"),
    "railway": ("Railway", "ਰੇਲਵੇ"), "banking": ("Banking", "ਬੈਂਕ"),
    "defence": ("Defence", "ਰੱਖਿਆ"), "police": ("Police", "ਪੁਲਿਸ"),
    "teaching": ("Teaching", "ਅਧਿਆਪਨ"), "clerk": ("Clerk", "ਕਲਰਕ"),
    "engineering": ("Engineering", "ਇੰਜੀਨੀਅਰਿੰਗ"),
    "medical": ("Medical", "ਮੈਡੀਕਲ"), "apprentice": ("Apprentice", "ਅਪ੍ਰੈਂਟਿਸ"),
    "court": ("Court", "ਅਦਾਲਤ"), "psu": ("PSU", "PSU"),
    "other": ("Other", "ਹੋਰ"),
}

QUAL_LEVELS = {
    "8th": ("8th pass", "8ਵੀਂ ਪਾਸ"), "10th": ("10th pass", "10ਵੀਂ ਪਾਸ"),
    "12th": ("12th pass", "12ਵੀਂ ਪਾਸ"), "iti": ("ITI", "ITI"),
    "diploma": ("Diploma", "ਡਿਪਲੋਮਾ"), "graduate": ("Graduate", "ਗ੍ਰੈਜੂਏਟ"),
    "postgraduate": ("Post graduate", "ਪੋਸਟ ਗ੍ਰੈਜੂਏਟ"),
    "engineering": ("Engineering degree", "ਇੰਜੀਨੀਅਰਿੰਗ ਡਿਗਰੀ"),
    "medical": ("Medical degree", "ਮੈਡੀਕਲ ਡਿਗਰੀ"),
}

# `key:` on a date row tells the page which date drives the status.
DATE_KEYS = ("open", "last", "fee_last", "correction", "exam", "admit",
             "result", "interview", "other")

# Category columns of the vacancy table, in this order when present.
CAT_LABELS = {
    "ur": ("UR", "UR"), "gen": ("General", "ਜਨਰਲ"), "ews": ("EWS", "EWS"),
    "obc": ("OBC", "OBC"), "bc": ("BC", "BC"), "sc": ("SC", "SC"),
    "st": ("ST", "ST"), "esm": ("Ex-servicemen", "ਸਾਬਕਾ ਫੌਜੀ"),
    "pwd": ("PwBD", "PwBD"), "sports": ("Sports", "ਖਿਡਾਰੀ"),
    "ff": ("Freedom fighter", "ਸੁਤੰਤਰਤਾ ਸੈਨਾਨੀ"),
}

# What a later notice of the board can be (front matter `updates:`). The
# English label, the Punjabi label and the short card badge.
UPDATE_TYPES = {
    "admit-card": ("Admit card", "ਐਡਮਿਟ ਕਾਰਡ"),
    "answer-key": ("Answer key", "ਆਂਸਰ ਕੀ"),
    "result": ("Result", "ਨਤੀਜਾ"),
    "exam-date": ("Exam date", "ਪ੍ਰੀਖਿਆ ਦੀ ਤਾਰੀਖ"),
    "date-extended": ("Last date extended", "ਆਖਰੀ ਤਾਰੀਖ ਵਧੀ"),
    "corrigendum": ("Corrigendum", "ਸੋਧ (Corrigendum)"),
    "merit-list": ("Merit list", "ਮੈਰਿਟ ਸੂਚੀ"),
    "interview": ("Interview / skill test", "ਇੰਟਰਵਿਊ / ਸਕਿੱਲ ਟੈਸਟ"),
    "document-verification": ("Document verification", "ਦਸਤਾਵੇਜ਼ਾਂ ਦੀ ਜਾਂਚ"),
    "notice": ("Notice", "ਨੋਟਿਸ"),
}
# The groups the hub's update list can be narrowed to.
UPDATE_GROUPS = (("admit-card", ("admit-card",)),
                 ("answer-key", ("answer-key",)),
                 ("result", ("result", "merit-list")),
                 ("other", ("exam-date", "date-extended", "corrigendum",
                            "interview", "document-verification", "notice")))

# One folder per level on the hub: recruitment/<folder>/ (owner's request,
# 22 Dec 2026). Each carries its own guidance, written for that level.
FOLDERS = {
    "central": {
        "path": "recruitment/central", "name": "Central Government Jobs",
        "name_pa": "ਕੇਂਦਰ ਸਰਕਾਰ ਦੀਆਂ ਨੌਕਰੀਆਂ", "icon": "\U0001f3db\ufe0f",
        "title": "Central Government Jobs 2026-27: Open Recruitments",
        "description": ("Central government jobs open to Punjab candidates: "
                        "banks, central universities, defence schools and PSUs, "
                        "each with vacancies, fee, age and dates from the notice."),
        "lead": ("Recruitments by central ministries, central universities, public "
                 "sector banks, defence-run schools and central PSUs. Any Indian "
                 "citizen can apply, wherever they live."),
        "points": [
            ("Open to the whole country",
             "Your state does not matter for eligibility. Competition is national, "
             "so the cut-off is set by candidates from every state, not just Punjab."),
            ("Your reservation needs the central certificate",
             "OBC reservation here needs a non-creamy-layer certificate in the "
             "Government of India format, issued for central posts. A Punjab BC "
             "certificate is a different document; check which one the notice asks "
             "for before you apply in a reserved category."),
            ("Exam language",
             "Most central papers are set in English and Hindi. Some boards add "
             "regional languages, and each notice says which ones it allows."),
            ("Postings can be anywhere",
             "Many central posts can be transferred across India. Read the posting "
             "clause in the notice before you accept an offer."),
        ],
    },
    "punjab": {
        "path": "recruitment/punjab", "name": "Punjab Government Jobs",
        "name_pa": "ਪੰਜਾਬ ਸਰਕਾਰ ਦੀਆਂ ਨੌਕਰੀਆਂ", "icon": "\U0001f33e",
        "title": "Punjab Government Jobs 2026-27: Open Recruitments",
        "description": ("Punjab government jobs and apprenticeships: PSPCL, PSTCL, "
                        "district courts and state boards, each with vacancies, "
                        "fee, age and dates from the official notice."),
        "lead": ("Recruitments by Punjab departments, boards and corporations, the "
                 "district courts of Punjab and the state's recruiting boards."),
        "points": [
            ("Punjabi up to Matric",
             "Most Punjab government posts ask for Punjabi passed at Matric level or "
             "an equivalent test. Keep that certificate ready with your degree."),
            ("Reserved seats are for Punjab residents",
             "SC, BC, ex-servicemen, sports and freedom-fighter seats in Punjab "
             "recruitments go to residents of Punjab. A candidate from another "
             "state who is allowed to apply competes for the general seats."),
            ("The Punjabi qualifying paper",
             "PSSSB recruitments start with a qualifying Punjabi paper. Its pattern "
             "and past questions are on our Punjabi qualifying paper page.",
             "pyq/psssb-punjabi-qualifying-paper/", "PSSSB Punjabi qualifying paper"),
            ("Read the domicile clause",
             "Some Punjab notices, such as the PSPCL and PSTCL apprenticeships, are "
             "open only to Punjab domicile holders. Each page here says so when the "
             "notice does."),
        ],
    },
    "other-state": {
        "path": "recruitment/other-states", "name": "Other States Government Jobs",
        "name_pa": "ਹੋਰ ਰਾਜਾਂ ਦੀਆਂ ਸਰਕਾਰੀ ਨੌਕਰੀਆਂ", "icon": "\U0001f5fa\ufe0f",
        "title": "Other States Government Jobs 2026-27: Open Recruitments",
        "description": ("Government jobs in Haryana, Himachal, Chandigarh and other "
                        "states that Punjab candidates can apply for, with vacancies, "
                        "fee, age and dates from each notice."),
        "lead": ("Recruitments by other states and union territories that a Punjab "
                 "candidate can apply for."),
        "points": [
            ("Check who may apply",
             "Many states open their posts to everyone but keep reserved seats for "
             "their own residents. Some ask for a local language or a state "
             "domicile. Each page here quotes what the notice says."),
            ("Your category may not carry over",
             "Reservation from your home state does not apply in another state. "
             "Unless the notice says otherwise, plan to compete for the general seats."),
            ("A different syllabus",
             "State papers ask about that state's history, geography and economy. "
             "Our Punjab GK will not cover it; prepare that part from the state's own "
             "board books."),
        ],
    },
}

# Front-matter keys this module reads. The Punjabi page inherits every one it
# does not set itself.
FACT_KEYS = ("organisation", "official_source", "official_url", "apply_url",
             "advt_no", "level", "state", "sector", "post", "vacancies",
             "qualification", "qual_level", "age_min", "age_max", "age_on",
             "age_relax", "posts", "fees", "dates", "selection", "pay",
             "apply_mode", "pdf", "pdfs", "exam", "eligibility", "syllabus",
             "previous_papers", "expected_questions", "age_note", "updates",
             # Punjabi wording of the free-text facts (numbers stay shared)
             "post_pa", "qualification_pa", "pay_pa", "apply_mode_pa",
             "organisation_pa", "selection_pa", "age_note_pa")

OPTIONAL = [k for k in FACT_KEYS] + ["updated", "tags", "subjects"]

UI = {
    "en": {
        "glance": "At a glance", "glance_eb": "From the official notification",
        "org": "Recruiting body", "advt": "Advertisement no.",
        "post": "Post", "vac": "Total vacancies", "qual": "Qualification",
        "age": "Age limit", "fee": "Application fee", "pay": "Pay / stipend",
        "last": "Last date", "mode": "How to apply", "level": "Level",
        "status": "Status", "days": "days left",
        "dates": "Important dates", "event": "Event", "date": "Date",
        "vacancies": "Vacancies by category", "total": "Total",
        "post_col": "Post", "fees": "Application fee", "cat": "Category",
        "amount": "Fee", "age_h": "Age limit and relaxation",
        "age_on": "Age counted on", "min": "Minimum", "max": "Maximum",
        "relax": "Upper age limit by category", "upto": "up to",
        "years": "years", "plus": "extra years",
        "calc": "Check your age for this recruitment",
        "dob": "Your date of birth", "your_cat": "Your category",
        "general": "General / Unreserved", "check": "Check",
        "selection": "Selection process", "notif": "Official notification",
        "official": "Official website", "apply": "Apply online (official)",
        "download": "Download the official notification (PDF)",
        "downloads": "Download", "downloads_eb": "The source of this page",
        "notif_note": ("Every number on this page is copied from the "
                       "notification of {src}. If the board issues a "
                       "corrigendum, the board's notice wins - check its "
                       "website before you pay the fee."),
        "guide": "Exam guide: syllabus and preparation",
        "not_stated": "Not stated in the notification",
        "eb": "Recruitment details", "ad": "Advertisement",
        "open": "Open", "upcoming": "Opens soon", "closed": "Closed",
        "updates": "Latest updates", "updates_eb": "From the board, newest first",
        "upd_link": "Official notice", "upd_pdf": "Download (PDF)",
        "syl": "Syllabus and exam pattern", "syl_eb": "From the official notification",
        "syl_part": "Paper / section", "syl_q": "Questions", "syl_m": "Marks",
        "syl_t": "Time", "syl_c": "What it covers",
    },
    "pa": {
        "glance": "ਇੱਕ ਨਜ਼ਰ ਵਿੱਚ", "glance_eb": "ਸਰਕਾਰੀ ਨੋਟੀਫਿਕੇਸ਼ਨ ਤੋਂ",
        "org": "ਭਰਤੀ ਕਰਨ ਵਾਲੀ ਸੰਸਥਾ", "advt": "ਇਸ਼ਤਿਹਾਰ ਨੰਬਰ",
        "post": "ਅਸਾਮੀ", "vac": "ਕੁੱਲ ਅਸਾਮੀਆਂ", "qual": "ਯੋਗਤਾ",
        "age": "ਉਮਰ ਹੱਦ", "fee": "ਅਰਜ਼ੀ ਫੀਸ", "pay": "ਤਨਖਾਹ / ਵਜ਼ੀਫਾ",
        "last": "ਆਖਰੀ ਤਾਰੀਖ", "mode": "ਅਪਲਾਈ ਕਿਵੇਂ ਕਰੀਏ", "level": "ਪੱਧਰ",
        "status": "ਸਥਿਤੀ", "days": "ਦਿਨ ਬਾਕੀ",
        "dates": "ਜ਼ਰੂਰੀ ਤਾਰੀਖਾਂ", "event": "ਕੰਮ", "date": "ਤਾਰੀਖ",
        "vacancies": "ਵਰਗ ਮੁਤਾਬਕ ਅਸਾਮੀਆਂ", "total": "ਕੁੱਲ",
        "post_col": "ਅਸਾਮੀ", "fees": "ਅਰਜ਼ੀ ਫੀਸ", "cat": "ਵਰਗ",
        "amount": "ਫੀਸ", "age_h": "ਉਮਰ ਹੱਦ ਅਤੇ ਛੋਟ",
        "age_on": "ਉਮਰ ਇਸ ਤਾਰੀਖ ਨੂੰ ਗਿਣੀ ਜਾਵੇਗੀ", "min": "ਘੱਟੋ-ਘੱਟ",
        "max": "ਵੱਧ ਤੋਂ ਵੱਧ", "relax": "ਵਰਗ ਮੁਤਾਬਕ ਵੱਧ ਤੋਂ ਵੱਧ ਉਮਰ",
        "upto": "ਤੱਕ", "years": "ਸਾਲ", "plus": "ਸਾਲ ਵਾਧੂ",
        "calc": "ਇਸ ਭਰਤੀ ਲਈ ਆਪਣੀ ਉਮਰ ਜਾਂਚੋ",
        "dob": "ਤੁਹਾਡੀ ਜਨਮ ਤਾਰੀਖ", "your_cat": "ਤੁਹਾਡਾ ਵਰਗ",
        "general": "ਜਨਰਲ / ਅਣਰਾਖਵਾਂ", "check": "ਜਾਂਚੋ",
        "selection": "ਚੋਣ ਪ੍ਰਕਿਰਿਆ", "notif": "ਸਰਕਾਰੀ ਨੋਟੀਫਿਕੇਸ਼ਨ",
        "official": "ਸਰਕਾਰੀ ਵੈਬਸਾਈਟ", "apply": "ਆਨਲਾਈਨ ਅਪਲਾਈ (ਸਰਕਾਰੀ)",
        "download": "ਸਰਕਾਰੀ ਨੋਟੀਫਿਕੇਸ਼ਨ ਡਾਊਨਲੋਡ ਕਰੋ (PDF)",
        "downloads": "ਡਾਊਨਲੋਡ", "downloads_eb": "ਇਸ ਪੇਜ ਦਾ ਸਰੋਤ",
        "notif_note": ("ਇਸ ਪੇਜ ਦਾ ਹਰ ਅੰਕੜਾ {src} ਦੇ ਨੋਟੀਫਿਕੇਸ਼ਨ ਤੋਂ ਲਿਆ "
                       "ਗਿਆ ਹੈ। ਜੇ ਬੋਰਡ ਕੋਈ ਸੋਧ (corrigendum) ਜਾਰੀ ਕਰੇ ਤਾਂ ਬੋਰਡ "
                       "ਦੀ ਗੱਲ ਮੰਨੋ - ਫੀਸ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਸ ਦੀ ਵੈਬਸਾਈਟ ਜ਼ਰੂਰ "
                       "ਦੇਖੋ।"),
        "guide": "ਪ੍ਰੀਖਿਆ ਗਾਈਡ: ਸਿਲੇਬਸ ਅਤੇ ਤਿਆਰੀ",
        "not_stated": "ਨੋਟੀਫਿਕੇਸ਼ਨ ਵਿੱਚ ਨਹੀਂ ਦੱਸੀ",
        "eb": "ਭਰਤੀ ਦੇ ਵੇਰਵੇ", "ad": "ਇਸ਼ਤਿਹਾਰ",
        "open": "ਖੁੱਲ੍ਹੀ ਹੈ", "upcoming": "ਜਲਦੀ ਖੁੱਲ੍ਹੇਗੀ", "closed": "ਬੰਦ",
        "updates": "ਨਵੀਆਂ ਅਪਡੇਟਾਂ", "updates_eb": "ਬੋਰਡ ਵੱਲੋਂ, ਨਵੀਂ ਸਭ ਤੋਂ ਪਹਿਲਾਂ",
        "upd_link": "ਸਰਕਾਰੀ ਨੋਟਿਸ", "upd_pdf": "ਡਾਊਨਲੋਡ ਕਰੋ (PDF)",
        "syl": "ਸਿਲੇਬਸ ਅਤੇ ਪ੍ਰੀਖਿਆ ਦਾ ਢਾਂਚਾ", "syl_eb": "ਸਰਕਾਰੀ ਨੋਟੀਫਿਕੇਸ਼ਨ ਤੋਂ",
        "syl_part": "ਪੇਪਰ / ਭਾਗ", "syl_q": "ਸਵਾਲ", "syl_m": "ਅੰਕ",
        "syl_t": "ਸਮਾਂ", "syl_c": "ਕੀ ਪੁੱਛਿਆ ਜਾਵੇਗਾ",
    },
}

PA_MONTHS = ("ਜਨਵਰੀ ਫਰਵਰੀ ਮਾਰਚ ਅਪ੍ਰੈਲ ਮਈ ਜੂਨ ਜੁਲਾਈ ਅਗਸਤ ਸਤੰਬਰ ਅਕਤੂਬਰ "
             "ਨਵੰਬਰ ਦਸੰਬਰ").split()
EN_MONTHS = ("January February March April May June July August September "
             "October November December").split()

# Set by build_content.py: md_inline, official_url_ok, hosted_pdf, root.
HOOKS: dict = {}

ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def esc(s):
    return _html.escape(str(s), quote=True)


def _inline(s):
    f = HOOKS.get("md_inline")
    return f(str(s)) if f else esc(s)


def _list(v):
    if v in (None, "", []):
        return []
    return v if isinstance(v, list) else [v]


def lang_of(record):
    return "pa" if record.get("lang") == "pa" else "en"


def fmt(iso, lang):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})$", str(iso or ""))
    if not m:
        return str(iso or "")
    months = PA_MONTHS if lang == "pa" else EN_MONTHS
    return f"{int(m.group(3))} {months[int(m.group(2)) - 1]} {m.group(1)}"


def _num(n, lang="en"):
    try:
        return f"{int(n):,}"
    except (TypeError, ValueError):
        return str(n)


# ---------------------------------------------------------------------------
# loading
# ---------------------------------------------------------------------------

def inherit_facts(meta, en_meta):
    """Punjabi page: every fact key it does not set comes from the English
    page, so both languages always show the same numbers."""
    for k in FACT_KEYS:
        if meta.get(k) in (None, "", []) and en_meta.get(k) not in (None, "", []):
            meta[k] = en_meta[k]
    return meta


def date_rows(meta):
    rows = []
    for d in _list(meta.get("dates")):
        if isinstance(d, dict):
            rows.append({"event": str(d.get("event", "")),
                         "event_pa": str(d.get("event_pa", "") or ""),
                         "date": str(d.get("date", "")),
                         "key": str(d.get("key", "") or "")})
        else:                                 # old style: one string per row
            rows.append({"event": str(d), "event_pa": "", "date": "", "key": ""})
    return rows


def key_date(meta, key):
    for r in date_rows(meta):
        if r["key"] == key and ISO.match(r["date"]):
            return r["date"]
    return ""


def validate(meta, where, err):
    """Fact fields. `err` is build_content's error collector."""
    lvl = meta.get("level")
    if lvl is not None and str(lvl) not in LEVELS:
        err(f"{where}: level must be one of {', '.join(LEVELS)} (got {lvl!r})")
    sec = meta.get("sector")
    if sec is not None and str(sec) not in SECTORS:
        err(f"{where}: sector must be one of {', '.join(SECTORS)} (got {sec!r})")
    for q in _list(meta.get("qual_level")):
        if str(q) not in QUAL_LEVELS:
            err(f"{where}: qual_level must be from {', '.join(QUAL_LEVELS)} "
                f"(got {q!r})")
    ok = HOOKS.get("official_url_ok")
    for key in ("apply_url",):
        if meta.get(key) and ok and not ok(str(meta[key])):
            err(f"{where}: {key} must be on the recruiting body's own website "
                f"(got {meta[key]!r}); add the host to OFFICIAL_HOSTS only "
                f"after checking it belongs to that body")
    seen_keys = set()
    for r in date_rows(meta):
        if r["date"] and not ISO.match(r["date"]):
            err(f"{where}: date {r['date']!r} ({r['event']}) must be YYYY-MM-DD")
        if r["key"]:
            if r["key"] not in DATE_KEYS:
                err(f"{where}: date key must be one of {', '.join(DATE_KEYS)} "
                    f"(got {r['key']!r})")
            if r["key"] != "other" and r["key"] in seen_keys:
                err(f"{where}: date key {r['key']!r} used twice")
            seen_keys.add(r["key"])
    # An advance intimation has no last date yet: allowed only while the form
    # is still to open (`key: open` later than the page's own date).
    seen_on = str(meta.get("updated") or meta.get("published") or "")
    if meta.get("dates") and meta.get("level") and not key_date(meta, "last") \
            and not key_date(meta, "open") > seen_on:
        err(f"{where}: one date row needs `key: last` (the last date to apply)")
    if meta.get("age_on") and not ISO.match(str(meta["age_on"])):
        err(f"{where}: age_on must be YYYY-MM-DD")
    for k in ("age_min", "age_max", "vacancies"):
        v = meta.get(k)
        if v not in (None, "") and not str(v).isdigit():
            err(f"{where}: {k} must be a whole number (got {v!r})")
    for row in _list(meta.get("age_relax")):
        if not isinstance(row, dict) or not row.get("category") or not (
                str(row.get("upper", "")).isdigit()
                or str(row.get("years", "")).isdigit()):
            err(f"{where}: every age_relax row needs `category` and a whole "
                f"`upper` (max age) or `years` (extra years)")
    for row in _list(meta.get("posts")):
        if not isinstance(row, dict) or not row.get("name"):
            err(f"{where}: every posts row needs `name`")
    for i, upd in enumerate(_list(meta.get("updates")), 1):
        tag = f"{where}: updates #{i}"
        if not isinstance(upd, dict):
            err(f"{tag} must be a mapping (date, type, title)")
            continue
        if not ISO.match(str(upd.get("date", ""))):
            err(f"{tag}: date must be YYYY-MM-DD")
        if str(upd.get("type", "")) not in UPDATE_TYPES:
            err(f"{tag}: type must be one of {', '.join(UPDATE_TYPES)}")
        if not upd.get("title"):
            err(f"{tag}: needs a title")
        if upd.get("link") and ok and not ok(str(upd["link"])):
            err(f"{tag}: link must be on the recruiting body's own website "
                f"(got {upd['link']!r})")
        if upd.get("pdf") and HOOKS.get("root") is not None and \
                not (HOOKS["root"] / str(upd["pdf"])).is_file():
            err(f"{tag}: pdf {upd['pdf']!r} not found")
    for i, row in enumerate(_list(meta.get("syllabus")), 1):
        if isinstance(row, dict):
            if not row.get("part"):
                err(f"{where}: syllabus row #{i} needs `part`")
            if row.get("link") and ok and not ok(str(row["link"])):
                err(f"{where}: syllabus row #{i} link must be an official website")
    for row in _list(meta.get("fees")):
        if not isinstance(row, dict) or not row.get("category") or \
                row.get("amount") in (None, ""):
            err(f"{where}: every fees row needs `category` and `amount`")


# ---------------------------------------------------------------------------
# page parts
# ---------------------------------------------------------------------------

def _section(title, inner, eyebrow, anchor="", extra_class=""):
    aid = f' id="{esc(anchor)}"' if anchor else ""
    return f"""<section class="section rec-section{extra_class}"{aid} style="padding-top:0">
        <div class="container">
          <div class="section-head reveal"><div>
            <span class="eyebrow">{esc(eyebrow)}</span>
            <h2>{esc(title)}</h2>
          </div></div>
          {inner}
        </div>
      </section>"""


def ad_slot(lang, pos):
    """Hidden by CSS like every .ad-slot until it carries a real unit. Never
    placed next to an apply or download button."""
    return (f'<div class="ad-slot" data-ad-slot-position="{esc(pos)}"><div>'
            f'<div class="ad-label">{UI[lang]["ad"]}</div></div></div>')


def _age_text(meta, lang):
    u = UI[lang]
    lo, hi = meta.get("age_min"), meta.get("age_max")
    if lo not in (None, "") and hi not in (None, ""):
        txt = f"{lo}–{hi} {u['years']}"
    elif lo not in (None, ""):
        txt = (f"{u['min']} {lo} {u['years']}")
    elif hi not in (None, ""):
        txt = f"{u['max']} {hi} {u['years']}"
    else:
        return ""
    if meta.get("age_on"):
        txt += f" ({fmt(meta['age_on'], lang)})"
    return txt


def _fee_text(meta, lang="en"):
    rows = [r for r in _list(meta.get("fees")) if isinstance(r, dict)]
    return " · ".join(
        f"{(r.get('category_pa') or r['category']) if lang == 'pa' else r['category']}: "
        f"{(r.get('amount_pa') or r['amount']) if lang == 'pa' else r['amount']}"
        for r in rows)


def tr(meta, key, lang):
    """A free-text fact in the page's language (`<key>_pa` on Punjabi pages)."""
    if lang == "pa" and meta.get(key + "_pa") not in (None, ""):
        return meta[key + "_pa"]
    return meta.get(key, "")


def status_pill(meta, lang):
    """Filled in by assets/js/recruitment.js from the two dates."""
    op, last = key_date(meta, "open"), key_date(meta, "last")
    if not (op or last):
        return ""
    u = UI[lang]
    return (f'<span class="rec-status" data-rec-status data-open="{esc(op)}" '
            f'data-last="{esc(last)}" data-l-open="{esc(u["open"])}" '
            f'data-l-upcoming="{esc(u["upcoming"])}" '
            f'data-l-closed="{esc(u["closed"])}" '
            f'data-l-days="{esc(u["days"])}"></span>')


def update_rows(meta):
    """`updates:` newest first (a later row wins a tie)."""
    rows = [u for u in _list(meta.get("updates"))
            if isinstance(u, dict) and ISO.match(str(u.get("date", "")))]
    return sorted(rows, key=lambda u: str(u["date"]), reverse=True)


def latest_update(meta):
    rows = update_rows(meta)
    return rows[0] if rows else None


def update_label(kind, lang):
    pair = UPDATE_TYPES.get(str(kind), UPDATE_TYPES["notice"])
    return pair[1] if lang == "pa" else pair[0]


def _update_buttons(upd, lang):
    u = UI[lang]
    out = []
    if upd.get("link"):
        out.append(f'<a class="btn btn-primary btn-sm" href="{esc(upd["link"])}" '
                   f'target="_blank" rel="noopener">{esc(u["upd_link"])} ↗</a>')
    if upd.get("pdf"):
        hosted = HOOKS.get("hosted_pdf") or (lambda x: x)
        out.append(f'<a class="btn btn-soft btn-sm" href="{esc(hosted(str(upd["pdf"])))}" '
                   f'download>{esc(u["upd_pdf"])}</a>')
    return out


def updates_section(record):
    """Admit card, answer key, result... the reason a reader comes back, so
    it sits above everything else on the page. Each notice is a download or
    a link to the board's own page, never a preview."""
    meta, lang = record["meta"], lang_of(record)
    rows = update_rows(meta)
    if not rows:
        return ""
    u = UI[lang]
    items = []
    for i, upd in enumerate(rows):
        title = tr(upd, "title", lang)
        text = tr(upd, "text", lang)
        btns = _update_buttons(upd, lang)
        items.append(
            f'<li class="rec-upd{" rec-upd-new" if i == 0 else ""}" data-upd-type="{esc(upd.get("type"))}">'
            f'<div class="rec-upd-head"><span class="rec-upd-badge">{esc(update_label(upd.get("type"), lang))}</span>'
            f'<time datetime="{esc(upd["date"])}">{esc(fmt(upd["date"], lang))}</time></div>'
            f'<h3>{esc(title)}</h3>'
            + (f'<p>{_inline(text)}</p>' if text else "")
            + (f'<p class="btn-row">{"".join(btns)}</p>' if btns else "")
            + '</li>')
    return f"""<section class="section rec-updates" id="updates" style="padding-top:0">
      <div class="container">
        <div class="card card-pad">
          <span class="eyebrow">{esc(u["updates_eb"])}</span>
          <h2>{esc(u["updates"])}</h2>
          <ol class="rec-upd-list">{"".join(items)}</ol>
        </div>
      </div>
    </section>"""


def syllabus_blocks(meta):
    """`syllabus:` rows grouped into tables. A row with `block:` starts a new
    table (its `note`/`link` belong to that table); rows without it join the
    one before. Plain strings (the older form) are not tables."""
    blocks = []
    for row in _list(meta.get("syllabus")):
        if not isinstance(row, dict):
            continue
        if row.get("block") or not blocks:
            blocks.append({"head": row, "rows": []})
        blocks[-1]["rows"].append(row)
    return blocks


def syllabus_section(record):
    meta, lang = record["meta"], lang_of(record)
    blocks = syllabus_blocks(meta)
    if not blocks:
        return ""
    u = UI[lang]
    out = []
    for blk in blocks:
        b, rows = blk["head"], blk["rows"]
        has = {k: any(r.get(k) not in (None, "") for r in rows)
               for k in ("questions", "marks", "time")}
        head = (f'<th scope="col">{esc(u["syl_part"])}</th>'
                + "".join(f'<th scope="col">{esc(u[c])}</th>'
                          for k, c in (("questions", "syl_q"), ("marks", "syl_m"),
                                       ("time", "syl_t")) if has[k])
                + f'<th scope="col">{esc(u["syl_c"])}</th>')
        trs = []
        for r in rows:
            cells = f'<th scope="row">{esc(tr(r, "part", lang))}</th>'
            for k in ("questions", "marks", "time"):
                if has[k]:
                    v = tr(r, k, lang)
                    cells += f'<td>{esc(v if v not in (None, "") else "-")}</td>'
            cells += f'<td>{_inline(tr(r, "covers", lang))}</td>'
            trs.append(f"<tr>{cells}</tr>")
        title, note = tr(b, "block", lang), tr(b, "note", lang)
        link = (f'<p class="btn-row" style="margin-top:10px"><a class="btn btn-soft btn-sm" '
                f'href="{esc(b["link"])}" target="_blank" rel="noopener">'
                f'{esc(tr(b, "link_label", lang) or u["official"])} ↗</a></p>'
                if b.get("link") else "")
        out.append('<div class="card card-pad rec-syl">'
                   + (f'<h3>{esc(title)}</h3>' if title else "")
                   + f'<div class="table-wrap"><table class="rec-table"><thead><tr>{head}</tr></thead>'
                   f'<tbody>{"".join(trs)}</tbody></table></div>'
                   + (f'<p class="muted" style="margin-top:10px">{_inline(note)}</p>' if note else "")
                   + link + '</div>')
    return _section(u["syl"], f'<div class="rec-syl-list">{"".join(out)}</div>',
                    u["syl_eb"], "syllabus")


def front(record):
    """At a glance + the dates, above the reading."""
    meta, lang = record["meta"], lang_of(record)
    u = UI[lang]
    rows = []

    def add(label, value):
        if value not in (None, "", []):
            rows.append((label, value))

    add(u["org"], esc(tr(meta, "organisation", lang) or meta.get("official_source") or ""))
    add(u["advt"], esc(meta.get("advt_no", "")))
    add(u["post"], esc(tr(meta, "post", lang)))
    if meta.get("vacancies") not in (None, ""):
        add(u["vac"], esc(_num(meta["vacancies"])))
    add(u["qual"], _inline(tr(meta, "qualification", lang)) if meta.get("qualification") else "")
    add(u["age"], esc(_age_text(meta, lang)))
    add(u["fee"], esc(_fee_text(meta, lang)))
    add(u["pay"], esc(tr(meta, "pay", lang)))
    last = key_date(meta, "last")
    if last:
        add(u["last"], f'<strong>{esc(fmt(last, lang))}</strong> {status_pill(meta, lang)}')
    add(u["mode"], esc(tr(meta, "apply_mode", lang)))
    if not rows:
        return ""
    trs = "".join(f"<tr><th scope=\"row\">{esc(k)}</th><td>{v}</td></tr>"
                  for k, v in rows)
    btns = []
    if meta.get("apply_url"):
        btns.append(f'<a class="btn btn-primary" href="{esc(meta["apply_url"])}" '
                    f'target="_blank" rel="noopener">{esc(u["apply"])} ↗</a>')
    if meta.get("official_url"):
        btns.append(f'<a class="btn btn-soft" href="{esc(meta["official_url"])}" '
                    f'target="_blank" rel="noopener">{esc(u["official"])} ↗</a>')
    # The notification PDF is one download button at the foot of the page
    # (owner's rule, 21 Dec 2026): no preview, no second link up here.
    glance = f"""<section class="section rec-glance" id="at-a-glance" style="padding-top:0">
      <div class="container">
        <div class="card card-pad">
          <span class="eyebrow">{esc(u["glance_eb"])}</span>
          <h2>{esc(u["glance"])}</h2>
          <div class="table-wrap"><table class="rec-table rec-facts"><tbody>{trs}</tbody></table></div>
          {f'<p class="btn-row" style="margin-top:14px">{"".join(btns)}</p>' if btns else ""}
        </div>
      </div>
    </section>"""
    return (updates_section(record) + glance + dates_section(record)
            + ad_slot(lang, "rec-after-glance"))


def dates_section(record):
    meta, lang = record["meta"], lang_of(record)
    u = UI[lang]
    rows = date_rows(meta)
    if not rows:
        return ""
    trs = []
    for r in rows:
        ev = (r["event_pa"] or r["event"]) if lang == "pa" else r["event"]
        cls = ' class="rec-key"' if r["key"] == "last" else ""
        trs.append(f'<tr{cls}><td>{_inline(ev)}</td>'
                   f'<td data-rec-date="{esc(r["date"])}">{esc(fmt(r["date"], lang)) or "—"}</td></tr>')
    inner = (f'<div class="table-wrap"><table class="rec-table">'
             f'<thead><tr><th scope="col">{esc(u["event"])}</th>'
             f'<th scope="col">{esc(u["date"])}</th></tr></thead>'
             f'<tbody>{"".join(trs)}</tbody></table></div>')
    return _section(u["dates"], inner, u["glance_eb"], "dates")


def _vacancy_table(meta, lang):
    u = UI[lang]
    posts = [p for p in _list(meta.get("posts")) if isinstance(p, dict)]
    if not posts:
        return ""
    cols = [c for c in CAT_LABELS if any(c in p for p in posts)]
    extra = []
    for p in posts:                      # any other column the board uses
        for k in p:
            if k not in ("name", "name_pa", "total", *CAT_LABELS) and k not in extra:
                extra.append(k)
    cols += extra
    idx = 1 if lang == "pa" else 0
    head = "".join(f'<th scope="col">{esc(CAT_LABELS[c][idx] if c in CAT_LABELS else c.replace("_", " "))}</th>'
                   for c in cols)
    body = []
    for p in posts:
        name = (p.get("name_pa") or p["name"]) if lang == "pa" else p["name"]
        cells = "".join(f'<td>{esc(_num(p[c])) if c in p else "—"}</td>' for c in cols)
        body.append(f'<tr><th scope="row">{esc(name)}</th>{cells}'
                    f'<td><strong>{esc(_num(p.get("total", "")))}</strong></td></tr>')
    return (f'<div class="table-wrap"><table class="rec-table">'
            f'<thead><tr><th scope="col">{esc(u["post_col"])}</th>{head}'
            f'<th scope="col">{esc(u["total"])}</th></tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table></div>')


def _fee_table(meta, lang):
    u = UI[lang]
    rows = [r for r in _list(meta.get("fees")) if isinstance(r, dict)]
    if not rows:
        return ""
    trs = "".join(
        f'<tr><td>{esc((r.get("category_pa") or r["category"]) if lang == "pa" else r["category"])}</td>'
        f'<td>{esc((r.get("amount_pa") or r["amount"]) if lang == "pa" else r["amount"])}</td></tr>' for r in rows)
    return (f'<div class="table-wrap"><table class="rec-table"><thead><tr>'
            f'<th scope="col">{esc(u["cat"])}</th><th scope="col">{esc(u["amount"])}</th>'
            f'</tr></thead><tbody>{trs}</tbody></table></div>')


def _age_block(meta, lang):
    u = UI[lang]
    lo, hi, on = meta.get("age_min"), meta.get("age_max"), meta.get("age_on")
    if lo in (None, "") and hi in (None, ""):
        return ""
    facts = []
    if on:
        facts.append(f'<li>{esc(u["age_on"])}: <strong>{esc(fmt(on, lang))}</strong></li>')
    if lo not in (None, ""):
        facts.append(f'<li>{esc(u["min"])}: <strong>{esc(lo)} {esc(u["years"])}</strong></li>')
    facts.append(f'<li>{esc(u["max"])}: <strong>'
                 + (f'{esc(hi)} {esc(u["years"])}' if hi not in (None, "") else esc(u["not_stated"]))
                 + '</strong></li>')
    note = tr(meta, "age_note", lang)
    if note:
        facts.append(f'<li>{esc(note)}</li>')
    relax = [r for r in _list(meta.get("age_relax")) if isinstance(r, dict)]
    rel_rows = ""
    if relax:
        trs = []
        for r in relax:
            cat = (r.get("category_pa") or r["category"]) if lang == "pa" else r["category"]
            if str(r.get("upper", "")).isdigit():
                val = f'{u["upto"] if lang == "en" else ""} {r["upper"]} {u["years"]}'.strip()
                if lang == "pa":
                    val = f'{r["upper"]} {u["years"]} {u["upto"]}'
            else:
                val = f'+{r["years"]} {u["plus"]}'
            trs.append(f'<tr><td>{esc(cat)}</td><td>{esc(val)}</td></tr>')
        rel_rows = (f'<h3>{esc(u["relax"])}</h3><div class="table-wrap"><table class="rec-table">'
                    f'<thead><tr><th scope="col">{esc(u["cat"])}</th><th scope="col">{esc(u["max"])}</th></tr></thead>'
                    f'<tbody>{"".join(trs)}</tbody></table></div>')
    calc = ""
    if on and (lo not in (None, "") or hi not in (None, "")):
        data = {"on": str(on), "min": int(lo) if str(lo).isdigit() else None,
                "max": int(hi) if str(hi).isdigit() else None,
                "relax": [{"c": (r.get("category_pa") or r["category"]) if lang == "pa" else r["category"],
                           "upper": int(r["upper"]) if str(r.get("upper", "")).isdigit() else None,
                           "years": int(r["years"]) if str(r.get("years", "")).isdigit() else None}
                          for r in relax],
                "lang": lang}
        opts = f'<option value="-1">{esc(u["general"])}</option>' + "".join(
            f'<option value="{i}">{esc(x["c"])}</option>' for i, x in enumerate(data["relax"]))
        calc = f"""<div class="card card-pad rec-calc" data-rec-calc>
            <h3>{esc(u["calc"])}</h3>
            <script type="application/json" data-rec-calc-data>{json.dumps(data, ensure_ascii=False)}</script>
            <div class="rec-calc-row">
              <label>{esc(u["dob"])}<input type="date" data-rec-dob required></label>
              <label>{esc(u["your_cat"])}<select data-rec-cat>{opts}</select></label>
              <button type="button" class="btn btn-primary" data-rec-go>{esc(u["check"])}</button>
            </div>
            <p class="rec-calc-out" data-rec-out aria-live="polite"></p>
          </div>"""
    return (f'<div class="grid grid-2 rec-age"><div><div class="prose"><ul>{"".join(facts)}</ul></div>'
            f'{rel_rows}</div>{calc}</div>')


def sections(record):
    meta, lang = record["meta"], lang_of(record)
    u = UI[lang]
    out = []
    vt = _vacancy_table(meta, lang)
    if vt:
        out.append(_section(u["vacancies"], vt, u["glance_eb"], "vacancies"))
    age = _age_block(meta, lang)
    if age:
        out.append(_section(u["age_h"], age, u["eb"], "eligibility"))
    ft = _fee_table(meta, lang)
    if ft:
        out.append(_section(u["fees"], ft, u["glance_eb"], "fee"))
    sel = (meta.get("selection_pa") if lang == "pa" else None) or meta.get("selection")
    if sel:
        items = "".join(f"<li>{_inline(x)}</li>" for x in _list(sel))
        out.append(_section(u["selection"], f'<div class="prose"><ol>{items}</ol></div>',
                            u["eb"], "selection"))
    out.append(syllabus_section(record))
    return "".join(out)


def downloads(record):
    """The official notification: the page's last section, after the FAQ and
    the reading links. One download button per PDF, never a preview."""
    meta, lang = record["meta"], lang_of(record)
    u = UI[lang]
    out = [ad_slot(lang, "rec-before-downloads")]
    links = []
    src = str(meta.get("official_source") or meta.get("organisation") or "")
    pdfs = [{"file": meta["pdf"], "label": u["download"]}] if meta.get("pdf") else []
    for extra in _list(meta.get("pdfs")):
        if isinstance(extra, dict) and extra.get("file"):
            pdfs.append({"file": extra["file"],
                         "label": (extra.get("label_pa") or extra.get("label") or "PDF")
                         if lang == "pa" else (extra.get("label") or "PDF")})
    hosted = HOOKS.get("hosted_pdf") or (lambda x: x)
    for p in pdfs:
        links.append(f'<a class="btn btn-primary" href="{esc(hosted(str(p["file"])))}" '
                     f'download>{esc(p["label"])}</a>')
    if meta.get("official_url"):
        links.append(f'<a class="btn btn-soft" href="{esc(meta["official_url"])}" '
                     f'target="_blank" rel="noopener">{esc(u["official"])} ↗</a>')
    if record.get("guide_file"):
        links.append(f'<a class="btn btn-soft" href="{esc(record["guide_file"])}">'
                     f'{esc(u["guide"])}</a>')
    if links or src:
        inner = (f'<div class="card card-pad"><p class="muted">'
                 f'{esc(u["notif_note"].format(src=src or "the board"))}</p>'
                 f'<p class="btn-row" style="margin-top:14px">{"".join(links)}</p></div>')
        out.append(_section(u["notif"], inner, u["downloads_eb"], "downloads"))
    return "".join(out)


def anchors(record):
    """Ids sections() and front() really rendered (the recommendation plan
    links `page:<id>` only when it is here)."""
    meta = record["meta"]
    out = set()
    for key, a in (("posts", "vacancies"), ("dates", "dates"),
                   ("selection", "selection"), ("fees", "fee")):
        if meta.get(key):
            out.add(a)
    if meta.get("age_min") not in (None, "") or meta.get("age_max") not in (None, ""):
        out.add("eligibility")
    if meta.get("official_url") or meta.get("pdf") or meta.get("official_source"):
        out.add("downloads")
    if update_rows(meta):
        out.add("updates")
    if any(isinstance(b, dict) for b in _list(meta.get("syllabus"))):
        out.add("syllabus")
    return out


# ---------------------------------------------------------------------------
# JSON-LD
# ---------------------------------------------------------------------------

def _host(url):
    m = re.match(r"^(https?://[^/]+)", str(url or ""))
    return m.group(1) + "/" if m else ""


def job_posting(record, url):
    """schema.org JobPosting - only when the facts Google requires exist
    (title, description, datePosted, hiringOrganization, a location and
    validThrough). The page stays after the last date; validThrough tells
    Google the posting has closed."""
    meta = record["meta"]
    last = key_date(meta, "last")
    org = str(meta.get("organisation") or meta.get("official_source") or "")
    if not (last and org and record.get("published") and meta.get("level")):
        return None
    body = HOOKS.get("plain_body", lambda r: r["description"])(record)
    node = {
        "@type": "JobPosting",
        "@id": f"{url}#job",
        "title": str(meta.get("post") or record["title"]),
        "description": f"<p>{esc(record['description'])}</p>" + body,
        "datePosted": record["published"],
        "validThrough": f"{last}T23:59:59+05:30",
        "employmentType": "FULL_TIME" if meta.get("sector") != "apprentice" else "OTHER",
        "hiringOrganization": {"@type": "Organization", "name": org,
                               **({"sameAs": _host(meta["official_url"])}
                                  if meta.get("official_url") else {})},
        "directApply": False,
        "url": url,
    }
    if str(meta.get("level")) == "central":
        node["applicantLocationRequirements"] = {"@type": "Country", "name": "India"}
        node["jobLocation"] = {"@type": "Place", "address": {
            "@type": "PostalAddress", "addressCountry": "IN"}}
    else:
        node["jobLocation"] = {"@type": "Place", "address": {
            "@type": "PostalAddress",
            "addressRegion": str(meta.get("state") or "Punjab"),
            "addressCountry": "IN"}}
    if str(meta.get("vacancies", "")).isdigit():
        node["totalJobOpenings"] = int(meta["vacancies"])
    if meta.get("advt_no"):
        node["identifier"] = {"@type": "PropertyValue", "name": org,
                              "value": str(meta["advt_no"])}
    return node


# ---------------------------------------------------------------------------
# recruitment.html
# ---------------------------------------------------------------------------

def folder_of(meta):
    lvl = str(meta.get("level") or "")
    return lvl if lvl in FOLDERS else ""


def folder_file(level):
    return FOLDERS[level]["path"] + "/index.html"


def _card(r, pa_files):
    m = r["meta"]
    lvl, sec = str(m.get("level") or ""), str(m.get("sector") or "")
    qls = [str(q) for q in _list(m.get("qual_level"))]
    last = key_date(m, "last")
    bits = []
    if lvl in LEVELS:
        bits.append(LEVELS[lvl][0] if lvl != "other-state" else str(m.get("state") or LEVELS[lvl][0]))
    if sec in SECTORS:
        bits.append(SECTORS[sec][0])
    vac = (f'<span class="rec-card-vac">{esc(_num(m["vacancies"]))} posts</span>'
           if str(m.get("vacancies", "")).isdigit() else "")
    pa = pa_files.get(r["slug"])
    pa_link = (f' · <a href="{esc(pa)}" lang="pa">ਪੰਜਾਬੀ ਵਿੱਚ ਪੜ੍ਹੋ</a>' if pa else "")
    upd = latest_update(m)
    upd_html = (f'<p class="rec-card-upd"><a href="{esc(r["file"])}#updates">'
                f'<span class="rec-upd-badge">{esc(update_label(upd.get("type"), "en"))}</span> '
                f'{esc(upd.get("title"))} · {esc(fmt(upd["date"], "en"))}</a></p>'
                if upd else "")
    return f"""<article class="card card-pad rec-card" data-rec-card
            data-level="{esc(lvl)}" data-sector="{esc(sec)}" data-qual="{esc(' '.join(qls))}"
            data-open="{esc(key_date(m, 'open'))}" data-last="{esc(last)}">
            <div class="rec-card-top"><span class="eyebrow">{esc(' · '.join(bits))}</span>{status_pill(m, 'en')}</div>
            <h3><a href="{esc(r['file'])}">{esc(r['title'])}</a></h3>
            <p class="muted">{esc(m.get('organisation') or m.get('official_source') or '')}</p>
            {upd_html}
            <p class="rec-card-meta">{vac}{(' · ' if vac and last else '')}{('Last date ' + esc(fmt(last, 'en'))) if last else ''}{pa_link}</p>
            {f'<p class="rec-card-qual">{esc(m.get("qualification"))}</p>' if m.get("qualification") else ''}
          </article>"""


def _chips(name, values, labels, all_label):
    vals = [v for v in labels if v in values]
    if len(vals) < 2:
        return ""
    b = [f'<button type="button" class="filter-chip" aria-pressed="true" data-rec-filter="{name}" data-value="">{esc(all_label)}</button>']
    b += [f'<button type="button" class="filter-chip" aria-pressed="false" data-rec-filter="{name}" '
          f'data-value="{esc(v)}">{esc(labels[v][0])}</button>' for v in vals]
    return f'<div class="rec-chips" role="group" aria-label="{esc(name)}">{"".join(b)}</div>'


STATUS_CHIPS = ('<div class="rec-chips" role="group" aria-label="status">'
                '<button type="button" class="filter-chip" aria-pressed="false" data-rec-filter="status" data-value="">All</button>'
                '<button type="button" class="filter-chip" aria-pressed="true" data-rec-filter="status" data-value="current">Open &amp; upcoming</button>'
                '<button type="button" class="filter-chip" aria-pressed="false" data-rec-filter="status" data-value="open">Open now</button>'
                '<button type="button" class="filter-chip" aria-pressed="false" data-rec-filter="status" data-value="upcoming">Opens soon</button>'
                '<button type="button" class="filter-chip" aria-pressed="false" data-rec-filter="status" data-value="closed">Closed</button>'
                '</div>')


def _english(records):
    recs = [r for r in records if r.get("lang") != "pa"]
    recs.sort(key=lambda r: (key_date(r["meta"], "last"), r["slug"]), reverse=True)
    return recs


def _listing(recs, pa_files, eyebrow, heading, lead, with_level):
    levels, sectors, quals = set(), set(), set()
    for r in recs:
        m = r["meta"]
        levels.add(str(m.get("level") or "")), sectors.add(str(m.get("sector") or ""))
        quals.update(str(q) for q in _list(m.get("qual_level")))
    bar = (STATUS_CHIPS
           + (_chips("level", levels, LEVELS, "All levels") if with_level else "")
           + _chips("sector", sectors, SECTORS, "All departments")
           + _chips("qual", quals, QUAL_LEVELS, "Any qualification"))
    return f"""<div class="rec-soon-wrap" data-rec-soon-wrap hidden>
          <div class="section-head"><div>
            <span class="eyebrow">Closing soon</span>
            <h2>Last date in the next 7 days</h2>
          </div></div>
          <div class="grid grid-3 rec-soon" data-rec-soon></div>
          </div>
          <div class="section-head reveal" style="margin-top:32px"><div>
            <span class="eyebrow">{esc(eyebrow)}</span>
            <h2>{esc(heading)}</h2>
            <p>{esc(lead)}</p>
          </div></div>
          <div class="rec-filters" data-rec-filters>{bar}</div>
          <div class="grid grid-3 rec-list" data-rec-list>{"".join(_card(r, pa_files) for r in recs)}</div>
          <p class="muted rec-empty" data-rec-empty hidden>No recruitment matches these filters.</p>"""


def updates_feed(recs, limit=12):
    """Every board update across `recs`, newest first: admit cards, answer
    keys, results. Empty string when there is none (no placeholder)."""
    rows = []
    for r in recs:
        for upd in update_rows(r["meta"]):
            rows.append((str(upd["date"]), r, upd))
    if not rows:
        return ""
    rows.sort(key=lambda x: (x[0], x[1]["slug"]), reverse=True)
    rows = rows[:limit]
    present = {str(u.get("type")) for _, _, u in rows}
    groups = [(g, kinds) for g, kinds in UPDATE_GROUPS if present & set(kinds)]
    names = {"admit-card": "Admit cards", "answer-key": "Answer keys",
             "result": "Results", "other": "Other notices"}
    chips = ""
    if len(groups) > 1:
        chips = ('<div class="rec-chips" role="group" aria-label="update type">'
                 '<button type="button" class="filter-chip" aria-pressed="true" data-upd-filter="">All updates</button>'
                 + "".join(f'<button type="button" class="filter-chip" aria-pressed="false" '
                           f'data-upd-filter="{esc(" ".join(k))}">{esc(names[g])}</button>'
                           for g, k in groups) + '</div>')
    items = []
    for date, r, upd in rows:
        items.append(
            f'<li class="rec-upd" data-upd-type="{esc(upd.get("type"))}">'
            f'<div class="rec-upd-head"><span class="rec-upd-badge">{esc(update_label(upd.get("type"), "en"))}</span>'
            f'<time datetime="{esc(date)}">{esc(fmt(date, "en"))}</time></div>'
            f'<h3><a href="{esc(r["file"])}#updates">{esc(upd.get("title"))}</a></h3>'
            f'<p class="muted">{esc(r["title"])}</p></li>')
    return f"""<div class="rec-feed" id="latest-updates" data-upd-feed>
          <div class="section-head reveal"><div>
            <span class="eyebrow">Admit cards · answer keys · results</span>
            <h2>Latest recruitment updates</h2>
            <p>Every notice a board publishes after the form - admit card, answer key, result, a changed date - is added to its recruitment page and listed here, newest first.</p>
          </div></div>
          {chips}
          <ol class="rec-upd-list rec-upd-feed">{"".join(items)}</ol>
        </div>"""


def directory(records, pa_files):
    """The hub: the three folders, the latest updates, then every English
    record as a card, newest last date first (the browser re-orders open
    ones by the nearest last date)."""
    recs = _english(records)
    tiles = []
    for lvl, f in FOLDERS.items():
        n = sum(1 for r in recs if folder_of(r["meta"]) == lvl)
        inner = (f'<span class="rec-folder-ico" aria-hidden="true">{f["icon"]}</span>'
                 f'<span class="rec-folder-name">{esc(f["name"])}</span>'
                 f'<span class="rec-folder-pa" lang="pa">{esc(f["name_pa"])}</span>')
        if n:
            tiles.append(f'<a class="card card-pad rec-folder" href="{esc(folder_file(lvl))}">{inner}'
                         f'<span class="rec-folder-count">{n} recruitment{"s" if n != 1 else ""} →</span></a>')
        else:
            tiles.append(f'<div class="card card-pad rec-folder rec-folder-empty">{inner}'
                         f'<span class="rec-folder-count">None published yet</span></div>')
    folders = f"""<div class="section-head reveal"><div>
            <span class="eyebrow">Choose a folder</span>
            <h2>Central, Punjab or other states</h2>
          </div></div>
          <div class="grid grid-3 rec-folders">{"".join(tiles)}</div>"""
    feed = updates_feed(recs)
    return (folders
            + (f'<div style="margin-top:40px">{feed}</div>' if feed else "")
            + _listing(recs, pa_files, "Central · Punjab · other states", "All recruitments",
                       "Each page is written from the official notification: vacancies by "
                       "category, fee, age with an age checker, dates, selection, syllabus "
                       "and the PDF itself.", True))


def nav_menu(records, latest=5):
    """The header's Recruitment dropdown (the HOA-NAV:recruit block of
    assets/js/core.js): the folders that exist, the newest recruitments and,
    once a board has published one, a link to the latest updates."""
    recs = _english(records)
    folders = [lvl for lvl in FOLDERS if folder_records(records, lvl)]
    cols = []
    links = "".join(
        f'<a href="{FOLDERS[l]["path"]}/"><span class="nav-ico" aria-hidden="true">{FOLDERS[l]["icon"]}</span> '
        f'<span data-i18n="{esc(FOLDERS[l]["name"])}">{esc(FOLDERS[l]["name"])}</span></a>'
        for l in folders)
    has_upd = any(update_rows(r["meta"]) for r in recs)
    if has_upd:
        links += ('<a href="recruitment#latest-updates"><span class="nav-ico" aria-hidden="true">\U0001f514</span> '
                  '<span data-i18n="Admit cards, answer keys, results">Admit cards, answer keys, results</span></a>')
    cols.append('<div class="nav-col"><span class="nav-col-head" data-i18n="By level">By level</span>'
                + links + '</div>')
    newest = sorted(recs, key=lambda r: (str(r.get("published") or ""), key_date(r["meta"], "last")),
                    reverse=True)[:latest]
    if newest:
        cols.append('<div class="nav-col"><span class="nav-col-head" data-i18n="Latest recruitments">Latest recruitments</span>'
                    + "".join(f'<a href="{esc(r["file"][:-5] if r["file"].endswith(".html") else r["file"])}">{esc(r["title"])}</a>'
                              for r in newest) + '</div>')
    return [f'<div class="nav-drop-menu nav-mega nav-mega-{len(cols)}">'] + cols + [
        '<a class="nav-mega-foot" data-nav="recruitment" href="recruitment">'
        '<span data-i18n="All recruitments">All recruitments</span> →</a>', '</div>']


def folder_records(records, level):
    return [r for r in _english(records) if folder_of(r["meta"]) == level]


def folder_body(level, records, pa_files):
    """recruitment/<folder>/: what is different about this level, its
    updates and its recruitments. Built only when it has a recruitment."""
    f = FOLDERS[level]
    recs = folder_records(records, level)
    others = [o for o in FOLDERS if o != level and folder_records(records, o)]
    pts = "".join(f'<div class="card card-pad"><h3>{esc(p[0])}</h3><p class="muted">{esc(p[1])}</p>'
                  + (f'<p><a class="ilink" href="{esc(p[2])}">{esc(p[3])} →</a></p>' if len(p) > 2 else "")
                  + '</div>' for p in f["points"])
    nav = "".join(f'<a class="btn btn-soft" href="{esc(folder_file(o))}">{esc(FOLDERS[o]["name"])}</a>'
                  for o in others)
    feed = updates_feed(recs)
    return f"""<section class="section">
      <div class="container">{_listing(recs, pa_files, f["name"], "Open and recent recruitments",
                                         f["lead"], False)}</div>
    </section>""" + (f"""<section class="section" style="padding-top:0">
      <div class="container">{feed}</div>
    </section>""" if feed else "") + f"""<section class="section" style="padding-top:0">
      <div class="container">
        <div class="section-head reveal"><div>
          <span class="eyebrow">Before you apply</span>
          <h2>What to know before you apply</h2>
        </div></div>
        <div class="grid grid-2">{pts}</div>
        <p class="btn-row" style="margin-top:20px"><a class="btn btn-primary" href="recruitment.html">All recruitments</a>{nav}</p>
      </div>
    </section>"""


PA_LABELS = [
    ("<h2>On this page</h2>", "<h2>ਇਸ ਪੇਜ ਉੱਤੇ</h2>"),
    (">Frequently asked questions<", ">ਅਕਸਰ ਪੁੱਛੇ ਜਾਂਦੇ ਸਵਾਲ<"),
    (">Straight answers<", ">ਸਿੱਧੇ ਜਵਾਬ<"),
    ('<span class="badge">Official · ', '<span class="badge">ਸਰਕਾਰੀ · '),
]


def pa_labels(html):
    """Template words the shared Punjabi pass (localize_pa_ui) leaves in
    English on a recruitment page."""
    start, end = html.find("<main"), html.rfind("</main>")
    if start < 0 or end < 0:
        return html
    main = html[start:end]
    for a, b in PA_LABELS:
        main = main.replace(a, b)
    return html[:start] + main + html[end:]
