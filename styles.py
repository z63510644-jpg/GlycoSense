from __future__ import annotations

import streamlit as st


def load_css(theme: str = "dark", language: str = "en", **kwargs) -> None:
    """
    Load the GlycoSense interface styles.

    Compatible with a simple call:
        load_css()

    Optional:
        load_css(theme="light", language="ar")

    `theme` accepts "dark" or "light".
    `language` accepts "ar" or "en".
    Extra keyword arguments are ignored so this helper remains compatible
    with app versions that pass additional display settings.
    """
    theme = str(theme or "dark").strip().lower()
    language = str(language or "en").strip().lower()

    is_light = theme in {"light", "bright"}
    is_arabic = language.startswith("ar")

    if is_light:
        page_bg = "#F4F7FA"
        surface = "#FFFFFF"
        surface_soft = "#F8FAFC"
        text = "#172B3A"
        muted = "#64748B"
        border = "rgba(15, 45, 65, 0.10)"
        shadow = "0 12px 34px rgba(25, 55, 75, 0.07)"
        input_bg = "#FFFFFF"
    else:
        page_bg = "#081521"
        surface = "#102332"
        surface_soft = "#142B3B"
        text = "#EAF4F7"
        muted = "#9CB1BD"
        border = "rgba(170, 210, 220, 0.13)"
        shadow = "0 16px 42px rgba(0, 0, 0, 0.20)"
        input_bg = "#0D1D2A"

    direction = "rtl" if is_arabic else "ltr"
    align = "right" if is_arabic else "left"

    css = f"""
    <style>
    :root {{
        color-scheme: {"light" if is_light else "dark"};
        --gs-bg: {page_bg};
        --gs-surface: {surface};
        --gs-surface-soft: {surface_soft};
        --gs-text: {text};
        --gs-muted: {muted};
        --gs-border: {border};
        --gs-shadow: {shadow};
        --gs-input: {input_bg};
        --gs-teal: #19B6A4;
        --gs-cyan: #43D5E8;
        --gs-radius: 20px;
    }}

    html, body, [data-testid="stAppViewContainer"] {{
        background: var(--gs-bg);
        color: var(--gs-text);
        direction: {direction};
    }}

    [data-testid="stAppViewContainer"] {{
        background:
            radial-gradient(ellipse at 8% 0%, rgba(25,182,164,.10), transparent 34%),
            radial-gradient(ellipse at 94% 10%, rgba(67,213,232,.07), transparent 28%),
            var(--gs-bg);
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    [data-testid="stMain"] {{
        color: var(--gs-text);
    }}

    .block-container {{
        max-width: 1440px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }}

    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    label, [data-testid="stWidgetLabel"] p {{
        color: var(--gs-text);
        text-align: {align};
    }}

    h1, h2, h3, h4 {{
        color: var(--gs-text) !important;
        letter-spacing: -0.025em;
        text-align: {align};
    }}

    p, small, .stCaption {{
        color: var(--gs-muted);
    }}

    [data-testid="stVerticalBlockBorderWrapper"],
    [data-testid="stExpander"],
    [data-testid="stForm"],
    [data-testid="stMetric"] {{
        border: 1px solid var(--gs-border);
        border-radius: var(--gs-radius);
        background: var(--gs-surface);
        box-shadow: var(--gs-shadow);
    }}

    [data-testid="stMetric"] {{
        padding: 1rem 1.1rem;
    }}

    [data-testid="stMetricLabel"] {{
        color: var(--gs-muted) !important;
    }}

    [data-testid="stMetricValue"] {{
        color: var(--gs-text) !important;
        font-weight: 750;
    }}

    input, textarea, [data-baseweb="select"] > div {{
        background: var(--gs-input) !important;
        color: var(--gs-text) !important;
        border-color: var(--gs-border) !important;
        border-radius: 12px !important;
    }}

    [data-testid="stNumberInput"] button {{
        color: var(--gs-text) !important;
        background: var(--gs-surface-soft) !important;
        border-color: var(--gs-border) !important;
    }}

    .stButton > button,
    .stDownloadButton > button,
    [data-testid="stFormSubmitButton"] > button {{
        min-height: 2.75rem;
        border: 1px solid rgba(25,182,164,.34);
        border-radius: 13px;
        color: #FFFFFF;
        background: linear-gradient(115deg, #118F87 0%, #19B6A4 58%, #35C7D2 100%);
        font-weight: 700;
        letter-spacing: .01em;
        box-shadow: 0 7px 20px rgba(25,182,164,.17);
        transition: transform .18s ease, box-shadow .18s ease, filter .18s ease;
    }}

    .stButton > button:hover,
    .stDownloadButton > button:hover,
    [data-testid="stFormSubmitButton"] > button:hover {{
        transform: translateY(-2px);
        filter: brightness(1.06);
        box-shadow: 0 11px 26px rgba(25,182,164,.25);
    }}

    .stButton > button:active,
    .stDownloadButton > button:active {{
        transform: translateY(0) scale(.985);
    }}

    [data-testid="stSidebar"] {{
        background: var(--gs-surface);
        border-inline-end: 1px solid var(--gs-border);
    }}

    [data-testid="stSidebar"] > div:first-child {{
        background: transparent;
    }}

    [data-testid="stAlert"] {{
        border-radius: 14px;
    }}

    [data-testid="stPlotlyChart"] {{
        border-radius: 18px;
        overflow: hidden;
    }}

    hr {{
        border-color: var(--gs-border);
    }}

    a {{
        color: var(--gs-cyan) !important;
    }}

    /* Direction support for Arabic and English layouts. */
    [dir="rtl"] [data-testid="stMarkdownContainer"],
    [dir="rtl"] [data-testid="stWidgetLabel"] p {{
        text-align: right;
    }}

    [dir="ltr"] [data-testid="stMarkdownContainer"],
    [dir="ltr"] [data-testid="stWidgetLabel"] p {{
        text-align: left;
    }}

    @media (prefers-reduced-motion: reduce) {{
        *, *::before, *::after {{
            animation-duration: .01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: .01ms !important;
            scroll-behavior: auto !important;
        }}
    }}

    @media (max-width: 768px) {{
        .block-container {{
            padding-top: 1.1rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }}
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
