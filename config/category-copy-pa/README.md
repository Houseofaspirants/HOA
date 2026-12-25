# The writing on each Punjabi MCQ category page

One file per subject, one block per category, in the format of
`config/category-copy/README.md` (`lead`, `answer`, body, three `q`/`a`). `build_category_pa()`
in `scripts/build_landing_pages.py` puts the block on `pa/category-<subject>-<category>.html`.
A category with no block keeps the short data-driven text.

There is no `papers` line here: the counts from real papers come from the English block of
the same category. The facts must be the same as in the English block, in Punjabi of our own,
with the terms the question sets use (ਸਾਫ਼ਟਵੇਅਰ, ਇਨਪੁੱਟ, ਮਾਨੀਟਰ, ਨਿੱਜਵਾਚਕ …).
