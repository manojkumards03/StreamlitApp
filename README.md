# 🤣 Roastify AI — Roast Me or Rescue Me

A fun, shareable Streamlit app with 5 modes: **Roast Me**, **Excuse Me**,
**Judge Me**, **Random Mode**, and the bonus **Roast & Rescue** combo.

Works instantly out of the box — **no API key needed**. All roasts and
excuses are generated locally using templates + randomization.

---

## 📁 Files

```
roastify/
├── app.py              # the full Streamlit app
└── requirements.txt    # dependencies
```

---

## ▶️ How to run it

### 1. Install Python (if you don't have it)
You need Python 3.9+. Check with:
```bash
python3 --version
```

### 2. (Recommended) Create a virtual environment
```bash
python3 -m venv venv

# Activate it:
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
streamlit run app.py
```

### 5. Open it in your browser
Streamlit will print a local URL, usually:
```
http://localhost:8501
```
It should also open automatically.

---

## 🎮 How to use it

| Tab | What it does |
|---|---|
| 😈 **Roast Me** | Type what happened, pick a roast level (Friendly → Nuclear), get roasted |
| 🎭 **Excuse Me** | Pick a situation (Assignment, Office, Gym, etc.), get a hilarious excuse |
| ⚖️ **Judge Me** | Type a claim ("I'll start gym tomorrow"), get a Truth Meter % and a savage reason why it won't happen |
| 🎲 **Random** | Randomly serves you a roast or an excuse |
| 🎁 **Roast & Rescue** | Get roasted first, then immediately rescued with an excuse |

Sidebar features:
- 🌙 Dark/light mode toggle
- 🏅 Badges that unlock as you generate more content (e.g. "Excuse Master")
- 📜 Session history of your last 25 generations
- 🗑️ Clear history button

---

## 🔌 Want smarter, AI-generated roasts/excuses instead of templates?

Right now everything is generated **offline** with Python's `random` module —
that's why it needs no API key and runs instantly. If you'd like genuinely
novel, LLM-generated lines instead, you can swap the `generate_roast()`,
`generate_excuse()`, and `generate_judgement()` functions in `app.py` to call
an LLM API instead of picking from the template lists. Let me know if you'd
like that version built out — it just needs:

1. An API key stored as an environment variable (never hardcoded)
2. A small wrapper function that sends the user's input + a system prompt
   (the "Roast Prompt" / "Excuse Prompt" already in your original concept)
   and returns the model's text
3. Swapping the `random.choice(...)` lines for a call to that wrapper

---

## 🛠️ Customizing

- **Add more roast/excuse lines:** edit the `ROAST_LEVELS` and
  `EXCUSE_TEMPLATES` dictionaries near the top of `app.py`.
- **Add more situations:** add a new key to `EXCUSE_TEMPLATES` — it'll
  automatically show up in the dropdown.
- **Change badge thresholds:** edit the `BADGES` list.
- **Change colors/theme:** edit the `inject_css()` function.

---

## 🚀 Deploying it for free (optional)

Once you're happy with it locally, you can deploy for free on
Streamlit Community Cloud:
1. Push this folder to a GitHub repo
2. Go to share.streamlit.io → "New app"
3. Point it at your repo and `app.py`
4. Deploy — you'll get a public shareable link
# StreamlitApp
