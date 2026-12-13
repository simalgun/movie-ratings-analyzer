"""Step 3: store the clean data in SQLite."""
import sqlite3
import pandas as pd

DB_FILE = "movies.db"

SCHEMA = """
CREATE TABLE movies (
    movie_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    genre TEXT,
    year INTEGER,
    rating REAL CHECK (rating BETWEEN 0 AND 10),
    minutes REAL CHECK (minutes > 0)
) STRICT
"""


def save_movies(movies):
    conn = sqlite3.connect(DB_FILE)
    with conn:  # commit if successful, roll back on error
        conn.execute("DROP TABLE IF EXISTS movies")
        conn.execute(SCHEMA)
        # ? placeholders protect against SQL injection
        conn.executemany("INSERT INTO movies VALUES (?,?,?,?,?,?)",
                         movies.values.tolist())
    conn.close()


def read_movies():
    conn = sqlite3.connect(DB_FILE)
    movies = pd.read_sql_query("SELECT * FROM movies", conn)
    conn.close()
    return movies
