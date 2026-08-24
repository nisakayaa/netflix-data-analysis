# Netflix Catalog Analysis

Pandas practice on the shape of the Netflix titles dataset: multi-value columns, dates stored as strings, and one column holding two different units. 8,800 rows, generated locally by `generate_data.py`.

I want to be straight about what this is. The generator draws country, genre and director uniformly at random, so the rankings the analysis produces are flat noise. Mexico tops the country count at 798 against Turkey's 743 and India's 735, and every director lands between 655 and 718. There are no findings here and I am not going to dress the output up as if there were. What the repo is actually for is the cleaning.

## The parts worth reading

`country` and `listed_in` both hold comma-separated lists, so a title tagged with three genres has to count once for each without inflating the total. I split on `", "` and count with `collections.Counter`.

`date_added` arrives as `"Sep 25, 2021"`. `pd.to_datetime` with `errors="coerce"` turns anything unparseable into `NaT` instead of raising, which is what lets `.dt.year` run over the whole column.

`duration` is `"90 min"` for a film and `"2 Seasons"` for a series. Same column, two units, so any numeric work needs a regex extract and a type filter first. `movie_duration_trend` does this for films.

## Running it

```bash
pip install -r requirements.txt
python src/generate_data.py
python src/analysis.py
```

On Windows, set `PYTHONIOENCODING=utf-8` first or the emoji in the print statements will raise `UnicodeEncodeError`.

To make this a real analysis I'd point it at the actual Kaggle Netflix dataset. The parsing code would carry over unchanged, which is the point of writing it against the column shapes rather than the values. `requirements.txt` lists `wordcloud`, which nothing imports.

Built with pandas, matplotlib and seaborn.
