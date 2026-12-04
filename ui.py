from __future__ import annotations

import streamlit as st
import plotly.graph_objects as go

from assessment_service import assess, validate
from report import build_pdf


INPUT_DEFAULTS = {
    "input_age": 18,
    "input_glucose": 90.0,
    "input_bmi": 22.0,
    "input_systolic": 110,
    "input_diastolic": 70,
    "input_family": False,
    "input_activity": "adequate",
    "input_smoking": False,
}


def _ensure_input_state():
    for key, value in INPUT_DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = value


def _reset_inputs():
    for key, value in INPUT_DEFAULTS.items():
        st.session_state[key] = value
    st.session_state.patient = {}
    st.session_state.assessment = None
    st.session_state.demo_mode = False


def render_welcome():
    from translations import T
    # Language selection is deliberately independent from all assessment widgets.
    st.markdown(
        '<div class="gs-hero"><div class="gs-eyebrow">SMART HEALTH INDICATORS</div>'
        '<div class="gs-title">GlycoSense</div>'
        '<p class="gs-muted">A thoughtful, educational experience for exploring health indicators.</p></div>',
        unsafe_allow_html=True,
    )
    st.write("")
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        st.markdown("### Choose your language · اختر لغتك")
        lang = st.radio(
            "Language / اللغة", ["English", "العربية"], horizontal=True,
            label_visibility="collapsed", key="welcome_language",
        )
        if st.button("Continue  →" if lang == "English" else "متابعة  ←",
                     use_container_width=True, type="primary", key="welcome_continue"):
            st.session_state.language = "en" if lang == "English" else "ar"
            st.session_state.page = "assessment"
            st.rerun()
        st.caption("Educational demonstration only · تجربة تعليمية فقط")


def render_sidebar(txt):
    with st.sidebar:
        st.markdown("## ✦ GlycoSense")
        st.caption(txt["tagline"])
        st.divider()
        selected_page = st.radio(
            txt["navigation"], ["assessment", "results"],
            index=0 if st.session_state.page == "assessment" else 1,
            format_func=lambda value: txt[value], key="navigation_choice",
        )
        st.session_state.page = selected_page
        st.divider()
        st.markdown(f"**{txt['theme']}**")
        theme = st.selectbox(
            txt["theme"], ["dark", "light"],
            index=0 if st.session_state.theme == "dark" else 1,
            format_func=lambda value: txt[value], key="theme_choice",
            label_visibility="collapsed",
        )
        if theme != st.session_state.theme:
            st.session_state.theme = theme
            st.rerun()

        language_options = [txt["language_en"], txt["language_ar"]]
        selected_language = st.selectbox(
            txt["switch_language"], language_options,
            index=0 if st.session_state.language == "en" else 1,
            key="language_choice",
        )
        new_lang = "en" if selected_language == txt["language_en"] else "ar"
        if new_lang != st.session_state.language:
            st.session_state.language = new_lang
            st.rerun()

        if st.button(txt["new_assessment"], use_container_width=True, key="new_assessment"):
            _reset_inputs()
            st.session_state.page = "assessment"
            st.rerun()


def render_assessment(txt, lang, demo_cases):
    _ensure_input_state()
    st.markdown(f'<div class="gs-eyebrow">01 / GLYCOSENSE</div><h1>{txt["assessment"]}</h1>',
                unsafe_allow_html=True)

    with st.expander("✦ " + txt["demo"], expanded=False):
        st.caption(txt["demo_hint"])
        demo_names = list(demo_cases.keys())
        demo_labels = {
            "Lower indicator range": txt["demo_low"],
            "Intermediate indicator range": txt["demo_mid"],
            "Higher indicator range": txt["demo_high"],
        }
        selected_demo = st.selectbox(
            txt["select_demo"], [txt["none"]] + demo_names,
            format_func=lambda name: txt["none"] if name == txt["none"] else demo_labels.get(name, name),
            key="demo_profile_choice",
        )
        if selected_demo == txt["none"]:
            st.session_state.loaded_demo_name = None
        if selected_demo != txt["none"] and st.session_state.get("loaded_demo_name") != selected_demo:
            profile = dict(demo_cases[selected_demo])
            st.session_state.loaded_demo_name = selected_demo
            for source, target in (
                ("age", "input_age"), ("glucose", "input_glucose"), ("bmi", "input_bmi"),
                ("systolic", "input_systolic"), ("diastolic", "input_diastolic"),
                ("family_history", "input_family"), ("activity", "input_activity"),
                ("smoking", "input_smoking"),
            ):
                st.session_state[target] = profile.get(source, INPUT_DEFAULTS[target])
            st.session_state.patient = profile
            st.session_state.demo_mode = True
            st.success(txt["demo_loaded"])
            st.rerun()

    st.markdown(f"### {txt['patient_details']}")
    c1, c2 = st.columns(2)
    c1.number_input(txt["age"], min_value=18, max_value=120, step=1, key="input_age")
    c2.selectbox(
        txt["family"], [False, True],
        format_func=lambda value: txt["yes"] if value else txt["no"], key="input_family",
    )

    st.markdown(f"### {txt['medical']}")
    c1, c2 = st.columns(2)
    c1.number_input(txt["glucose"] + " (mg/dL)", min_value=40.0, max_value=600.0,
                    step=1.0, key="input_glucose")
    c2.number_input(txt["bmi"] + " (kg/m²)", min_value=10.0, max_value=80.0,
                    step=0.1, key="input_bmi")
    c1, c2 = st.columns(2)
    c1.number_input(txt["bp"] + " (mmHg)", min_value=70, max_value=250,
                    step=1, key="input_systolic")
    c2.number_input(txt["diastolic"] + " (mmHg)", min_value=40, max_value=150,
                    step=1, key="input_diastolic")
    c1, c2 = st.columns(2)
    c1.selectbox(
        txt["activity"], ["adequate", "low"],
        format_func=lambda value: txt["activity_ok"] if value == "adequate" else txt["activity_low"],
        key="input_activity",
    )
    c2.selectbox(
        txt["smoking"], [False, True],
        format_func=lambda value: txt["yes"] if value else txt["no"], key="input_smoking",
    )

    submitted = st.button("✦  " + txt["analyze"], use_container_width=True,
                          type="primary", key="analyze_assessment")
    c1, c2 = st.columns([1, 4])
    with c1:
        if st.button(txt["clear"], use_container_width=True, key="clear_assessment"):
            _reset_inputs()
            st.rerun()

    if submitted:
        payload = {
            "age": st.session_state.input_age,
            "glucose": st.session_state.input_glucose,
            "bmi": st.session_state.input_bmi,
            "systolic": st.session_state.input_systolic,
            "diastolic": st.session_state.input_diastolic,
            "family_history": st.session_state.input_family,
            "activity": st.session_state.input_activity,
            "smoking": st.session_state.input_smoking,
        }
        errors = validate(payload)
        if errors:
            for error in errors:
                message_key = f"validation_{error}"
                st.error(txt.get(message_key, txt["validation_generic"]))
        else:
            with st.spinner("Processing indicators..." if lang == "en" else "جارٍ معالجة المؤشرات..."):
                st.session_state.patient = payload
                st.session_state.assessment = assess(payload)
                st.session_state.page = "results"
            st.rerun()

    st.info(txt["disclaimer"])
    st.divider()
    st.caption(txt["footer"])


