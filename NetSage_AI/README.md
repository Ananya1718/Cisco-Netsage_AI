# NetSage AI

AI-assisted Cisco-style network troubleshooting with deterministic checks and human review.

## Current components
- `data/cases.csv` — 32 structured troubleshooting cases
- `prompts/` — diagnosis prompt and worked examples
- `checker/rule_checker.py` — deterministic evidence checks
- `dashboard/app.py` — Streamlit dashboard
- `logs/responsible_ai_log.csv` — human-review log
- `tests/` — basic dataset test

## Run
```powershell
python -m pip install -r requirements.txt
python checker/rule_checker.py data/cases.csv
python -m pytest
streamlit run dashboard/app.py
```

The AI component must be connected only after evidence handling and validation are working.
