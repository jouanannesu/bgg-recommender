# bgg-recommender

A content-based board game recommender. Users rate a few games, and the project recommends others with similar types and categories, using BoardGameGeek's top 500 games.

See [PROJECT_PLAN.md](PROJECT_PLAN.md) for the full plan.

## Project layout

```
bgg-recommender/
├── data/
│   └── bgg_top500_board_games_multihot.csv   # BGG top 500, multi-hot type_* and cat_* columns
├── bgg_recommender/
│   ├── __init__.py
│   ├── data.py      # loading and preparing the dataset (plan step 2)
│   ├── model.py     # feature weighting, user profile, scoring (steps 3, 5, 6, 7)
│   └── cli.py       # interactive rating and recommendation loop (steps 4, 8)
├── tests/
│   └── test_data.py
├── PROJECT_PLAN.md
├── README.md
└── requirements.txt
```

## Setup

```
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

Run the tests:

```
pytest
```

## Data

`data/bgg_top500_board_games_multihot.csv` has one row per game:

- `bgg_rank`, `title`, `year_published`, `bgg_avg_rating`, `num_ratings`
- 7 `type_*` columns (Abstract, Customizable, Family, Party, Strategy, Thematic, Wargames)
- 74 `cat_*` columns (Fantasy, Card Game, Economic, ...)

Type and category columns are 1 if the game has that tag, otherwise 0.

Source: "Dataset de jocs de taula del portal BoardGameGeek", Zenodo, published November 11, 2025 (https://zenodo.org/records/17582410), CC BY 4.0. Rankings reflect BGG as of that date.
