# GlycoSense

A new, standalone Python + Streamlit educational assessment application.

## Features
- Welcome screen with Arabic/English selection
- Light/Dark appearance preference
- Patient indicator entry and synthetic demo profiles
- Transparent educational rule-based score
- Interactive results gauge and What-if explorer
- PDF report generation
- Basic automated tests

## Important medical limitation
This application is an educational software demonstration. Its scoring rules are invented for software demonstration and are **not clinically validated**. The score is not a probability, diagnosis, screening recommendation, or substitute for a qualified healthcare professional. Do not use it to make medical decisions.

The illustrative bands and rules must be reviewed by qualified clinical experts before any real-world health use.

## Run
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Tests
```bash
pytest -q
```

## Project structure
- `app.py`: application entry point and session state
- `assessment_service.py`: input validation and transparent demo scoring
- `demo_cases.py`: synthetic demo profiles
- `translations.py`: bilingual interface strings
- `components/`: UI and CSS
- `report.py`: PDF generation
- `tests/`: automated checks

## Arabic PDF note
The basic PDF currently prioritizes readable English-safe output. For high-quality Arabic shaping and embedded Arabic fonts, add `arabic-reshaper`, `python-bidi`, and a licensed Arabic TTF font, then configure ReportLab paragraph shaping before production release.
