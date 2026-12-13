# Contribution: NEHİR ZORGÜL (2409111026, @nehirzorgul)

## My responsibility
I wrote and I am responsible for **`analysis.py`**, the fourth step of the pipeline. It reads the clean movie table and produces the numbers and charts that the dashboard shows.

## What the file does
1. **Matplotlib setup:** `matplotlib.use("Agg")` tells Matplotlib to draw into image files instead of opening a window, which a web server needs.
2. **`get_metrics(movies)`** returns four values:
   - `len()` counts all movies (31).
   - `count()` counts movies with a rating (26), because it skips missing values.
   - `mean()` gives the average rating (8.04).
   - `median()` gives the median duration (121 minutes).
   Missing values are skipped by these functions, so they are never treated as 0.
3. **`top_movies(movies)`** uses `sort_values("rating", ascending=False)` and `head(5)` to get the five best-rated movies.
4. **`save_bar(series, label, path)`** draws one horizontal bar chart:
   - `sort_values()` orders the bars.
   - `plt.subplots(...)` creates the figure and the drawing area.
   - `ax.barh(...)` draws horizontal bars, `ax.set(xlabel=...)` names the axis.
   - `fig.savefig(path)` saves a PNG file and `plt.close(fig)` frees memory.
5. **`make_charts(movies)`** creates the `static` folder with `os.makedirs(..., exist_ok=True)`, groups the movies with `groupby("genre")["rating"]`, and saves two charts: average rating per genre (`mean()`) and number of movies per genre (`size()`).

## Decisions I can explain
- I use **bar charts** because we compare one number across categories. Horizontal bars keep the genre names readable.
- I show **two charts together** because an average alone can mislead: thriller has a high average (8.50) but only 2 ratings, while sci-fi has 6 ratings.
- I use the **median** for duration because very long or very short movies affect it less than the mean.
- The code uses vectorized pandas functions (`groupby`, `mean`, `size`) and no `for` loops for the calculations.

## Other files I added to the repository
`analysis.py` and this contribution file.
