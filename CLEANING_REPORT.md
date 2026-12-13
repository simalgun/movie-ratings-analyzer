# Data Cleaning Report

Input: `data/movies_raw.csv` (34 rows, a sample prepared for this project). Output: 31 rows in `movies.db`.

| File | Problem | What it causes | Fix |
|---|---|---|---|
| cleaning_rows.py | Leading zeros lost (001 becomes 1) | IDs no longer match | dtype={"movie_id": "string"} |
| cleaning_rows.py | Marks —, ?, N/A used for missing | Text inside numeric columns | na_values=[...] |
| cleaning_rows.py | Exact duplicate row (1) | Movie counted twice | duplicated() |
| cleaning_rows.py | Row without ID (1) | Movie cannot be identified | dropna(subset=...) + quarantine.csv |
| cleaning_rows.py | Same ID, two different movies (1) | Primary key conflict in the database | duplicated("movie_id"), keep first |
| cleaning_rows.py | Extra spaces in titles | Same title looks different | str.strip() |
| cleaning_rows.py | Genre spaces and capital letters | One genre split into several groups | str.strip().str.casefold() |
| cleaning_rows.py | Two genres in one cell: Action\|Crime (2) | Genre not comparable | str.split("\|").str[0] |
| cleaning_rows.py | scifi, sci fi, Science Fiction (3) | One genre appears under 4 names | replace({...}) |
| cleaning_rows.py | Missing genre (1) | Movie lost in genre groups | fillna("unknown") |
| cleaning_values.py | Impossible date 31/04/2020 (1) | Year cannot be calculated | to_datetime(errors="coerce") |
| cleaning_values.py | Impossible years 1850 and 2099 (2) | False statistics | where(year.ge(1888) & year.le(2026)) |
| cleaning_values.py | Decimal comma in rating: 7,9 (1) | Number read as text | str.replace(",", ".") + to_numeric |
| cleaning_values.py | Ratings 15, -1 and 95 (3) | Wrong average rating | where(rating.ge(0) & rating.le(10)) |
| cleaning_values.py | Durations: 2 h, 105 MIN, 113min | Mixed units and spelling | casefold + str.extract + map |
| cleaning_values.py | Unknown unit "3 hours" and 0 min (2) | Wrong minutes | No factor: stays missing; where(gt(0)) |

Checks: `34 rows = 1 duplicate + 1 quarantined + 1 repeated ID + 31 clean`, and all IDs are unique. Missing values after cleaning: year 3, rating 5, minutes 3.
