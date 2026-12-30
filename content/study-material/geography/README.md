# Geography: ਨਵਾਂ ਅਧਿਆਇ ਕਿਵੇਂ ਪਾਉਣਾ ਹੈ

ਤਿੰਨ ਕੰਮ, ਬੱਸ। ਬਾਕੀ ਸਭ ਕੁਝ ਵੈੱਬਸਾਈਟ ਆਪ ਬਣਾਉਂਦੀ ਹੈ।

**1. ਅੰਗਰੇਜ਼ੀ PDF** ਇੱਥੇ ਰੱਖੋ:

    content/study-material/geography/english/02 - Latitudes and Longitudes/latitudes-and-longitudes-notes-english.pdf

**2. ਪੰਜਾਬੀ PDF** ਇੱਥੇ ਰੱਖੋ:

    content/study-material/geography/punjabi/02 - ਅਕਸ਼ਾਂਸ਼ ਅਤੇ ਦੇਸ਼ਾਂਤਰ/latitudes-and-longitudes-notes-punjabi.pdf

**3. MCQ** ਇੱਥੇ ਰੱਖੋ (ਫੋਲਡਰ ਦਾ ਨਾਂ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ):

    questions/gk/geography-environment/02 - Latitudes and Longitudes/latitudes-and-longitudes-part-1.en.json
    questions/gk/geography-environment/02 - Latitudes and Longitudes/latitudes-and-longitudes-part-1.pa.json

## ਧਿਆਨ ਰੱਖੋ

- ਫੋਲਡਰ ਦਾ ਨਾਂ ਅਧਿਆਇ ਦੇ ਨੰਬਰ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ: `02 - `, `03 - `। ਇਸੇ ਨਾਲ ਕ੍ਰਮ ਬਣਦਾ ਹੈ।
- ਪੰਜਾਬੀ PDF ਦੀ **ਫਾਈਲ ਦਾ ਨਾਂ ਵੀ ਅੰਗਰੇਜ਼ੀ ਅੱਖਰਾਂ ਵਿੱਚ** ਰੱਖੋ ਅਤੇ ਅੰਤ ਵਿੱਚ `-notes-punjabi` ਲਿਖੋ। ਪੇਜ ਦਾ ਪਤਾ (URL) ਇਸੇ ਤੋਂ ਬਣਦਾ ਹੈ।
- ਫਾਈਲ ਦਾ ਨਾਂ ਪਬਲਿਸ਼ ਹੋਣ ਤੋਂ ਬਾਅਦ ਕਦੇ ਨਾ ਬਦਲੋ।
- ਦੋਵੇਂ ਭਾਸ਼ਾਵਾਂ ਦੀਆਂ MCQ ਫਾਈਲਾਂ ਦਾ ਨਾਂ ਇੱਕੋ ਰੱਖੋ, ਸਿਰਫ਼ `.en` ਅਤੇ `.pa` ਵੱਖਰੇ।

ਪੰਜਾਬ ਦੇ ਆਪਣੇ ਭੂਗੋਲ (ਜ਼ਿਲ੍ਹੇ, ਦਰਿਆ, ਖੇਤਰ) ਲਈ ਵੱਖਰਾ ਫੋਲਡਰ ਹੈ: `geography-of-punjab/`।

## What builds by itself

The chapter page, its card on the Geography page, the syllabus link (`match` in
`subject.json`), the quiz pages and the category page. The text of the subject page is
`subject.json`; per-file overrides and the FAQ go in a `metadata.json` beside the PDF.
General rules: `content/study-material/README.md`. To finish a new chapter by hand, run
`python3 scripts/content_todo.py` and follow "Study chapter pages" in `CLAUDE.md`.
