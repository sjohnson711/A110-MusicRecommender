from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        """Returns the top-k songs ranked by score for the given user profile."""
        # TODO: Implement recommendation logic
        return self.songs[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """Returns a human-readable explanation of why a song was recommended."""
        # TODO: Implement explanation logic
        return "Explanation placeholder"

def load_songs(csv_path: str) -> List[Dict]:
    """
    Loads songs from a CSV file.
    Required by src/main.py
    """
    # csv.DictReader maps each row to a dict using the header row as keys
    import csv
    songs = []
    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Numeric fields come in as strings — cast them so scoring math works
            row["id"] = int(row["id"])
            row["energy"] = float(row["energy"])
            row["tempo_bpm"] = float(row["tempo_bpm"])
            row["valence"] = float(row["valence"])
            row["danceability"] = float(row["danceability"])
            row["acousticness"] = float(row["acousticness"])
            songs.append(row)
    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """
    Scores a single song against user preferences.
    Required by recommend_songs() and src/main.py
    """
    reasons = []

    # --- Genre match (weight 0.35) ---
    g = 1.0 if song["genre"] == user_prefs.get("favorite_genre") else 0.0
    if g:
        reasons.append(f"genre match ({song['genre']}) +{0.35 * g:.2f}")

    # --- Mood match (weight 0.25) ---
    m = 1.0 if song["mood"] == user_prefs.get("favorite_mood") else 0.0
    if m:
        reasons.append(f"mood match ({song['mood']}) +{0.25 * m:.2f}")

    # --- Energy proximity (weight 0.20) ---
    e = 1.0 - abs(user_prefs.get("target_energy", 0.5) - song["energy"])
    reasons.append(f"energy proximity {e:.2f} → +{0.20 * e:.2f}")

    # --- Valence proximity (weight 0.10) ---
    v = 1.0 - abs(user_prefs.get("target_valence", 0.5) - song["valence"])
    reasons.append(f"valence proximity {v:.2f} → +{0.10 * v:.2f}")

    # --- Acousticness proximity (weight 0.10) ---
    a = 1.0 - abs(user_prefs.get("target_acousticness", 0.5) - song["acousticness"])
    reasons.append(f"acousticness proximity {a:.2f} → +{0.10 * a:.2f}")

    score = 0.35 * g + 0.25 * m + 0.20 * e + 0.10 * v + 0.10 * a

    # --- Time-of-day bonus (+0.05) ---
    time_mood_map = {"morning": "chill", "gym": "intense", "evening": "relaxed"}
    expected_mood = time_mood_map.get(user_prefs.get("time_of_day", ""))
    if expected_mood and song["mood"] == expected_mood:
        score += 0.05
        reasons.append(f"time-of-day bonus ({user_prefs['time_of_day']} → {expected_mood}) +0.05")

    return score, reasons



def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """
    Functional implementation of the recommendation logic.
    Required by src/main.py
    """
    scored = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)
        scored.append((song, score, ", ".join(reasons)))
    return sorted(scored, key=lambda x: x[1], reverse=True)[:k]
