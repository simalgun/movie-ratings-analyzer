Movie Ratings Analyzer

A small application that takes messy movie data, cleans it step by step with pandas, stores it in SQLite and shows the results on a web dashboard.

Raw Data → Data Cleaning → Database → Data Analysis → Visualization → Dashboard

1. Purpose

Raw data usually contains duplicates, missing values, impossible numbers and mixed formats. Results calculated from such data are wrong. This project finds each problem, fixes it with vectorized pandas code (no for loops) and checks the result.

2. Technologies
Stage	Tool
Raw data	CSV file
Cleaning and analysis	pandas
Database	SQLite (sqlite3)
Charts	Matplotlib
Web dashboard	Flask
3. Installation and use

Requires Python 3.10+ and SQLite 3.37+ (STRICT tables).

bash
git clone <repository URL>
cd <repository folder>
pip install -r requirements.txt
python app.py

Open http://127.0.0.1:5000 in a browser; stop with Ctrl+C. The pipeline runs once at start, so restart after changing the CSV.

4. Project structure
├── app.py               runs the pipeline, serves the dashboard
├── cleaning_rows.py     loading and row-level cleaning
├── cleaning_values.py   column-level cleaning
├── database.py          saves and reads the SQLite table
├── analysis.py          metrics and charts
├── data/movies_raw.csv  raw input data
├── CLEANING_REPORT.md   table of every problem and fix
├── contributions/       one file per team member
└── requirements.txt

Created at run time (not committed): movies.db, static/, data/quarantine.csv.

5. The raw data

data/movies_raw.csv is a sample prepared by the team. It copies common problems of exported movie lists. It has 34 rows and 6 columns.

Column	Expected form
movie_id	unique text such as 001
title	movie name
genre	one spelling per genre
release_date	day/month/year
rating	number from 0 to 10
duration	number and unit: 148 min or 2 h
6. Data cleaning, step by step

Rules: never change the raw file, never guess a missing value, and prove that no row disappears silently. We apply 16 fixes in two files.

File 1: cleaning_rows.py
#	Problem	What it causes	Fix
1	001 read as number 1	IDs no longer match	dtype={"movie_id": "string"}
2	—, ?, N/A mean "missing"	text in numeric columns	na_values
3	Exact duplicate row (1)	movie counted twice	duplicated()
4	Row without ID (1)	movie cannot be identified	dropna(subset=...), saved to quarantine.csv
5	Same ID for two movies (1)	primary key conflict	duplicated("movie_id"), keep first
6	Spaces in titles	same title looks different	str.strip()
7	Spaces and capitals in genres	one genre split in groups	str.strip().str.casefold()
8	Action|Crime (2)	two genres in one cell	str.split("|").str[0]
9	scifi, sci fi, Science Fiction (3)	one genre under 4 names	replace({...})
10	Missing genre (1)	movie lost in genre groups	fillna("unknown")

Two assert checks prove the work: 34 = 1 duplicate + 1 quarantined + 1 repeated ID + 31 clean, and every ID is unique.

File 2: cleaning_values.py
#	Problem	What it causes	Fix
11	Impossible date 31/04/2020 (1)	year cannot be calculated	to_datetime(..., errors="coerce")
12	Impossible years 1850 and 2099 (2)	false statistics	where(year.ge(1888) & year.le(2026))
13	Decimal comma 7,9 (1)	read as text	str.replace(",", "."), to_numeric
14	Ratings 15, -1, 95 (3)	wrong average	where(rating.ge(0) & rating.le(10))
15	2 h, 105 MIN, 113min	mixed units	casefold, str.extract, map
16	3 hours and 0 min (2)	wrong minutes	no factor, so it stays missing; where(minutes.gt(0))
Decisions and nuances
Missing ratings stay missing, never 0. A 0 looks like a real bad rating and lowers the average. mean() and median() skip missing values.
Missing genre becomes unknown. Genre is a label, not a number, so the movie stays in the charts.
Ratings 15 and 95 become missing. We cannot know the real scale (maybe /100), so we do not divide or guess.
3 hours has no conversion factor in our unit map, so it stays missing instead of an invented value.
Same ID twice: we keep the first record. In real work someone should check which one is correct.
No ID: the row is quarantined, not deleted, so a person can review it.
Result
	Before	After
Rows	34	31
Missing year / rating / minutes	not counted	3 / 5 / 3
Units for duration	min, h, MIN, hours	minutes
7. Database

Table movies: movie_id, title, genre, year, rating, minutes.

STRICT enforces types; PRIMARY KEY rejects repeated IDs; NOT NULL requires a title.
CHECK rejects ratings outside 0–10 and durations of 0 or less.
? placeholders keep data separate from SQL (no SQL injection).
with conn commits on success and rolls back on error. The table is rebuilt on each run.
8. Analysis and dashboard
31 movies, 26 rated, average rating 8.04, median duration 121 minutes
Top 5 table (equal ratings may share the last places)
Horizontal bar charts: average rating by genre and number of movies by genre. Bars compare one number across categories; horizontal bars keep genre names readable.
Story: sci-fi is the biggest group (6) and top-rated (8.48); comedy is lowest (6.80). Thriller (8.50) has only 2 ratings, so both charts are read together.
9. Limitations
The data is a prepared sample, so results do not describe real movie trends.
A new CSV needs the same columns and date format.
New genre spellings or duration units need a new rule.
A movie without a title stops the database step and must be fixed by hand.
Flask's built-in server is for local use only.
10. Team

Şimal Gün, Nehir Zorgül, Azra Taş, İpek Öner, Melda Mermerkaya. Each member describes their own work in contributions/.
