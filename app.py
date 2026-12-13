"""Step 5: run the pipeline and show the web dashboard."""
from flask import Flask

from analysis import get_metrics, make_charts, top_movies
from cleaning_rows import clean_rows, load_data
from cleaning_values import clean_values
from database import read_movies, save_movies

app = Flask(__name__)


@app.get("/")
def dashboard():
    movies = read_movies()
    page = "<h1>Movie Ratings Analyzer</h1>"
    for name, value in get_metrics(movies).items():
        page += f"<p><b>{name}:</b> {value}</p>"
    page += "<h2>Top 5 movies</h2>"
    page += top_movies(movies).to_html(index=False)
    page += "<h2>Average rating by genre</h2>"
    page += "<img src='/static/rating.png'>"
    page += "<h2>Movies by genre</h2>"
    page += "<img src='/static/count.png'>"
    return page


if __name__ == "__main__":
    # Raw data -> cleaning -> database -> charts -> dashboard
    save_movies(clean_values(clean_rows(load_data())))
    make_charts(read_movies())
    app.run()
