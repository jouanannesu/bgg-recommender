"""Feature weighting, user profiles, and scoring (plan steps 3, 5, 6, 7).
The usual formula is called IDF, short for "inverse document frequency.
Piece 2: center the ratings
Piece 3: pick out the rated games' rows, multiply by the centered ratings, and sum
Piece 4: normalize to length 1

TODO:
- Step 3: weight features (e.g. IDF), optionally weight types vs. categories,
  and L2-normalize each game's row
- Step 5: build a user profile from centered ratings
- Step 6: score unrated games with cosine similarity, optionally blend in
  BGG rating, filter out rated games, return the top N
- Step 7: explain each recommendation by its top contributing features
"""

import pandas as pd
import numpy as np


def build_game_vectors(features):
    """Weight tags by rarity (IDF) and scale each game to length 1."""
    n_games = len(features)
    tag_counts = features.sum(axis=0)
    idf = np.log(n_games / tag_counts)

    weighted = features * idf

    lengths = np.sqrt((weighted ** 2).sum(axis=1))
    normalized = weighted.div(lengths, axis=0)

    return normalized

def build_user_profile(vectors, ratings):
    """Turn a {game_id: rating} dict into a length-1 taste profile."""
    ratings = pd.Series(ratings)
    centered = ratings - ratings.mean()

    rated_vectors = vectors.loc[centered.index]
    scaled = rated_vectors.mul(centered, axis=0)
    profile = scaled.sum(axis=0)

    profile = profile / np.sqrt((profile ** 2).sum())
    return profile

def recommend(vectors, profile, rated_ids, n=10):
    """Return the top-n game IDs and scores, excluding games already rated."""
    scores = vectors.dot(profile)
    scores = scores.drop(index=list(rated_ids))
    return scores.sort_values(ascending=0).head(10)