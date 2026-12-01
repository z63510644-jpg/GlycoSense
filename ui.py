from __future__ import annotations
import streamlit as st
import plotly.graph_objects as go
from translations import T
from assessment_service import assess, validate
from report import build_pdf

def render_welcome():
    st.markdown('<div class="gs-hero"><div class="gs-eyebrow">SMART HEALTH INDICATORS</div><div class="gs-title">GlycoSense</div><p class="gs-muted">A thoughtful, educational experience for exploring diabetes-related health indicators.</p></div>', unsafe_allow_html=True)
    st.write("")
    c1, c2, c3 = st.columns([1,2,1])
    with c2:
        st.markdown("### Choose your language · اختر لغتك")
        lang = st.radio("Language / اللغة", ["English", "العربية"], horizontal=True, label_visibility="collapsed")
        if st.button("Continue  →" if lang == "English" else "متابعة  ←", use_container_width=True, type="primary"):
            st.session_state.language = "en" if lang == "English" else "ar"
            st.session_state.page = "assessment"
            st.rerun()
        st.caption("Educational demonstration only · تجربة تعليمية فقط")

def render_sidebar(txt):
    with st.sidebar:
        st.markdown("## ✦ GlycoSense")
        st.caption(txt["tagline"])
        st.divider()
        page = st.radio("Navigation", [txt["assessment"], txt["results"]], index=0 if st.session_state.page=="assessment" else 1)
        st.session_state.page = "assessment" if page == txt["assessment"] else "results"
        st.divider()
        st.markdown(f"**{txt['theme']}**")
        theme = st.segmented_control("Theme", ["Dark", "Light"], default="Dark" if st.session_state.theme=="dark" else "Light", label_visibility="collapsed")
        if theme:
            st.session_state.theme = theme.lower()
            st._config.set_option("theme.base", theme.lower())
        language = st.selectbox(txt["switch_language"], ["English", "العربية"], index=0 if st.session_state.language=="en" else 1)
        new_lang = "en" if language == "English" else "ar"
        if new_lang != st.session_state.language:
            st.session_state.language = new_lang
            st.rerun()
        if st.button(txt["new_assessment"], use_container_width=True):
            st.session_state.patient = {}
            st.session_state.assessment = None
            st.session_state.demo_mode = False
            st.session_state.page = "assessment"
            st.rerun()

def render_assessment(txt, lang, demo_cases):
    st.markdown(f'<div class="gs-eyebrow">01 / GLYCOSENSE</div><h1>{txt["assessment"]}</h1>', unsafe_allow_html=True)
    with st.expander("✦ " + txt["demo"], expanded=False):
        st.caption(txt["demo_hint"])
        names = list(demo_cases.keys())
        selected = st.selectbox(txt["select_demo"], [txt["none"]] + names)
        if selected != txt["none"]:
            st.session_state.patient = dict(demo_cases[selected])
            st.session_state.demo_mode = True
            st.success(txt["demo_loaded"])
            st.rerun()

    data = st.session_state.patient
    with st.form("patient_form", clear_on_submit=False):
        st.markdown(f"### {txt['patient_details']}")
        c1, c2 = st.columns(2)
        age = c1.number_input(txt["age"], min_value=18, max_value=110, value=int(data.get("age", 18)), step=1)
        family = c2.selectbox(txt["family"], [False, True], index=1 if data.get("family_history", False) else 0,
                              format_func=lambda x: txt["yes"] if x else txt["no"])
        st.markdown(f"### {txt['medical']}")
        c1, c2 = st.columns(2)
        glucose = c1.number_input(txt["glucose"]+" (mg/dL)", min_value=40.0, max_value=500.0, value=float(data.get("glucose", 90.0)), step=1.0)
        bmi = c2.number_input(txt["bmi"]+" (kg/m²)", min_value=10.0, max_value=80.0, value=float(data.get("bmi", 22.0)), step=.1)
        c1, c2 = st.columns(2)
        systolic = c1.number_input(txt["bp"]+" (mmHg)", min_value=60, max_value=260, value=int(data.get("systolic", 110)), step=1)
        activity = c2.selectbox(txt["activity"], ["adequate", "low"], index=1 if data.get("activity")=="low" else 0,
                                format_func=lambda x: txt["activity_ok"] if x=="adequate" else txt["activity_low"])
        smoking = st.selectbox(txt["smoking"], [False, True], index=1 if data.get("smoking", False) else 0,
                               format_func=lambda x: txt["yes"] if x else txt["no"])
        submitted = st.form_submit_button("✦  "+txt["analyze"], use_container_width=True, type="primary")
    c1, c2 = st.columns([1,4])
    with c1:
        if st.button(txt["clear"], use_container_width=True):
            st.session_state.patient = {}
            st.session_state.assessment = None
            st.session_state.demo_mode = False
            st.rerun()
    if submitted:
        payload = {"age":age, "glucose":glucose, "bmi":bmi, "systolic":systolic,
                   "family_history":family, "activity":activity, "smoking":smoking}
        errors = validate(payload)
        if errors:
            st.error(txt["required"])
        else:
            with st.spinner("Processing indicators..." if lang=="en" else "جارٍ معالجة المؤشرات..."):
                st.session_state.patient = payload
                st.session_state.assessment = assess(payload)
                st.session_state.page = "results"
            st.rerun()
    st.info(txt["disclaimer"])

