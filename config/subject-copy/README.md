# The writing on each subject page

`<language>.md`, one block per subject, same format as `config/category-copy/README.md`,
without the `papers` line. Only `pa.md` is read today: `build_subject_pa()` in
`scripts/build_landing_pages.py` prints it on `pa/subject-<subject>.html`. Extra lines:

    h1: the page title
    title: the search title (60 characters or fewer)
    asked: Reasoning; Quantitative Aptitude   (subject names of the paper analyses)
    row: label = chapter name; chapter name

The table "asked in real papers" is counted at build time from the `papers` line of each
category's block in `config/category-copy`. A subject whose folders are not chapters
(Current Affairs) names its own rows with `row`. Never type a count here.
Never reuse a paragraph with only the subject name changed.
