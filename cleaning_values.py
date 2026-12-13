"""Step 2: fix dates, ratings and durations."""
import pandas as pd


def clean_values(movies):
    # Every step works on a whole column at once
    # Impossible dates such as 31/04 become missing (NaT)
    date = pd.to_datetime(movies["release_date"],
                          format="%d/%m/%Y", errors="coerce")
    year = date.dt.year
    # The first films are from 1888; the future is not valid
    movies["year"] = year.where(year.ge(1888) & year.le(2026))

    # Decimal commas "8,5" become dots, then text becomes numbers
    text = movies["rating"].astype(str).str.replace(",", ".")
    rating = pd.to_numeric(text, errors="coerce")
    # A valid rating is between 0 and 10
    movies["rating"] = rating.where(rating.ge(0) & rating.le(10))

    # Split "2 h" into the number 2 and the unit "h"
    parts = movies["duration"].str.casefold().str.extract(
        r"^(\d+) ?(\w+)$")
    # Unknown units (e.g. "hours") have no factor: stay missing
    factor = parts[1].map({"min": 1, "h": 60})
    minutes = pd.to_numeric(parts[0]) * factor
    movies["minutes"] = minutes.where(minutes.gt(0))

    # Missing values stay missing: we never fill them with 0
    print(movies[["year", "rating", "minutes"]].isna().sum())
    columns = ["movie_id", "title", "genre",
               "year", "rating", "minutes"]
    return movies[columns]
