# content/recruitment/

One recruitment = two Markdown files and its official PDF:

```
content/recruitment/<slug>.md          English page: the facts + our own explanation
content/recruitment/<slug>.pa.md       Punjabi page: own title, description, body, FAQ
assets/pdfs/recruitment/<slug>-notification.pdf   the official notification (goes to R2)
```

They publish as `recruit-<slug>.html` and `pa/recruit-<slug>.html` and are listed
on `recruitment.html`. The page parts (at a glance, dates, vacancy table, age
checker, fee, selection, downloads, JobPosting schema) are written by
`scripts/recruitment_engine.py`; the open / closed / days-left status is worked
out in the browser by `assets/js/recruitment.js`.

**The facts live once, in the English file.** The Punjabi file inherits every
fact it does not set, so the two languages can never show different numbers.
Free-text facts take a `_pa` twin (`post_pa`, `qualification_pa`, `pay_pa`,
`apply_mode_pa`, `organisation_pa`, `selection_pa`; in rows `name_pa`,
`category_pa`, `amount_pa`, `event_pa`).

## Rules

1. **Official source only.** Every number is copied from the notification PDF.
   `official_url` and `apply_url` must be on the recruiting body's own website
   (`.gov.in`, `.nic.in`, or a host in `OFFICIAL_HOSTS` in
   `scripts/build_content.py`). A job portal is never a source.
2. **Own words.** The body explains, it does not copy the notice: who should
   apply, what the rules mean in practice, where the marks are, the mistakes
   that get forms rejected. Follow the content quality rules in `CLAUDE.md`.
3. **No repeated syllabus.** When the post has an exam guide, set `exam:` to its
   slug; the page links the guide instead of repeating it.
4. **Nothing invented.** A fact the notice does not state is left out (the age
   checker says "not stated" for a missing upper age limit).
5. **No tags.** Tags create thin archive pages; recruitment pages do not use them.
6. **The page stays after the last date.** Never delete it: update it with the
   admit card, answer key and result as the board publishes them. Next year's
   notification is a new page.

## Template (English file)

```yaml
---
title: PSPCL Lineman Apprentice 2026-27: 2,500 Seats, Apply Online   # max 60
description: 140-160 characters, written for the search result
published: 2026-12-20
updated: 2026-12-20
author: House of Aspirants Editorial Team
organisation: Punjab State Power Corporation Limited (PSPCL)
official_source: PSPCL                    # short name
official_url: https://www.pspcl.in/
apply_url: https://recruitment.pspcl.in/  # optional, must be official
advt_no: 01/Apprenticelineman/2026-27 (30.11.2026)
level: punjab                             # central | punjab | other-state
state: Punjab                             # for punjab / other-state
sector: apprentice                        # ssc upsc railway banking defence police teaching
                                          # clerk engineering medical apprentice court psu other
post: Apprentice Lineman
exam: pspcl-jobs                          # optional: exam guide slug
vacancies: 2500
qualification: ITI in Wireman or Electrician ...
qual_level: [iti]                         # 8th 10th 12th iti diploma graduate postgraduate
                                          # engineering medical
age_min: 18
age_max: 37                               # leave out if the notice gives none
age_on: 2026-01-01                        # the cut-off date for age
age_note: LDC only - 30 years            # optional: a post with its own limit, or
                                          # "the notice gives no cut-off date" (+ age_note_pa)
age_relax:
  - category: SC / BC of Punjab
    upper: 42                             # the maximum age for this category
  - category: Ex-servicemen
    years: 3                              # or: extra years on age_max
pay: Rs 10,560 a month
apply_mode: Online only ...
pdf: assets/pdfs/recruitment/<slug>-notification.pdf
posts:                                    # one row per post; any category columns
  - name: PSPCL
    gen: 1416
    sc: 600
    bc: 288
    pwd: 96
    total: 2400
fees:
  - category: General / BC
    amount: Rs 1,416
dates:                                    # exactly one row has key: last
  - event: Online form opens
    date: 2026-12-01
    key: open
  - event: Last date to apply
    date: 2026-12-29
    key: last
  - event: Exam (to be announced)
    key: exam
selection:
  - "Online test: 100 questions, 2 hours"
faq:
  - q: A real question people search
    a: A direct answer in one or two sentences.
---

## <Recruitment> in short
(40-60 words: what it is, who can apply, how selection works)

## One heading per question a candidate has
...

## Common mistakes

## Where to practise
(links to our subject pages, quizzes and the exam guide)
```

Category columns the vacancy table knows: `ur gen ews obc bc sc st esm pwd
sports ff`; any other key in a `posts` row becomes its own column.
Date keys: `open last fee_last correction exam admit result interview other`.
