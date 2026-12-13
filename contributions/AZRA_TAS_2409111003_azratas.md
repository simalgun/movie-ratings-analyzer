Contribution: Azra Taş (2409111003, @azrataas)

My responsibility

I wrote and I am responsible for cleaning_values.py, the second cleaning step of the pipeline. It cleans movie values such as release dates, ratings and durations. It converts these values into the correct formats and handles invalid or missing data.

What the file does

1. clean_values(movies) cleans the values:
    * pd.to_datetime() converts release dates into date format.
    * errors="coerce" converts invalid dates into missing values (NaT).
    * .dt.year extracts the year from the release date.
    * .where(year.ge(1888) & year.le(2026)) keeps years between 1888 and 2026.
    * str.replace(",", ".") changes decimal commas into dots in ratings.
    * pd.to_numeric() converts ratings into numbers. Invalid text becomes missing.
    * .where(rating.ge(0) & rating.le(10)) keeps ratings between 0 and 10.
    * .str.casefold().str.extract() separates the number and unit from durations.
    * map({"min": 1, "h": 60}) converts duration units into minutes.
    * minutes.where(minutes.gt(0)) makes zero or negative durations missing.
    * isna().sum() counts missing values in the cleaned columns.
    * Finally, the function returns the required columns: movie_id, title, genre, year, rating and minutes.

Decisions I can explain

* Invalid dates become missing values because impossible dates should not be accepted.
* I use 1888 as the earliest year and 2026 as the latest valid year.
* Ratings must be between 0 and 10.
* Decimal commas are replaced with dots so ratings can be converted into numbers.
* All durations are converted into minutes to make them consistent.
* Unknown duration units become missing values instead of guessing.
* Missing values are not replaced with zero because zero represents a real value.
* The code uses vectorized pandas functions instead of for loops.
