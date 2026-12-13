# Contribution: Ipek Oner (2409111021,@ipekonerr)

## My responsibility

I wrote and am responsible for `app.py`, the fifth step of the Movie Ratings Analyzer pipeline. This file connects the data preparation, database, analysis, and visualization components, and provides a Flask web dashboard for viewing the results.

## What the file does

1. **Imports the project components.**
   - Imports Flask to create and run the web application.
   - Imports the data loading and cleaning functions, database functions, and analysis and chart functions used by the project.

2. **Creates the Flask application.**
   - `app = Flask(__name__)` initializes the web app.

3. **Defines the dashboard route (`/`).**
   - `@app.get("/")` makes the dashboard available at the website's root URL.
   - `read_movies()` loads the stored movie records from the database.
   - `get_metrics(movies)` calculates summary metrics, which are displayed as labeled values.
   - `top_movies(movies).to_html(index=False)` turns the top-five-movies result into an HTML table without a pandas index column.
   - Adds the average-rating and movie-count chart images from the `/static` directory.
   - Returns the assembled HTML page to the browser.

4. **Runs the pipeline and starts the web server when executed directly.**
   - `load_data()` loads the raw movie data.
   - `clean_rows()` and `clean_values()` prepare the data.
   - `save_movies(...)` stores the cleaned records in the database.
   - `read_movies()` supplies the stored records to `make_charts(...)` to generate the chart files.
   - `app.run()` starts the Flask development server so the dashboard can be opened in a browser.

## Decisions I can explain

- I kept the dashboard route focused on presenting results by calling the project's database and analysis functions rather than repeating their logic in `app.py`.
- I placed the pipeline under `if __name__ == "__main__":` so importing the Flask app does not automatically run the data pipeline or start the server.
- I generate the charts before starting the server, then refer to their files through Flask's `/static` path.
- I used `to_html(index=False)` to display the top-movies table without an extra row-number column.

## File I contributed to the repository

- `app.py`
