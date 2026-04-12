# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name

Give your model a short, descriptive name.  
| **Music Move** |

---

## 2. Intended Use

Describe what your recommender is designed to do and who it is for.

Prompts:

- What kind of recommendations does it generate: The apps recommends music based off the users preferences, moods, energy, genre and even adds a bonus based on times of day. This is important to make sure that the app is introducing new music to the user so that it does not become lame.

- What assumptions does it make about the user: The assumptions are usually formed when the user first signs up for the app. After that the music will be based on the user actions. We will add a feature for the user to like the songs to help change the weight of the algorithm.

- Is this for real users or classroom exploration: This is going to be for real users. When creating an app, it is important to build based off a small number of test users. Once we are able to solidify traffic, then we will expand features. First, we want to release an MVP and iterate.

---

## 3. How the Model Works

Explain your scoring approach in simple language.

Prompts:

- What features of each song are used (genre, energy, mood, etc.): Genre, energy, mood, time of day, tempo_bpm,valence,danceability
- What user preferences are considered: All of the previous preferences are always considered. The future feature will allow the user to construct their preference at any time, but hopefully we are able to fine tune the algo based off the user's action to complete this autonomously so that the user is not "turned off by our lack of assistance'.
- How does the model turn those into a score- Each category is scored based off each category's weight. This is how we formulate the total score to pick the top three songs.
- What changes did you make from the starter logic: The starter logic had no real scoring at all — it simply returned the first few songs in the list without considering any user preferences. We replaced that with a weighted formula that grades each song across five dimensions (genre, mood, energy, valence, and acousticness) and adds a small bonus when the time of day matches the song's mood context. We also designed a discovery feature that occasionally swaps the third slot with the best song outside the user's favorite genre, preventing the recommendations from becoming repetitive over time.

Avoid code here. Pretend you are explaining the idea to a friend who does not program.

---

## 4. Data

Describe the dataset the model uses.

Prompts:

- How many songs are in the catalog: The catalog contains 20 songs.
- What genres or moods are represented: Genres include lofi, pop, rock, ambient, jazz, synthwave, indie pop, folk, electronic, country, metal, r&b, classical, and hip-hop; moods include chill, intense, relaxed, happy, moody, focused, melancholic, energetic, romantic, peaceful, nostalgic, confident, sad, and playful.
- Did you add or remove data: songs were added and not removed from the original starter dataset.
- Are there parts of musical taste missing in the dataset: The catalog skews heavily toward Western genres and does not represent Latin, Afrobeats, K-pop, reggae, or world music styles, meaning users with those preferences will find no genre matches at all.

---

## 5. Strengths

Where does your system seem to work well

**User types for which it gives reasonable results:**  
Users with a strong, well-represented genre preference — like a lofi or pop listener — get consistently intuitive results because the genre weight (0.35) locks in relevance and the three proximity features then fine-tune by audio texture, producing a ranked list that genuinely reflects their taste profile.

**Any patterns you think your scoring captures correctly:**  
The energy proximity component does a good job separating high-intensity listeners from low-energy listeners — a gym user targeting energy 0.9 reliably surfaces tracks like Gym Hero and Bass Drop Kingdom, while a chill user targeting 0.4 surfaces Library Rain and Midnight Coding, which matches exactly what you would expect those profiles to want.

**Cases where the recommendations matched your intuition:**  
The time-of-day bonus worked as designed for the morning lofi profile — "chill" mood songs received the +0.05 nudge and moved up in ranking over otherwise equal songs, which felt natural and reflected how a real music app might adjust to context without overriding the user's stated preferences.

---

## 6. Limitations and Bias

Where the system struggles or behaves unfairly.

**Features it does not consider:**  
The system loads `tempo_bpm` and `danceability` for every song but never uses them in scoring — a user who wants slow, low-danceability music gets the exact same score contribution from those dimensions as someone who wants high-BPM club tracks. There is also no listening history, so a user who has already heard the top 3 songs many times will keep receiving the same results with no way to penalize familiarity.

**Genres or moods that are underrepresented:**  
Genres like jazz, classical, ambient, metal, and hip-hop each appear only once in the catalog, meaning users who prefer those genres can only fire the genre weight (0.35) on a single song. Similarly, moods like "romantic," "nostalgic," "peaceful," "confident," and "sad" each appear on just one song, making the mood weight (0.25) nearly meaningless for users with those preferences.

