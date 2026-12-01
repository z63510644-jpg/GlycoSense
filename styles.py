import streamlit as st

def load_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Cairo:wght@400;500;600;700;800&display=swap');
    :root { --gs-accent:#27c9bd; --gs-cyan:#61dce5; }
    .stApp { background: radial-gradient(ellipse at 15% 0%, rgba(39,201,189,.10), transparent 38%), var(--background-color); }
    html, body, [class*="css"] { font-family: 'DM Sans','Cairo',sans-serif; }
    .block-container { max-width: 1280px; padding-top: 2rem; padding-bottom: 3rem; }
    .gs-hero { padding: 2.2rem; border:1px solid rgba(39,201,189,.25); border-radius:26px;
      background:linear-gradient(135deg,rgba(39,201,189,.13),rgba(97,220,229,.035)); animation:rise .8s ease both; }
    .gs-eyebrow { color:var(--gs-accent); font-size:.78rem; letter-spacing:.16em; font-weight:700; text-transform:uppercase; }
    .gs-title { font-size:clamp(2rem,5vw,3.6rem); line-height:1.08; font-weight:800; margin:.65rem 0; }
    .gs-muted { opacity:.72; line-height:1.7; }
    .gs-card { border:1px solid rgba(128,160,180,.20); border-radius:20px; padding:1.15rem 1.25rem;
      background:rgba(120,150,170,.055); animation:rise .55s ease both; }
    .gs-score { font-size:4.5rem; font-weight:800; line-height:1; letter-spacing:-.06em; }
    div.stButton > button, div.stDownloadButton > button { border-radius:13px; min-height:2.8rem; font-weight:700;
      border:1px solid rgba(39,201,189,.45); transition:transform .18s ease,box-shadow .18s ease,filter .18s ease; }
    div.stButton > button:hover, div.stDownloadButton > button:hover { transform:translateY(-2px); box-shadow:0 8px 24px rgba(39,201,189,.18); filter:brightness(1.08); }
    div.stButton > button:active { transform:scale(.98); }
    input, textarea, [data-baseweb="select"] > div { border-radius:12px !important; }
    div[data-testid="stMetric"] { border:1px solid rgba(128,160,180,.2); border-radius:16px; padding:1rem; background:rgba(120,150,170,.05); }
    @keyframes rise { from {opacity:0; transform:translateY(14px)} to {opacity:1; transform:translateY(0)} }
    @media (prefers-reduced-motion: reduce) { *,*::before,*::after {animation:none!important;transition:none!important;scroll-behavior:auto!important;} }
    </style>
    """, unsafe_allow_html=True)
