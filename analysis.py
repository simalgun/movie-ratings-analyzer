"""Step 4: calculate metrics and draw charts."""
import os
import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("Agg")  # draw to files, not to a window


def get_metrics(movies):
    return {
        "Total movies": len(movies),
        "Rated movies": movies["rating"].count(),
        "Average rating": round(movies["rating"].mean(), 2),
        "Median duration (min)": movies["minutes"].median(),
    }


def top_movies(movies):
    ranked = movies.sort_values("rating", ascending=False)
    return ranked[["title", "genre", "rating"]].head(5)


def save_bar(series, label, path):
    series = series.sort_values()
    fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
    ax.barh(series.index, series)
    ax.set(xlabel=label)
    fig.savefig(path)
    plt.close(fig)


def make_charts(movies):
    os.makedirs("static", exist_ok=True)
    groups = movies.groupby("genre")["rating"]
    save_bar(groups.mean(), "Average rating", "static/rating.png")
    save_bar(groups.size(), "Number of movies", "static/count.png")
