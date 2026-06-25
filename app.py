"""
🤣 Roastify AI — Roast Me or Rescue Me
A fun, shareable Streamlit app: roasts, excuses, truth-meter judgments,
and a combo "Roast & Rescue" mode.

Run with:
    streamlit run app.py
"""

import random
import time
from datetime import datetime

import streamlit as st

# ──────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ──────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Roastify AI",
    page_icon="🤣",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────────────────
# SESSION STATE
# ──────────────────────────────────────────────────────────────────────────
defaults = {
    "history": [],
    "dark_mode": True,
    "badges": set(),
    "total_generations": 0,
}
for key, val in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = val

# ──────────────────────────────────────────────────────────────────────────
# THEME / CSS
# ──────────────────────────────────────────────────────────────────────────
def inject_css(dark: bool):
    if dark:
        bg, card, text, accent = "#0f0f17", "#1b1b2b", "#f5f5f7", "#ff5c5c"
    else:
        bg, card, text, accent = "#fdfcf9", "#ffffff", "#1a1a1a", "#ff5c5c"

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: {bg};
            color: {text};
        }}
        .roast-card {{
            background-color: {card};
            border-radius: 16px;
            padding: 1.4rem 1.6rem;
            margin: 0.8rem 0;
            border-left: 6px solid {accent};
            box-shadow: 0 4px 14px rgba(0,0,0,0.18);
            font-size: 1.05rem;
            line-height: 1.5;
        }}
        .score-box {{
            background-color: {card};
            border-radius: 12px;
            padding: 0.8rem;
            text-align: center;
            box-shadow: 0 2px 8px rgba(0,0,0,0.12);
        }}
        .badge-pill {{
            display: inline-block;
            background: linear-gradient(135deg, #ff5c5c, #ff9966);
            color: white;
            padding: 0.3rem 0.9rem;
            border-radius: 999px;
            margin: 0.2rem;
            font-size: 0.85rem;
            font-weight: 600;
        }}
        .title-banner {{
            text-align: center;
            font-size: 2.2rem;
            font-weight: 800;
            margin-bottom: 0;
        }}
        .subtitle {{
            text-align: center;
            opacity: 0.75;
            margin-top: -0.3rem;
            margin-bottom: 1.2rem;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_css(st.session_state.dark_mode)

# ──────────────────────────────────────────────────────────────────────────
# CONTENT ENGINE
# All content is generated locally with templates + randomization, so the
# app works instantly with ZERO API key. See the "Connect a real LLM"
# section near the bottom of this file if you want smarter, dynamic text
# from OpenAI / Anthropic / etc.
# ──────────────────────────────────────────────────────────────────────────

ROAST_LEVELS = {
    "🟢 Friendly": [
        "You didn't fail, you just unlocked the 'try again' achievement. 🎮",
        "It's okay, even {topic} has bad days. 🌤️",
        "Mistakes happen — yours just happened to be about {topic}. 😅",
        "You're not bad at {topic}, you're just... aggressively unlucky. 🍀",
    ],
    "🟡 Medium": [
        "Congratulations! You didn't fail at {topic}, you just gave everyone else more confidence. 🏆",
        "Even your WiFi has more consistency than your {topic} game. 📶",
        "You approached {topic} like it was optional. It wasn't. 📋",
        "Plot twist: {topic} wasn't the problem. You were. 🎬",
    ],
    "🔴 Savage": [
        "Even Google Calendar is disappointed in you about {topic}. 📅💀",
        "{topic}? More like a cry for help with extra steps. 🆘",
        "You didn't just fail {topic}, you set a new personal world record. 🏅😬",
        "If disappointment was a sport, your {topic} performance just won gold. 🥇",
    ],
    "☠️ Nuclear": [
        "NASA studies black holes. They should study your commitment to {topic} instead — both consume everything and produce nothing. 🕳️🔥",
        "Your {topic} performance just made history. Historians are still deciding which embarrassing era to file it under. 📜💀",
        "Somewhere, a single brain cell responsible for {topic} is filing a missing person's report. 🧠🚨",
        "You didn't fail {topic}. {topic} filed for emotional damages against you. ⚖️🔥",
    ],
}

EXCUSE_TEMPLATES = {
    "Assignment": [
        "Dear Professor,\n\nMy laptop suddenly decided to update its entire operating system "
        "at the exact moment I clicked Submit. Even Windows wasn't ready for my assignment.\n\n"
        "Regards,\nA very stressed student 💻😩",
        "Dear Professor,\n\nMy assignment was finished, saved, and emotionally ready — "
        "right before my cat used my laptop as a launchpad. The file did not survive the landing.\n\n"
        "Sincerely,\nVictim of feline sabotage 🐱💥",
    ],
    "Office": [
        "Hi team,\n\nMy internet decided to take an unscheduled meeting with itself this morning, "
        "so I couldn't join ours. It has since resolved its differences with the router.\n\n"
        "Apologies for the delay! 📶🙏",
        "Hi all,\n\nI was fully prepared for the meeting, but my coffee machine declared a "
        "personal emergency and I could not, in good conscience, abandon it mid-crisis.\n\n"
        "Back online now ☕🚒",
    ],
    "Relationship": [
        "I didn't forget our plans — my phone's calendar app simply staged a quiet, "
        "personal rebellion against all notifications that day. I've since had a stern talk with it. 📱💔",
        "I wasn't ignoring your texts. I was committing fully to airplane mode as a personality trait "
        "for several hours. It won't happen again. ✈️😅",
    ],
    "Gym": [
        "I didn't skip leg day. Leg day skipped me. It saw me coming and left early. 🏋️‍♂️😤",
        "My gym membership and I are currently in a long-distance relationship. "
        "We're working on communication. 💪📵",
    ],
    "College": [
        "Sir,\n\nI was mentally present. Unfortunately my body couldn't make it.\n\nRegards 🧠🚶",
        "Sir,\n\nI attended class in spirit. My physical form was delayed by forces beyond "
        "academic jurisdiction.\n\nRegards 👻📚",
    ],
    "Meeting": [
        "I was on my way to the meeting when my GPS had an unexpected existential crisis "
        "and rerouted me through three different time zones. 🗺️🌀",
        "My calendar notification fired exactly four minutes after the meeting ended. "
        "I have filed a formal complaint against time itself. ⏰📨",
    ],
    "Late Arrival": [
        "I wasn't late. Traffic simply decided my arrival deserved a more dramatic, "
        "slow-motion entrance. 🚗🎬",
        "My alarm went off on time. I, however, negotiated for nine extra minutes "
        "and lost track of the rest of the morning. ⏰😴",
    ],
    "Custom": [
        "An unprecedented, highly specific, and frankly unrepeatable sequence of events "
        "conspired against me at the worst possible moment. I have witnesses. Sort of. 🌪️📋",
        "I would explain, but the explanation is so dramatically unbelievable that "
        "I worry it would distract from the sincerity of my apology. 🎭🙏",
    ],
}

JUDGE_REASONS = [
    "You've said this every Monday since 2023. 📅",
    "Your track record on this is... aspirational at best. 📉",
    "Past you has made this exact promise 47 times. Past you was lying. 🤥",
    "The universe has seen this claim before. The universe remains unconvinced. 🌌",
    "Your follow-through rate on this statement rounds down to 'optimistic fiction.' 📊",
    "This statement has 'best intentions, zero execution' energy. 🎯",
]

RESCUE_EXCUSES = [
    "Dear Professor, I reached the venue fully prepared, but my presentation file "
    "developed stage fright and refused to open. I respectfully request one more "
    "chance to let my slides overcome their anxiety. 🙏💻",
    "To whom it may concern, my effort was real and present. Unfortunately, the "
    "universe scheduled an unrelated inconvenience at the exact same time slot. "
    "I have asked it to be more considerate going forward. 🌌📋",
    "I want to clarify that the intention was flawless. The execution, however, "
    "filed for a temporary leave of absence without notifying me. 🧳😅",
]

BADGES = [
    ("Professional Procrastinator", 3),
    ("Excuse Master", 5),
    ("Roast Survivor", 8),
    ("Truth Dodger", 12),
    ("Comedy Legend", 20),
]


def generate_roast(topic: str, level: str) -> str:
    topic = topic.strip() or "this situation"
    template = random.choice(ROAST_LEVELS[level])
    return template.format(topic=topic)


def generate_excuse(situation: str) -> str:
    pool = EXCUSE_TEMPLATES.get(situation, EXCUSE_TEMPLATES["Custom"])
    return random.choice(pool)


def generate_judgement(statement: str):
    probability = random.randint(1, 15)  # always low, that's the joke
    reason = random.choice(JUDGE_REASONS)
    return probability, reason


def random_score_card():
    return {
        "😂 Laugh Score": random.randint(70, 99),
        "🔥 Burn Level": random.randint(60, 95),
        "🎭 Creativity": random.randint(75, 99),
        "💀 Emotional Damage": random.randint(50, 90),
    }


def log_history(kind: str, prompt: str, output: str):
    st.session_state.history.insert(
        0,
        {
            "time": datetime.now().strftime("%H:%M:%S"),
            "kind": kind,
            "prompt": prompt,
            "output": output,
        },
    )
    st.session_state.history = st.session_state.history[:25]
    st.session_state.total_generations += 1
    for name, threshold in BADGES:
        if st.session_state.total_generations >= threshold:
            st.session_state.badges.add(name)


def render_score_cards(scores: dict):
    cols = st.columns(len(scores))
    for col, (label, value) in zip(cols, scores.items()):
        with col:
            st.markdown(
                f"""<div class="score-box"><b>{label}</b><br>
                <span style="font-size:1.6rem;">{value}%</span></div>""",
                unsafe_allow_html=True,
            )


def render_card(text: str):
    st.markdown(f'<div class="roast-card">{text}</div>', unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ──────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.session_state.dark_mode = st.toggle("🌙 Dark Mode", value=st.session_state.dark_mode)
    inject_css(st.session_state.dark_mode)  # re-apply if toggled this run

    st.markdown("---")
    st.markdown("## 🏅 Your Badges")
    if st.session_state.badges:
        for b in sorted(st.session_state.badges):
            st.markdown(f'<span class="badge-pill">{b}</span>', unsafe_allow_html=True)
    else:
        st.caption("Generate a few roasts/excuses to earn badges!")

    st.markdown("---")
    st.markdown("## 📜 History")
    if st.session_state.history:
        for item in st.session_state.history[:8]:
            st.caption(f"**[{item['time']}] {item['kind']}** — {item['prompt'][:30]}")
    else:
        st.caption("No history yet.")

    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        st.rerun()

# ──────────────────────────────────────────────────────────────────────────
# HEADER
# ──────────────────────────────────────────────────────────────────────────
st.markdown('<div class="title-banner">🤣 ROASTIFY AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">We\'ll either roast you... or help you escape.</div>',
    unsafe_allow_html=True,
)

tabs = st.tabs(["😈 Roast Me", "🎭 Excuse Me", "⚖️ Judge Me", "🎲 Random", "🎁 Roast & Rescue"])

# ──────────────────────────────────────────────────────────────────────────
# TAB 1: ROAST ME
# ──────────────────────────────────────────────────────────────────────────
with tabs[0]:
    st.subheader("😈 Tell us what happened")
    topic = st.text_input("What happened?", placeholder="e.g. I failed my exam", key="roast_input")
    level = st.select_slider(
        "Roast Level",
        options=list(ROAST_LEVELS.keys()),
        value="🟡 Medium",
    )

    if st.button("🔥 Roast Me", type="primary", use_container_width=True):
        if topic.strip():
            with st.spinner("Loading insults..."):
                time.sleep(0.4)
            roast = generate_roast(topic, level)
            render_card(f"🔥 <b>Roast Level: {level}</b><br><br>{roast}")
            render_score_cards(random_score_card())
            log_history("Roast", topic, roast)
            st.balloons()
        else:
            st.warning("Type something first — we need *some* material to work with. 😏")

# ──────────────────────────────────────────────────────────────────────────
# TAB 2: EXCUSE ME
# ──────────────────────────────────────────────────────────────────────────
with tabs[1]:
    st.subheader("🎭 Pick your situation")
    situation = st.selectbox("Situation", list(EXCUSE_TEMPLATES.keys()))
    custom_detail = st.text_input("Any extra detail? (optional)", placeholder="e.g. boss is very strict")

    if st.button("🎭 Generate Excuse", type="primary", use_container_width=True):
        with st.spinner("Crafting a believable lie..."):
            time.sleep(0.4)
        excuse = generate_excuse(situation)
        render_card(excuse.replace("\n", "<br>"))
        render_score_cards(random_score_card())
        log_history("Excuse", situation, excuse)
        st.toast("Excuse generated! Copy it before your deadline does. 📋", icon="🎭")

# ──────────────────────────────────────────────────────────────────────────
# TAB 3: JUDGE ME
# ──────────────────────────────────────────────────────────────────────────
with tabs[2]:
    st.subheader("⚖️ Type a claim and we'll judge it")
    statement = st.text_input("Your statement", placeholder="e.g. I will start gym tomorrow")

    if st.button("⚖️ Judge Me", type="primary", use_container_width=True):
        if statement.strip():
            with st.spinner("Consulting the Truth Meter..."):
                time.sleep(0.4)
            probability, reason = generate_judgement(statement)
            st.markdown("**Truth Meter**")
            st.progress(probability / 100)
            st.markdown(f"**Probability of actually happening: {probability}%**")
            render_card(f"<b>Reason:</b> {reason}")
            log_history("Judgement", statement, reason)
        else:
            st.warning("We can't judge silence. Type a claim. 👀")

# ──────────────────────────────────────────────────────────────────────────
# TAB 4: RANDOM MODE
# ──────────────────────────────────────────────────────────────────────────
with tabs[3]:
    st.subheader("🎲 Feeling lucky?")
    random_topic = st.text_input(
        "Optional context", placeholder="e.g. overslept again", key="random_topic"
    )

    if st.button("🎲 Surprise Me", type="primary", use_container_width=True):
        with st.spinner("Spinning the wheel of consequences..."):
            time.sleep(0.5)
        choice = random.choice(["roast", "excuse"])
        topic_text = random_topic.strip() or "today's challenge"

        if choice == "roast":
            level = random.choice(list(ROAST_LEVELS.keys()))
            result = generate_roast(topic_text, level)
            render_card(f"🔥 <b>ROAST</b> ({level})<br><br>{result}")
        else:
            situation = random.choice(list(EXCUSE_TEMPLATES.keys()))
            result = generate_excuse(situation)
            render_card(f"🎭 <b>EXCUSE</b> ({situation})<br><br>{result.replace(chr(10), '<br>')}")

        render_score_cards(random_score_card())
        log_history("Random", topic_text, result)

# ──────────────────────────────────────────────────────────────────────────
# TAB 5: ROAST & RESCUE (bonus combo feature)
# ──────────────────────────────────────────────────────────────────────────
with tabs[4]:
    st.subheader("🎁 Get roasted, then rescued")
    rescue_topic = st.text_input(
        "What happened?", placeholder="e.g. I missed my project presentation", key="rescue_topic"
    )

    if st.button("🎁 Roast & Rescue Me", type="primary", use_container_width=True):
        if rescue_topic.strip():
            with st.spinner("Roasting first, rescuing second..."):
                time.sleep(0.5)
            level = random.choice(["🟡 Medium", "🔴 Savage"])
            roast = generate_roast(rescue_topic, level)
            rescue = random.choice(RESCUE_EXCUSES)

            st.markdown("### 🔥 Roast")
            render_card(roast)
            st.markdown("### 🎭 Rescue")
            render_card(rescue.replace("\n", "<br>"))

            render_score_cards(random_score_card())
            log_history("Roast & Rescue", rescue_topic, f"{roast} | {rescue}")
            st.snow()
        else:
            st.warning("Tell us what happened so we can roast it, then rescue you. 😅")

# ──────────────────────────────────────────────────────────────────────────
# FOOTER
# ──────────────────────────────────────────────────────────────────────────
st.markdown("---")
st.caption(
    "🤣 Roastify AI · All content is generated locally and randomly — "
    "no data leaves your machine, no API key required."
)
