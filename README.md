# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

This recommender scores every song in the catalog against the user's taste profile using a weighted formula, ranks them, and returns the top 3. Genre is the strongest identity signal, mood is the context signal, and the three audio proximity features fill in the rest.

### Data Flow


Input (User Preferences)
        ↓
Load songs.csv (20 songs)
        ↓
For each song → compute base score using weighted formula
        ↓
Apply +0.05 time-of-day bonus if song.mood matches context
        ↓
Rank all songs highest → lowest
        ↓
Slots 1 & 2 → top 2 scored songs
        ↓
Roll random number vs. discovery_rate (default 0.25)
  → triggered:     Slot 3 = best song where genre ≠ favorite_genre
  → not triggered: Slot 3 = normal 3rd-ranked song
        ↓
Output: Top 3 Recommended Songs


### Scoring Formula

```
score = 0.35·G + 0.25·M + 0.20·E + 0.10·V + 0.10·A
```

| Component              | Symbol | How computed                                            |
| ---------------------- | ------ | ------------------------------------------------------- |
| Genre match            | G      | `1` if `song.genre == user.favorite_genre`, else `0`    |
| Mood match             | M      | `1` if `song.mood == user.favorite_mood`, else `0`      |
| Energy proximity       | E      | `1 - abs(user.target_energy - song.energy)`             |
| Valence proximity      | V      | `1 - abs(user.target_valence - song.valence)`           |
| Acousticness proximity | A      | `1 - abs(user.target_acousticness - song.acousticness)` |

Genre (`0.35`) outweighs mood (`0.25`) at a ~1.4x ratio. Genre is the identity signal — who you are as a listener. Mood is the context signal — how you feel right now. The three proximity features capture the audio texture of what you want to hear.

### What the `UserProfile` Stores

```
UserProfile
├── favorite_genre      → matched against song.genre        (weight 0.35)
├── favorite_mood       → matched against song.mood         (weight 0.25)
├── target_energy       → proximity to song.energy          (weight 0.20)
├── target_valence      → proximity to song.valence         (weight 0.10)
├── target_acousticness → proximity to song.acousticness    (weight 0.10)
└── time_of_day         → adds +0.05 bonus if song.mood matches context
                          (morning → chill, gym → intense, evening → relaxed)
                          does NOT override favorite_mood
```

### Time-of-Day Context

The `time_of_day` field adds a small flat bonus — it nudges results toward what fits the moment without overriding the user's stated preferences. The user's `favorite_mood` always dominates.

| time_of_day   | expected_mood | bonus    |
| ------------- | ------------- | -------- |
| `"morning"`   | `"chill"`     | +0.05    |
| `"gym"`       | `"intense"`   | +0.05    |
| `"evening"`   | `"relaxed"`   | +0.05    |
| anything else | —             | no bonus |

### Discovery Feature

To prevent recommendation fatigue, the recommender occasionally surfaces a song outside the user's favorite genre. Slot 3 is replaced ~25% of the time with the highest-scoring song where `song.genre != user.favorite_genre`. The discovery pick is still scored — it is the best available option outside the comfort zone, not a random pick.

### Example Profile (lofi morning listener)

```python
user_prefs = {
    "favorite_genre":      "lofi",    # weight 0.35
    "favorite_mood":       "chill",   # weight 0.25
    "target_energy":       0.40,      # weight 0.20
    "target_valence":      0.60,      # weight 0.10
    "target_acousticness": 0.75,      # weight 0.10
    "time_of_day":         "morning", # nudge, not override — maps to "chill" +0.05
    "discovery_rate":      0.25,      # 25% chance slot 3 is outside lofi
}
```

### Expected Biases

These are known biases built into the current design — not bugs, but conscious tradeoffs worth tracking.

