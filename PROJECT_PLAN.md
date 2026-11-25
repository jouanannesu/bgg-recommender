# Content-Based Board Game Recommender: Project Plan

Nov 25, 2026 · @Anne

A plan for a Python project that asks a user to rate some board games, then recommends others based on the games' types and categories. It builds on `bgg_top500_board_games_multihot.csv` (BGG's top 500 games, with 7 multi-hot type columns and 74 category columns).

## The core idea

Each game is a vector of its 81 type and category columns. A user's ratings tell you which of those features they like or dislike. Add up the vectors of the games they rated, weighted by how much they liked each one, and you get a "taste profile" in the same 81-dimensional space. Then score every unrated game by how close it is to that profile, usually with cosine similarity, and recommend the closest ones.

## 1. Set up the project

- Use a simple layout: a `data/` folder for the CSV, a package folder for your code (split into data loading, model, and CLI), a `tests/` folder, plus `README.md` and `requirements.txt`.
- You only need `pandas` and `numpy`. `scikit-learn` is optional (it has a ready-made `cosine_similarity`), but writing it yourself in numpy takes about three lines and is good practice.

## 2. Load and prepare the data

- Read the CSV and split it into a metadata table (rank, title, year, rating, number of ratings) and a feature matrix (the `type_*` and `cat_*` columns).
- Give each game a unique ID. Titles aren't unique, as the two Love Letter editions show, so the rank works well as an ID.
- Clean up quirks like Crokinole's duplicate dexterity columns.

## 3. Weight the features

This is the most important design choice.

- **Raw 0/1 values:** Every feature counts equally, so very common tags like Strategy (321 of 500 games) or Economic swamp the rare ones.
- **IDF weighting (recommended):** Multiply each column by log(N / number of games with that tag). Rare tags like Zombies or Pirates then carry more signal than Strategy. This is the TF-IDF idea borrowed from text search.
- **Separate type and category weights:** Types are broad and categories are specific, so you might weight them differently and tune the balance later.
- **L2-normalize each game's row** so games with 6 tags don't automatically beat games with 2.

## 4. Collect the user's ratings

- **Cold start:** A new user knows nothing about the list, so show them games they're likely to have played. The highest `num_ratings` games (Pandemic, Ticket to Ride, Codenames, and other gateway games) make good prompts.
- **Search:** Let users type part of a title to find and rate a specific game. Use fuzzy matching so "gloom" finds Gloomhaven.
- **Rating scale:** Pick one, such as 1–10 to match BGG, or a simpler like / neutral / dislike. Always allow "haven't played" or skip.
- **How many ratings:** Ask for at least 5 and stop whenever the user wants. Recommendations get noticeably better between 5 and 15 ratings.
- **Variety:** To learn faster, show games from different types instead of 10 heavy strategy games in a row.

## 5. Build the user profile

- **Center the ratings:** Subtract the user's mean rating (or the scale midpoint, if all their ratings are the same) so a 3/10 becomes a negative weight. That pushes the profile away from features they dislike, not just toward ones they like.
- **Profile = sum of (centered rating × game vector).** Then normalize it.
- **Optional:** Keep separate "like" and "dislike" profiles if you want to penalize dislikes more strongly.

## 6. Score and rank

- Compute cosine similarity between the profile and every game the user hasn't rated.
- **Optional blend with quality:** A final score like `0.85 × similarity + 0.15 × normalized BGG rating` breaks ties in favor of better-rated games. Content-based filtering alone can recommend weak games that just share tags.
- **Filters:** Hide games the user rated, and optionally hide close duplicates of games they rated (expansions, second editions, Love Letter twice).
- Return the top N, maybe 10.

## 7. Explain each recommendation

- For each recommended game, show the 2–3 features that contributed most to its score, for example "because you like Fantasy, Adventure, and Thematic games."
- You can also name the rated game most similar to it, like "similar to Spirit Island, which you rated 9."
- Explanations make the system feel trustworthy, and they're a good way to debug your own weighting.

## 8. Make it interactive

- Start with a command-line loop: rate → see recommendations → rate more or rate the recommendations → refresh. Every new rating should improve the results.
- **Save profiles:** Store each user's ratings in a small JSON file so they can come back later, which also makes multiple users possible.
- **Later, a web UI:** Once the logic works, Streamlit gives you sliders and search boxes with very little extra code.

## 9. Evaluate it

Content-based systems are hard to judge by eye, so build in a check.

- **Leave-one-out:** Take a set of ratings (yours or friends'), hide one highly rated game, and see whether it shows up in the top 10. That's a hit rate.
- **Compare against baselines:** A recommender that always returns the top BGG games is the bar to beat. If yours can't beat it, the weighting needs work.
- **Check for over-specialization:** Rate only Dune games and see whether you get nothing but sci-fi. That's the classic weakness of content-based filtering.

## 10. Test it

Write a few small unit tests:

- A user who loves one game should get games with overlapping tags.
- A disliked feature should lower scores.
- Rated games never get recommended back.
- Ties and all-identical ratings don't crash anything.

## Possible extensions

- **More features:** The CSV only has types and categories. BGG also tracks mechanics (deck building, worker placement), complexity weight, player count, and play time, which are often better predictors of taste than theme. The same Zenodo dataset includes mechanics and player counts.
- **Constraints:** Add filters like "only games that play well with 2" or "under 60 minutes." Users love them, and they're easy once you have those columns.
- **Diversity:** Re-rank so the top 10 aren't all from one series, using a technique called maximal marginal relevance.
- **Go hybrid:** With several saved users, you could add collaborative filtering ("people who liked what you liked also liked...") and compare the two approaches. This makes a nice second phase of the project.

## Suggested order

Build steps 2, 3, 5, and 6 first as plain functions you can call from a notebook, and get recommendations that look sensible for your own ratings. Then add the interactive layer.
