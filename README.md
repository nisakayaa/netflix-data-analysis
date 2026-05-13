# 🎬 Netflix Content Analysis

Exploratory analysis of Netflix's catalog: ~8,800 movies & TV shows. Uncover content trends, genre popularity, and country-level production.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎯 Project Overview

What kind of content does Netflix produce most? Which countries are dominating their catalog? Has the focus shifted from movies to TV shows? This project answers all that.

## ❓ Questions Answered

1. Movies vs TV shows: what's the ratio?
2. Which year did Netflix add the most content?
3. Top 10 countries by content volume
4. Most common genres
5. Average movie duration over time
6. Who are the top directors?

## 📁 Structure

```
netflix-data-analysis/
├── data/
│   └── netflix_titles.csv
├── notebooks/
│   └── netflix_eda.ipynb
├── src/
│   ├── analysis.py
│   └── generate_data.py
├── outputs/
├── images/
├── requirements.txt
└── README.md
```

## 🛠️ Tech Stack

Python · Pandas · Matplotlib · Seaborn · WordCloud

## 🚀 Run

```bash
git clone https://github.com/yourusername/netflix-data-analysis.git
cd netflix-data-analysis
pip install -r requirements.txt
python src/generate_data.py
python src/analysis.py
```

## 📈 Key Findings

- 🎥 Catalog skews to **Movies (~70%)** vs TV Shows (~30%)
- 📆 Content additions **peaked around 2019-2020**
- 🇺🇸 **USA & India** lead content origin
- 🎭 **Drama** and **Comedy** dominate the genre mix
- ⏱️ Average movie length: **~99 minutes**

## 📝 License

[MIT](LICENSE)
