"""Generate synthetic Netflix-shaped dataset."""
import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

COUNTRIES = ["United States", "India", "United Kingdom", "Japan", "South Korea",
             "Canada", "Spain", "France", "Mexico", "Australia", "Turkey",
             "Brazil", "Germany", "Egypt"]

GENRES = ["Dramas", "Comedies", "Action & Adventure", "Documentaries",
          "Romantic Movies", "Thrillers", "International Movies",
          "Children & Family Movies", "Horror Movies", "Sci-Fi & Fantasy",
          "Crime TV Shows", "Stand-Up Comedy", "Anime Series"]

DIRECTORS = ["Martin Scorsese", "Quentin Tarantino", "Christopher Nolan",
             "David Fincher", "Bong Joon-ho", "Akira Kurosawa",
             "Greta Gerwig", "Steven Spielberg", "Spike Lee",
             "Wes Anderson", "Anurag Kashyap", "Shonda Rhimes", None]

RATINGS = ["TV-MA", "TV-14", "PG-13", "R", "TV-PG", "PG", "TV-Y", "TV-G", "NR"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def _year_probs():
    """Tilt toward recent release years."""
    years = np.arange(1990, 2024)
    w = np.linspace(0.1, 3, len(years))
    return w / w.sum()


def generate(n=8800):
    rows = []
    year_probs = _year_probs()
    years = np.arange(1990, 2024)

    for i in range(1, n + 1):
        type_ = np.random.choice(["Movie", "TV Show"], p=[0.7, 0.3])
        release = int(np.random.choice(years, p=year_probs))
        added_year = max(release, 2015) + np.random.randint(
            0, 2024 - max(release, 2015) + 1)
        added_month = np.random.randint(1, 13)
        added_day = np.random.randint(1, 28)

        n_countries = np.random.choice([1, 2, 3], p=[0.85, 0.12, 0.03])
        country = ", ".join(np.random.choice(COUNTRIES, n_countries,
                                              replace=False))

        n_genres = np.random.choice([1, 2, 3], p=[0.4, 0.45, 0.15])
        genre = ", ".join(np.random.choice(GENRES, n_genres, replace=False))

        director = np.random.choice(DIRECTORS)

        if type_ == "Movie":
            duration = f"{np.random.randint(60, 180)} min"
        else:
            seasons = np.random.randint(1, 9)
            duration = f"{seasons} Season{'s' if seasons > 1 else ''}"

        rows.append({
            "show_id": f"s{i}",
            "type": type_,
            "title": f"Title {i}",
            "director": director,
            "country": country,
            "date_added": (f"{MONTHS[added_month-1]} {added_day}, "
                           f"{added_year}"),
            "release_year": release,
            "rating": np.random.choice(RATINGS),
            "duration": duration,
            "listed_in": genre,
        })

    return pd.DataFrame(rows)


def main():
    df = generate()
    out = Path(__file__).resolve().parents[1] / "data" / "netflix_titles.csv"
    out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)
    print(f"Generated {len(df):,} rows -> {out}")


if __name__ == "__main__":
    main()
