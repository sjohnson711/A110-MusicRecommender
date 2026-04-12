"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

try:
    from recommender import load_songs, recommend_songs
except ImportError:
    from src.recommender import load_songs, recommend_songs


def main() -> None:
    songs = load_songs("data/songs.csv")
    print(f"Loaded songs: {len(songs)}")

    # Starter example profile
    user_prefs = {
        "favorite_genre": "lofi",
        "favorite_mood": "chill",
        "target_energy": 0.4,
        "target_valence": 0.5,
        "target_acousticness": 0.6,
        "time_of_day": "morning"
    }

    recommendations = recommend_songs(user_prefs, songs, k=5)

    print("\nTop recommendations:\n")
    divider = "━" * 42
    for i, (song, score, explanation) in enumerate(recommendations, start=1):
        print(divider)
        print(f"#{i}  {song['title']}")
        print(f"    Artist : {song['artist']}")
        print(f"    Score  : {score:.2f}")
        print(f"    Why    :")
        for reason in explanation.split(", "):
            print(f"      • {reason}")
    print(divider)


if __name__ == "__main__":
    main()