| Bias                                             | Cause                                            | Effect                                                                                                                                                                                                           |
| ------------------------------------------------ | ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Genre over-prioritization**                    | Genre weight (0.35) is the single largest factor | A perfect mood + energy match in the wrong genre (~0.55 max) loses to a bare genre match with nothing else aligned (~0.35 floor). Great songs outside the user's genre rarely reach slot 1 or 2.                 |
| **Mood under-representation for context shifts** | `favorite_mood` is fixed at profile creation     | If a user's mood changes (e.g., they feel energetic today but prefer "chill" by default), the system won't adapt unless `time_of_day` happens to map to that mood — and even then the bonus is only +0.05.       |
| **Small catalog amplifies repetition**           | Only 3 lofi songs exist in the catalog           | A lofi user will almost always see the same 3 songs in slots 1–2. Discovery (slot 3) is the only mechanism that breaks this pattern.                                                                             |
| **Time-of-day bonus too weak to compete**        | +0.05 is intentionally small                     | In a scenario where the user's `favorite_mood` conflicts with the time context (e.g., gym user in the morning), the contextually appropriate song can't overcome a genre+mood match. The nudge may go unnoticed. |
| **Binary genre and mood matching**               | G and M are 0 or 1, not continuous               | Two songs in different-but-similar genres (e.g., "lofi" vs. "ambient") score identically on G — both get 0 — even though ambient may be closer to the user's taste than hip-hop.                                 |
| **No listening history**                         | Profiles are static, one-time inputs             | A user who has already heard the top 3 songs many times will keep receiving the same recommendations. There is no feedback loop to penalize familiarity.  


### Screenshot- Showing the recommendations(song titles, scores and. reasons)
![alt text](image.png)

### Screenshots for Phase 4: Evaluate and Explain
| **Users** |
High Energy Pop - ![alt text](image-1.png)

Chill Lofi - ![alt text](image-2.png)

| **Adversaries**|
Profile Not in Catalog - ![alt text](image-3.png)

Perfectly Average - ![alt text](image-4.png)


## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

   ```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this

---

## 7. `model_card_template.md`

Combines reflection and model card framing from the Module 3 guidance. :contentReference[oaicite:2]{index=2}

```markdown
# 🎧 Model Card - Music Recommender Simulation

## 1. Model Name

Give your recommender a name, for example:

> VibeFinder 1.0

---

## 2. Intended Use

- What is this system trying to do
- Who is it for

Example:

> This model suggests 3 to 5 songs from a small catalog based on a user's preferred genre, mood, and energy level. It is for classroom exploration only, not for real users.

---

## 3. How It Works (Short Explanation)

Describe your scoring logic in plain language.

- What features of each song does it consider
- What information about the user does it use
- How does it turn those into a number

Try to avoid code in this section, treat it like an explanation to a non programmer.

---

## 4. Data

Describe your dataset.

- How many songs are in `data/songs.csv`
- Did you add or remove any songs
- What kinds of genres or moods are represented
- Whose taste does this data mostly reflect

---

## 5. Strengths

Where does your recommender work well

You can think about:

- Situations where the top results "felt right"
- Particular user profiles it served well
- Simplicity or transparency benefits

---

## 6. Limitations and Bias

Where does your recommender struggle

Some prompts:

- Does it ignore some genres or moods
- Does it treat all users as if they have the same taste shape
- Is it biased toward high energy or one genre by default
- How could this be unfair if used in a real product

---

## 7. Evaluation

How did you check your system

Examples:

- You tried multiple user profiles and wrote down whether the results matched your expectations
- You compared your simulation to what a real app like Spotify or YouTube tends to recommend
- You wrote tests for your scoring logic

You do not need a numeric metric, but if you used one, explain what it measures.

---

## 8. Future Work

If you had more time, how would you improve this recommender

Examples:

- Add support for multiple users and "group vibe" recommendations
- Balance diversity of songs instead of always picking the closest match
- Use more features, like tempo ranges or lyric themes

---

## 9. Personal Reflection

A few sentences about what you learned:

- What surprised you about how your system behaved
- How did building this change how you think about real music recommenders
- Where do you think human judgment still matters, even if the model seems "smart"
```