def render_results(txt, lang, result):
    st.markdown(f'<div class="gs-eyebrow">02 / INSIGHTS</div><h1>{txt["results"]}</h1>', unsafe_allow_html=True)
    score, band = result["score"], result["band"]
    label = txt[band]
    color = "#27c9bd" if band=="low" else "#e5ae54" if band=="moderate" else "#e17d78"
    left, right = st.columns([1,1.5])
    with left:
        st.markdown(f'<div class="gs-card"><div class="gs-eyebrow">{txt["score"]}</div><div class="gs-score" style="color:{color}">{score}<span style="font-size:1.3rem">/100</span></div><h3>{label}</h3><p class="gs-muted">{txt["score_note"]}</p></div>', unsafe_allow_html=True)
    with right:
        fig = go.Figure(go.Indicator(mode="gauge+number", value=score, number={"suffix":"/100"},
             gauge={"axis":{"range":[0,100]}, "bar":{"color":color}, "bgcolor":"rgba(130,150,170,.12)",
                    "steps":[{"range":[0,25],"color":"rgba(39,201,189,.12)"},{"range":[25,50],"color":"rgba(229,174,84,.12)"},{"range":[50,100],"color":"rgba(225,125,120,.12)"}]}))
        fig.update_layout(height=230, margin=dict(l=20,r=20,t=25,b=10), paper_bgcolor="rgba(0,0,0,0)", font_color="gray")
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})
    st.markdown("### "+txt["indicators"])
    d = result["data"]
    cols = st.columns(4)
    metrics = [(txt["glucose_label"],f'{d["glucose"]:.0f} mg/dL'),(txt["bmi_label"],f'{d["bmi"]:.1f}'),(txt["bp_label"],f'{d["systolic"]} mmHg'),(txt["age_label"],str(d["age"]))]
    for col,(label,value) in zip(cols,metrics):
        col.metric(label,value)
    st.markdown("### "+txt["factors"])
    factor_labels = {"glucose":"factor_glucose","bmi":"factor_bmi","systolic":"factor_bp","family":"factor_family","activity":"factor_activity","smoking":"factor_smoking"}
    if result["factors"]:
        for factor in result["factors"]:
            st.write("• "+txt[factor_labels[factor]])
    else:
        st.write(txt["factor_none"])
    plan_key = "plan_low" if band=="low" else "plan_mid" if band=="moderate" else "plan_high"
    st.markdown("### "+txt["plan"])
    st.markdown(f'<div class="gs-card">{txt[plan_key]}</div>', unsafe_allow_html=True)
    st.markdown("### "+txt["whatif"])
    st.caption(txt["whatif_note"])
    w1,w2 = st.columns(2)
    new_glucose = w1.slider(txt["glucose_label"]+" · mg/dL",40,250,int(d["glucose"]))
    new_bmi = w2.slider(txt["bmi_label"],10.0,50.0,float(d["bmi"]),step=.1)
    sim_data = dict(d, glucose=new_glucose, bmi=new_bmi)
    sim = assess(sim_data)
    st.metric(txt["score"]+" · What-if", f'{sim["score"]}/100', delta=sim["score"]-score)
    pdf = build_pdf(result, lang, txt)
    st.download_button("↓  "+txt["download"], data=pdf, file_name="GlycoSense_Report.pdf",
                       mime="application/pdf", use_container_width=True)
    st.caption(txt["disclaimer"])
    if st.button("←  "+txt["back"], use_container_width=True):
        st.session_state.page = "assessment"
        st.rerun()
