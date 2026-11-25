"""Loading and preparing the dataset (plan step 2).

TODO:
- Read data/bgg_top500_board_games_multihot.csv
- Split into a metadata table (bgg_rank, title, year_published,
  bgg_avg_rating, num_ratings) and a feature matrix (type_* and cat_* columns)
- Use bgg_rank as each game's unique ID (titles repeat, e.g. Love Letter)
- Clean up quirks, e.g. Crokinole's duplicate dexterity columns
"""

from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "bgg_top500_board_games_multihot.csv"