def render_results(txt, lang, result):
    st.markdown(f'<div class="gs-eyebrow">02 / INSIGHTS</div><h1>{txt["results"]}</h1>',
                unsafe_allow_html=True)
    score, band = result["score"], result["band"]
    label = txt[band]
    color = "#27c9bd" if band == "low" else "#e5ae54" if band == "moderate" else "#e17d78"
    left, right = st.columns([1, 1.5])
    with left:
        st.markdown(
            f'<div class="gs-card"><div class="gs-eyebrow">{txt["score"]}</div>'
            f'<div class="gs-score" style="color:{color}">{score}'
            f'<span style="font-size:1.3rem">/100</span></div><h3>{label}</h3>'
            f'<p class="gs-muted">{txt["score_note"]}</p></div>', unsafe_allow_html=True,
        )
    with right:
        fig = go.Figure(go.Indicator(
            mode="gauge+number", value=score, number={"suffix": "/100"},
            gauge={"axis": {"range": [0, 100]}, "bar": {"color": color},
                   "bgcolor": "rgba(130,150,170,.12)",
                   "steps": [{"range": [0, 25], "color": "rgba(39,201,189,.12)"},
                             {"range": [25, 50], "color": "rgba(229,174,84,.12)"},
                             {"range": [50, 100], "color": "rgba(225,125,120,.12)"}]},
        ))
        fig.update_layout(height=230, margin=dict(l=20, r=20, t=25, b=10),
                          paper_bgcolor="rgba(0,0,0,0)", font_color="gray")
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.markdown("### " + txt["indicators"])
    data = result["data"]
    cols = st.columns(5)
    metrics = [
        (txt["glucose_label"], f'{data["glucose"]:.0f} mg/dL'),
        (txt["bmi_label"], f'{data["bmi"]:.1f}'),
        (txt["bp_label"], f'{data["systolic"]} mmHg'),
        (txt["diastolic_label"], f'{data.get("diastolic", "—")} mmHg'),
        (txt["age_label"], str(data["age"])),
    ]
    for col, (metric_label, value) in zip(cols, metrics):
        col.metric(metric_label, value)

    st.markdown("### " + txt["factors"])
    factor_labels = {
        "glucose": "factor_glucose", "bmi": "factor_bmi", "systolic": "factor_bp",
        "family": "factor_family", "activity": "factor_activity", "smoking": "factor_smoking",
    }
    if result["factors"]:
        for factor in result["factors"]:
            st.write("• " + txt[factor_labels[factor]])
    else:
        st.write(txt["factor_none"])

    plan_key = "plan_low" if band == "low" else "plan_mid" if band == "moderate" else "plan_high"
    st.markdown("### " + txt["plan"])
    st.markdown(f'<div class="gs-card">{txt[plan_key]}</div>', unsafe_allow_html=True)
    st.markdown("### " + txt["whatif"])
    st.caption(txt["whatif_note"])
    w1, w2 = st.columns(2)
    new_glucose = w1.slider(txt["glucose_label"] + " · mg/dL", 40, 250,
                            int(data["glucose"]), key="whatif_glucose")
    new_bmi = w2.slider(txt["bmi_label"], 10.0, 50.0, float(data["bmi"]),
                        step=0.1, key="whatif_bmi")
    sim_data = dict(data, glucose=new_glucose, bmi=new_bmi)
    sim = assess(sim_data)
    st.metric(txt["score"] + " · What-if", f'{sim["score"]}/100',
              delta=sim["score"] - score)

    pdf = build_pdf(result, lang, txt)
    st.download_button("↓  " + txt["download"], data=pdf,
                       file_name="GlycoSense_Report.pdf", mime="application/pdf",
                       use_container_width=True)
    st.caption(txt["disclaimer"])
    st.divider()
    st.caption(txt["footer"])
    if st.button("←  " + txt["back"], use_container_width=True, key="back_to_assessment"):
        st.session_state.page = "assessment"
        st.rerun()
