from __future__ import annotations

import streamlit as st

from translations import T
from styles import load_css
from ui import render_welcome, render_sidebar, render_assessment, render_results
from demo_cases import DEMO_CASES


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="GlycoSense",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Apply the global interface styles.
# The theme and language are managed through Streamlit session state.
load_css(
    theme=st.session_state.get("theme", "dark"),
    language=st.session_state.get("language") or "en",
)


# ============================================================
# SESSION STATE
# ============================================================

DEFAULTS = {
    "language": None,
    "theme": "dark",
    "page": "welcome",
    "patient": {},
    "assessment": None,
    "demo_mode": False,
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ============================================================
# APPLICATION ROUTING
# ============================================================

if st.session_state.language is None:
    render_welcome()
    st.stop()

lang = st.session_state.language
txt = T[lang]

render_sidebar(txt)

if st.session_state.page == "assessment":
    render_assessment(txt, lang, DEMO_CASES)

elif st.session_state.page == "results":
    if st.session_state.assessment is None:
        st.session_state.page = "assessment"
        st.rerun()

    render_results(txt, lang, st.session_state.assessment)

else:
    st.session_state.page = "assessment"
    st.rerun()
