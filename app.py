import streamlit as st

st.set_page_config(page_title="Hello Web", page_icon="👋", layout="centered")

# Brand palette (matches hello_gui.py)
BRAND_BLUE = "#0E3A62"
BRAND_GREEN = "#55B949"
BG = "#081C2E"
CARD_BG = "#0F2236"
TEXT_PRIMARY = "#e5e7eb"
TEXT_SECONDARY = "#9ca3af"

# Global styles: gradient background + centered neon-glow card
st.markdown(
    f"""
    <style>
    :root {{
      --brand-blue: {BRAND_BLUE};
      --brand-green: {BRAND_GREEN};
      --bg: {BG};
      --card: {CARD_BG};
      --text: {TEXT_PRIMARY};
      --muted: {TEXT_SECONDARY};
    }}

    .stApp {{
      background:
        radial-gradient(1200px 600px at 20% 10%, rgba(85,185,73,0.08), transparent 60%),
        radial-gradient(1000px 500px at 80% 0%, rgba(14,58,98,0.35), transparent 60%),
        linear-gradient(180deg, var(--bg) 0%, #0B2F4D 50%, var(--brand-blue) 100%);
    }}

    .block-container {{
      max-width: 720px;
      padding: 2.2rem 2rem 2.2rem 2rem;
      background: var(--card);
      border-radius: 20px;
      border: 1px solid rgba(255,255,255,0.06);
      box-shadow: 0 0 0 10px rgba(85,185,73,0.12), 0 24px 80px rgba(0,0,0,0.6);
    }}

    h1, h2, h3, label, .stMarkdown, .stTextInput label {{
      color: var(--text) !important;
    }}

    h1 {{
      color: var(--brand-green) !important;
      font-weight: 800 !important;
      letter-spacing: 0.3px;
    }}

    .subtitle {{
      color: var(--muted);
      margin-top: -10px;
      margin-bottom: 18px;
      font-size: 0.95rem;
    }}

    /* Inputs */
    .stTextInput > div > div {{
      border: 1px solid rgba(255,255,255,0.08);
      border-radius: 12px;
      background: #0D2B46;
    }}
    .stTextInput > div > div input {{
      color: var(--text);
    }}

    /* Buttons */
    .stButton>button, .stForm button[kind='formSubmit'] {{
      background: var(--brand-green);
      color: #0b1220;
      border: 0;
      padding: 0.6rem 1.1rem;
      border-radius: 12px;
      font-weight: 700;
      box-shadow: 0 8px 20px rgba(85,185,73,0.25), 0 0 0 3px rgba(85,185,73,0.15) inset;
    }}
    .stButton>button:hover, .stForm button[kind='formSubmit']:hover {{
      filter: brightness(1.05);
    }}
    .stButton>button:active, .stForm button[kind='formSubmit']:active {{
      filter: brightness(0.98);
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# Header
st.title("Welcome to the Future ✨")
st.markdown('<p class="subtitle">Tell me your name and I’ll say hello.</p>', unsafe_allow_html=True)

# Form so Enter submits
with st.form("greet_form", clear_on_submit=False):
    name = st.text_input("What’s your name?", placeholder="Your name")
    submitted = st.form_submit_button("Greet")

if submitted:
    st.success(f"Hello, {name.strip() or 'world'}!")
else:
    st.caption("Ready when you are.")
