"""Feature weighting, user profiles, and scoring (plan steps 3, 5, 6, 7).

TODO:
- Step 3: weight features (e.g. IDF), optionally weight types vs. categories,
  and L2-normalize each game's row
- Step 5: build a user profile from centered ratings
- Step 6: score unrated games with cosine similarity, optionally blend in
  BGG rating, filter out rated games, return the top N
- Step 7: explain each recommendation by its top contributing features
"""
