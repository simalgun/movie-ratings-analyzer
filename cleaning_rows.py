"""Step 1: load the raw CSV and clean the rows."""
import pandas as pd

RAW_FILE = "data/movies_raw.csv"


def load_data():
    # Read IDs as text; these marks mean "missing"
    return pd.read_csv(RAW_FILE, dtype={"movie_id": "string"},
                       na_values=["—", "?", "N/A"])


def clean_rows(raw):
    replay = raw.duplicated()
    once = raw.loc[~replay].copy()
    # Keep rows without an ID for manual review
    quarantine = once.loc[once["movie_id"].isna()]
    movies = once.dropna(subset=["movie_id"]).copy()
    quarantine.to_csv("data/quarantine.csv", index=False)
    # Same ID, different details: keep the first record
    clash = movies.duplicated("movie_id")
    movies = movies.loc[~clash].copy()
    # Checks: no row is lost and every ID is unique
    lost = replay.sum() + len(quarantine) + clash.sum()
    assert len(raw) == lost + len(movies)
    assert movies["movie_id"].is_unique
    movies["title"] = movies["title"].str.strip()
    # Genre: clean text, keep the first of "A|B", unify names
    genre = movies["genre"].str.strip().str.casefold()
    genre = genre.str.split("|").str[0]
    names = {"scifi": "sci-fi", "sci fi": "sci-fi",
             "science fiction": "sci-fi"}
    movies["genre"] = genre.replace(names).fillna("unknown")
    print("Raw:", len(raw), "Clean:", len(movies))
    return movies
