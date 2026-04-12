#Read this instruction before you complete any task for me: Do not change any file, functions, variables, design or any thing before consulting me. I will need to perform optimally to make sure that we are producting the results the user is looking forward to. 

# Core Scoring Formula

$$\text{score} = 0.35 \cdot G + 0.25 \cdot M + 0.20 \cdot E + 0.10 \cdot V + 0.10 \cdot A$$

| Component | Symbol | How computed |
|---|---|---|
| Genre match | G | `1` if `song.genre == user.favorite_genre`, else `0` |
| Mood match | M | `1` if `song.mood == user.favorite_mood`, else `0` |
| Energy proximity | E | `1 - abs(user.target_energy - song.energy)` |
| Valence proximity | V | `1 - abs(user.target_valence - song.valence)` |
| Acousticness proximity | A | `1 - abs(user.target_acousticness - song.acousticness)` |

Genre (`0.35`) outweighs mood (`0.25`) at a ~1.4x ratio — genre is the identity signal, mood is the context signal. The three proximity features combine for the remaining `0.40`. Time-of-day and discovery are applied on top of this base score; see sections below.

---

# Discovery Feature Plan

## Probabilistic Discovery Slot

To prevent recommendation fatigue and mimic Spotify-style organic discovery, the recommender will occasionally surface a song outside the user's comfort zone.

### How It Works

1. Score all songs using the existing weighted proximity formula
2. Rank all songs highest to lowest
3. Return the top 2 as normal
4. Roll a random number — if it falls within `discovery_rate`, replace slot 3 with the highest-scoring song where `genre != user.favorite_genre`
5. Otherwise, slot 3 is the normal 3rd-ranked song

### New Fields

- `Recommender.discovery_rate: float` — probability (0.0–1.0) that a discovery pick replaces slot 3. Default: `0.25`

### Design Notes

- The wildcard is **scored, not random** — it is the best option outside the user's favorite genre, so it still feels relevant
- The user does not know when discovery will trigger, making it feel natural rather than mechanical
- `discovery_rate` can be tuned up or down without changing core scoring logic
- Optionally tag the returned song with a flag (e.g., `is_discovery: bool`) so the system can track which picks were exploratory

### Wildcard Definition

A discovery pick is the highest-scoring song where:

```
song.genre != user.favorite_genre
```

### Example

```
User: favorite_genre = "lofi", discovery_rate = 0.25

Normal result:     [lofi song, lofi song, lofi song]
Discovery result:  [lofi song, lofi song, jazz song]  ← triggered ~25% of the time
```

---

## Time-of-Day Context Bias (Option A)

Rather than overriding `favorite_mood`, `time_of_day` adds a small flat bonus to songs whose mood matches the contextual expectation. The user's stated preference always dominates — the time signal is a nudge, not a replacement.

### How It Works

After computing the base score for each song, apply a mood bonus:

```
time_of_day → expected_mood mapping:
  "morning" → "chill"
  "gym"     → "intense"
  "evening" → "relaxed"
  (no match) → no bonus applied

if song.mood == expected_mood:
    score += 0.05
```

### Design Notes

- The bonus (`0.05`) is intentionally small — it can break ties within a genre cluster but cannot overcome a genre or mood mismatch
- The user's `favorite_mood` is never modified or replaced
- If `time_of_day` is not set or has no mapping, scoring proceeds unchanged
- The `0.05` value is tunable without touching the core weight formula

### Example

```
User: favorite_mood = "intense", time_of_day = "morning"

Without bias: intense song scores 0.60, chill song scores 0.55
With bias:    intense song scores 0.60, chill song scores 0.60  ← chill gets +0.05 nudge
```

---

<!-- DO NOT USE — System Design Reference (remove this tag to activate) -->

# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name

Give your model a short, descriptive name.  
Example: **VibeFinder 1.0**

---

## 2. Intended Use

Describe what your recommender is designed to do and who it is for.

Prompts:

- What kind of recommendations does it generate
- What assumptions does it make about the user
- Is this for real users or classroom exploration

---

## 3. How the Model Works

Explain your scoring approach in simple language.

Prompts:

- What features of each song are used (genre, energy, mood, etc.)
- What user preferences are considered
- How does the model turn those into a score
- What changes did you make from the starter logic

Avoid code here. Pretend you are explaining the idea to a friend who does not program.

---

## 4. Data

Describe the dataset the model uses.

Prompts:

- How many songs are in the catalog
- What genres or moods are represented
- Did you add or remove data
- Are there parts of musical taste missing in the dataset

---

## 5. Strengths

Where does your system seem to work well

Prompts:

- User types for which it gives reasonable results
- Any patterns you think your scoring captures correctly
- Cases where the recommendations matched your intuition

---

## 6. Limitations and Bias

Where the system struggles or behaves unfairly.

Prompts:

- Features it does not consider
- Genres or moods that are underrepresented
- Cases where the system overfits to one preference
- Ways the scoring might unintentionally favor some users

---

## 7. Evaluation

How you checked whether the recommender behaved as expected.

Prompts:

- Which user profiles you tested
- What you looked for in the recommendations
- What surprised you
- Any simple tests or comparisons you ran

No need for numeric metrics unless you created some.

---

## 8. Future Work

Ideas for how you would improve the model next.

Prompts:

- Additional features or preferences
- Better ways to explain recommendations
- Improving diversity among the top results
- Handling more complex user tastes

<!-- END DO NOT USE -->
