# Contribution: Şimal Gün (2409111035, @simalgun)

## My responsibility
I wrote and I am responsible for **`cleaning_rows.py`**, the first cleaning step of the pipeline. It loads the raw CSV and fixes problems at the row level, so the next step receives a table with one clean row per movie.

## What the file does
1. **`load_data()`** reads `data/movies_raw.csv` with `pd.read_csv`.
   - `dtype={"movie_id": "string"}` keeps IDs such as `001` as text, so they do not become `1`.
   - `na_values=["—", "?", "N/A"]` marks these texts as missing values.
2. **`clean_rows(raw)`** cleans the rows:
   - `duplicated()` and `~` remove exact duplicate rows (1 row).
   - `isna()` and `dropna(subset=["movie_id"])` separate rows without an ID (1 row). They are saved to `data/quarantine.csv` for manual review, not deleted.
   - `duplicated("movie_id")` finds the same ID used for two different movies. The first record is kept (1 row).
   - `str.strip()` removes extra spaces in titles.
   - `str.strip().str.casefold()` makes genre names lowercase without spaces.
   - `str.split("|").str[0]` keeps the first genre of values such as `Action|Crime` (2 rows).
   - `replace({...})` unifies `scifi`, `sci fi` and `Science Fiction` to `sci-fi` (3 rows).
   - `fillna("unknown")` gives a missing genre the label `unknown` (1 row).
3. **Checks with `assert`:** `34 raw rows = 1 duplicate + 1 quarantined + 1 repeated ID + 31 clean rows` (no row is lost silently), and every `movie_id` is unique.

## Decisions I can explain
- IDs are read as text because `001` and `1` must not be mixed.
- Rows without an ID are quarantined instead of deleted, because a person can still fix them.
- For a repeated ID I keep the first record, because the database needs unique IDs. In real work someone should check which record is correct.
- A missing genre becomes `unknown` because genre is a label, not a number.
- The code uses vectorized pandas functions and no `for` loops.

## Other files I added to the repository
`README.md`, `CLEANING_REPORT.md`, `requirements.txt`, `.gitignore`, `data/movies_raw.csv` and this contribution file.
