# Contribution: Melda Mermerkaya (2409011042, @meldamermerkaya)

## My responsibility

I wrote and am responsible for `database.py`, the third step of the pipeline. It stores the cleaned movie data in a SQLite database and retrieves it for the next step of the project.

## What the file does

1. **Database structure (`SCHEMA`)** defines the `movies` table in `movies.db`.
   - `movie_id TEXT PRIMARY KEY` ensures that every movie has a unique, non-null ID and preserves IDs as text.
   - `title TEXT NOT NULL` prevents missing titles stored as SQL NULL.
   - `genre TEXT`, `year INTEGER`, `rating REAL`, and `minutes REAL` define the remaining columns and their data types.
   - `CHECK (rating BETWEEN 0 AND 10)` restricts non-null ratings to the range from 0 to 10.
   - `CHECK (minutes > 0)` prevents zero or negative non-null durations.
   - `STRICT` enforces the declared SQLite column types.

2. **`save_movies(movies)`** saves the cleaned data.
   - `sqlite3.connect(DB_FILE)` opens or creates the SQLite database.
   - `DROP TABLE IF EXISTS movies` removes the previous table before the schema is recreated.
   - `movies.values.tolist()` converts the pandas DataFrame values into a list of rows.
   - `executemany()` inserts multiple rows using `?` placeholders, which keep data values separate from SQL commands and help prevent SQL injection.
   - `with conn:` commits the active transaction if successful or rolls it back if an exception occurs.
   - `conn.close()` closes the connection after successful execution.

3. **`read_movies()`** retrieves the stored data.
   - `pd.read_sql_query("SELECT * FROM movies", conn)` reads all records into a pandas DataFrame.
   - The database connection is closed, and the DataFrame is returned for further analysis and visualization.

## Decisions I can explain

- I used SQLite because it is lightweight and does not require a separate database server.
- Movie IDs are stored as text so that IDs such as `001` are not converted to `1` when stored as strings.
- A primary key prevents duplicate movie IDs in the database.
- Database constraints provide an additional layer of validation after data cleaning.
- I recreate the table on each run so that old records do not accumulate when the pipeline is run again. This also means that previous table contents are replaced.
- I used `executemany()` instead of inserting each row manually in a Python loop.
- I separated saving and reading into two functions to keep the code reusable and easy to understand.

## File I contributed to the repository

`database.py`
