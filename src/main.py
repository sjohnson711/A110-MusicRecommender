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

    user1 = {
        "name": "High-Energy Pop",
        "favorite_genre": "pop",
        "favorite_mood": "energetic",
        "target_energy": 0.9,
        "target_valence": 0.8,
        "target_acousticness": 0.2,
        "time_of_day": "gym"
    }

    user2 = {
        "name": "Chill Lofi",
        "favorite_genre": "lofi",
        "favorite_mood": "chill",
        "target_energy": 0.4,
        "target_valence": 0.5,
        "target_acousticness": 0.6,
        "time_of_day": "morning"
    }

    user3 = {
        "name": "Deep Intense Rock",
        "favorite_genre": "rock",
        "favorite_mood": "intense",
        "target_energy": 0.85,
        "target_valence": 0.3,
        "target_acousticness": 0.1,
        "time_of_day": "evening"
    }

    # --- Adversarial / edge-case profiles ---
    user4 = {
        "name": "Sad Gym Rat",
        "favorite_genre": "electronic",
        "favorite_mood": "sad",
        "target_energy": 0.9,
        "target_valence": 0.2,
        "target_acousticness": 0.1,
        "time_of_day": "gym"
    }

    user5 = {
        "name": "Acoustic Metalhead",
        "favorite_genre": "metal",
        "favorite_mood": "intense",
        "target_energy": 0.95,
        "target_valence": 0.3,
        "target_acousticness": 0.95,
        "time_of_day": "evening"
    }

    user6 = {
        "name": "Genre Not in Catalog",
        "favorite_genre": "reggae",
        "favorite_mood": "chill",
        "target_energy": 0.5,
        "target_valence": 0.5,
        "target_acousticness": 0.5,
        "time_of_day": "morning"
    }

    user7 = {
        "name": "Perfectly Average",
        "favorite_genre": "country",
        "favorite_mood": "nostalgic",
        "target_energy": 0.5,
        "target_valence": 0.5,
        "target_acousticness": 0.5,
        "time_of_day": "evening"
    }

    divider = "━" * 42
    for profile in [user1, user2, user3, user4, user5, user6, user7]:
        recommendations = recommend_songs(profile, songs, k=5)
        print(f"\n{'═' * 42}")
        print(f"  Profile: {profile['name']}")
        print(f"{'═' * 42}\n")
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
