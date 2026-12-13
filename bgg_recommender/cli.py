"""Interactive rating and recommendation loop (plan steps 4, 8).

TODO:
- Step 4: prompt the user to rate games (popular games first, title search,
  allow skipping)
- Step 8: loop of rate -> recommend -> rate more; save profiles as JSON

Run with: python -m bgg_recommender.cli
"""


from bgg_recommender.data import load_games
from bgg_recommender.model import build_game_vectors, build_user_profile, recommend


def ask_for_ratings(games, max_games=20):
    """Show popular games one at a time and collect ratings as {game_id: rating}."""
    popular = games.sort_values("num_ratings", ascending=0)
    ratings = {}

    print("Rate games you've played from 1 to 10.")
    print("Press Enter to skip a game, or type q to finish.\n")

    for game_id, title in popular["title"].head(max_games).items():
        answer = input(f"{title}: ").strip()

        if answer == "q":
            break
        if answer == "":
            continue
        if answer.isdigit() and 1 <= int(answer) <= 10:
            ratings[game_id] = int(answer)
        else:
            print("  Please enter a number from 1 to 10 (skipped).")

    return ratings

def show_recommendations(games, top):
    """Print the recommended games as a numbered list."""
    print("\nYou might enjoy:\n")
    for i, (game_id, score) in enumerate(top.items(), start=1):
        title = games.loc[game_id, "title"]
        print(f"{i:>2}. {title}  (match: {score:.2f})")

def main():
    games, features = load_games()
    vectors = build_game_vectors(features)

    ratings = ask_for_ratings(games)

    if len(set(ratings.values())) < 2:
        print("\nPlease rate at least two games with different scores so I can learn your taste.")
        return

    profile = build_user_profile(vectors, ratings)
    top = recommend(vectors, profile, list(ratings), n=10)
    show_recommendations(games, top)


if __name__ == "__main__":
    main()
