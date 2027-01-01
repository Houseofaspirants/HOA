# The writing on each English MCQ category page

One file per subject, one block per category. `build_category()` in
`scripts/build_landing_pages.py` puts the block on `category-<subject>-<category>.html`.
A category with no block still gets a page, with the short data-driven text.

    === <category id>
    papers: chapter name; Subject: chapter name; sub:Polity
    lead: one line under the page title
    answer: the 35-60 word quick answer
    ## Heading
    A paragraph. **Bold** and [links](/page) work.
    - a list item
    | Head | Head |
    | cell | cell |
    q: a question people search
    a: its answer

`papers` names chapters of the paper analyses (`/pyq`). The page then prints how many
real questions came from them, counted at build time, so never type a count here.
Write each block from the MCQs of that category, in our own words. Never reuse a
paragraph with only the topic name changed. The body needs 150 words or more, and
three questions with answers.