**Cases where the system overfits to one preference:**  
The genre weight (0.35) is the single largest factor, and because genre matching is binary (1 or 0), a song that matches only the genre scores at least 0.35 before any other feature is considered. This means a genre match with nothing else aligned (~0.35) can still beat a song that matches mood, energy, valence, and acousticness but is in the wrong genre (~0.55 max) — the system effectively overfits to genre at the expense of everything else.

**Ways the scoring might unintentionally favor some users:**  
Users whose favorite genre has multiple songs in the catalog (like lofi with 3 entries) are structurally favored — they can fill all recommendation slots with genre matches, while users in single-entry genres cannot. Additionally, the three proximity features all default silently to `0.5` when a preference is omitted, which quietly biases results toward mid-range songs and benefits users whose tastes happen to cluster near the average.

---

## 7. Evaluation

How you checked whether the recommender behaved as expected.

**Which user profiles you tested:**  
We tested two everyday users — a high-energy pop listener and a chill lofi listener — and two adversarial profiles: one with a favorite genre not in the catalog (e.g., jazz) and one with perfectly average values (all preferences set to 0.5) to stress-test the defaults.

**What you looked for in the recommendations:**  
We checked whether each profile received songs that intuitively matched their stated preferences, and whether the score breakdowns in the reasons showed the right components driving each result.

**What surprised you:**  
The most surprising finding was how severely users in underrepresented genres are disadvantaged — a jazz or classical fan can only ever fire the genre weight (0.35) on one song, meaning that weight is almost entirely wasted for them compared to a lofi user who has three genre matches. We also found that the energy proximity score is unclamped, meaning it can technically go negative if values drift outside the expected range.

**Any simple tests or comparisons you ran:**  
We compared the score breakdown for two songs side by side — one that matched only the genre and one that matched mood plus all three proximity features — and confirmed that a genre-only match (~0.35 floor) can still beat a strong multi-feature match in the wrong genre (~0.55 max), which reveals the genre over-prioritization bias built into the weights.

---

## 8. Future Work

Ideas for how you would improve the model next.

**Additional features or preferences:**  
I want to add a like/dislike feedback loop so that when a user listens to a song and reacts to it, that signal automatically shifts the weights over time — a liked song's genre and mood get a slightly higher pull, and a skipped song's attributes get down-weighted, making the algorithm self-tuning without requiring the user to manually update their profile.

**Better ways to explain recommendations:**  
Instead of printing raw score components, the explanations should be translated into plain language the user can understand — for example, "We picked this because it matches your lofi taste and fits your morning chill vibe" rather than "genre proximity +0.35, energy proximity 0.87 → +0.17." This makes the system feel transparent and trustworthy rather than like a black box.

**Improving diversity among the top results:**  
The discovery feature (slot 3 swap) is a good start, but we should expand it — for example, ensuring that no two of the top 3 results share the same artist, or occasionally surfacing a song from a related genre (e.g., ambient for a lofi user) rather than a completely random outside pick, to keep the discovery feel relevant rather than jarring.

**Handling more complex user tastes:**  
Real users don't have a single fixed taste — someone might want intense music at the gym and calm music while studying. A future version could support multiple context profiles per user (gym mode, study mode, wind-down mode) that each carry their own weights, letting the app adapt to what the user is actually doing rather than a single static preference snapshot.

---

## 9. Personal Reflection

A few sentences about your experience.

Prompts:
|**What I learned about Recommeder**|
    We often do not realize how much work goes into apps that can make or break their business. When we think about music apps we think surfacely about how we are just listening to a song or our favorite playlist. The Algorithms that go into these types of systems are complex enough to separate the good from the great. 


|**Something unexpected or interesting you discovered**|
    I discovered that small shifts in the turning can heavily change the results of a user query. I want to be able to come up with base algorithms using machine learning that are able to predict some of these behaviors. 
- **How this changed the way you think about music recommendation apps**
    It totally changed how I view apps all together. There are so many layers that go into these apps that one engineer will not be able to tackle on their own. This is why companies are continuing to iterate their workforce to find the "sweet spot" of optimization. 

-**My biggest learning moment during this project?**
    When I took my time to review any of the changes that the model wanted to make and being able to recognize that it was not the pythonic way. I have created a personal workflow that works for any application that I will be creating for the future. 
-**I want to extend this project**
    I would definetly want to use the spotify API to help with keeping up with a user's preferences and new releases. I would want users to identify with people they love on social media and be able to access their playlist without the influencer providing the information. 