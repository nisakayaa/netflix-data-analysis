"""
Netflix Catalog Analysis
========================
EDA on Netflix titles dataset.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from collections import Counter

sns.set_style("whitegrid")


def load(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
    df["year_added"] = df["date_added"].dt.year
    print(f"✅ Loaded {len(df):,} titles")
    return df


def type_distribution(df: pd.DataFrame) -> pd.Series:
    return df["type"].value_counts()


def content_by_year(df: pd.DataFrame) -> pd.Series:
    return df["year_added"].value_counts().sort_index()


def top_countries(df: pd.DataFrame, n: int = 10) -> pd.Series:
    """Some titles have multiple countries — split and count each."""
    countries = df["country"].dropna().str.split(", ")
    flat = [c for sub in countries for c in sub]
    return pd.Series(Counter(flat)).sort_values(ascending=False).head(n)


def top_genres(df: pd.DataFrame, n: int = 10) -> pd.Series:
    genres = df["listed_in"].dropna().str.split(", ")
    flat = [g for sub in genres for g in sub]
    return pd.Series(Counter(flat)).sort_values(ascending=False).head(n)


def top_directors(df: pd.DataFrame, n: int = 10) -> pd.Series:
    directors = df["director"].dropna().str.split(", ")
    flat = [d for sub in directors for d in sub]
    return pd.Series(Counter(flat)).sort_values(ascending=False).head(n)


def movie_duration_trend(df: pd.DataFrame) -> pd.Series:
    """Average movie duration by release year."""
    movies = df[df["type"] == "Movie"].copy()
    movies["minutes"] = movies["duration"].str.extract("(\d+)").astype(float)
    return movies.groupby("release_year")["minutes"].mean()


def plot_type_distribution(s: pd.Series, save_path: str = None):
    fig, ax = plt.subplots(figsize=(7, 5))
    s.plot(kind="bar", ax=ax, color=["#E50914", "#221F1F"])
    ax.set_title("Movies vs TV Shows", fontweight="bold")
    ax.set_xlabel("Type")
    ax.set_ylabel("Count")
    plt.xticks(rotation=0)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()


def plot_content_by_year(s: pd.Series, save_path: str = None):
    fig, ax = plt.subplots(figsize=(11, 5))
    s.plot(kind="line", marker="o", color="#E50914", ax=ax)
    ax.set_title("Netflix Content Added Over Time", fontweight="bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Titles Added")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()


def main():
    root = Path(__file__).resolve().parents[1]
    df = load(str(root / "data" / "netflix_titles.csv"))

    print("\n🎬 TYPE DISTRIBUTION:")
    print(type_distribution(df))
    print("\n📆 CONTENT BY YEAR:")
    print(content_by_year(df))
    print("\n🌍 TOP COUNTRIES:")
    print(top_countries(df))
    print("\n🎭 TOP GENRES:")
    print(top_genres(df))
    print("\n🎬 TOP DIRECTORS:")
    print(top_directors(df))

    images = root / "images"
    images.mkdir(exist_ok=True)
    plot_type_distribution(type_distribution(df), str(images / "type_dist.png"))
    plot_content_by_year(content_by_year(df), str(images / "content_year.png"))


if __name__ == "__main__":
    main()
