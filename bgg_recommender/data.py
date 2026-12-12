"""Load the BGG dataset and split it into game info and features."""
"""The usual formula is called IDF, short for "inverse document frequency."""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "bgg_top500_board_games_multihot.csv"


def load_games():
    """Read the CSV and return (games, features), both indexed by bgg_rank."""
    df = pd.read_csv(DATA_PATH)
    df = df.set_index("bgg_rank") # make bgg_rank the index

    feature_cols = [c for c in df.columns if c.startswith(("type_", "cat_"))]  

    games = df[[ "title", "year_published", "bgg_avg_rating", "num_ratings" ]] 
    features = df[feature_cols].copy()  # the feature columns, with .copy()

    features["cat_action_dexterity"] = features[["cat_action_dexterity", "cat_dexterity"]].max(axis=1)
    features = features.drop(columns=["cat_dexterity"])

    return games, features