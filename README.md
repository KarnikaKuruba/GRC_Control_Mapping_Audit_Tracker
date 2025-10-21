# GRC Control Mapping & Audit Tracker (NIST CSF + ISO 27001) — Enhanced

Python + Excel + Streamlit system to map internal controls to **NIST CSF** and **ISO 27001 Annex A**, detect gaps, and generate audit-ready dashboards.

## Features
- **JSON-driven mapping rules** (`mapping_config.json`) — no code edits needed
- **Streamlit web app** (`app.py`) for uploads, mapping, charts, and downloads
- CLI scripts for batch: `scripts/map_controls.py`, `scripts/generate_dashboard.py`
- Excel output (**compliance_report.xlsx**) and chart (**dashboard.png**)

## Structure
```
GRC_Control_Mapping_Audit_Tracker_Enhanced/
├── app.py
├── mapping_config.json
├── data/
│   ├── controls_internal.xlsx
│   ├── nist_csf_controls.xlsx
│   └── iso_27001_annexA.xlsx
├── output/
├── scripts/
│   ├── map_controls.py
│   └── generate_dashboard.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Quickstart
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt

# Run Streamlit app
streamlit run app.py

# Or run batch scripts
python scripts/map_controls.py
python scripts/generate_dashboard.py
```

## Edit Mapping (No Code)
Update `mapping_config.json` to add keywords and framework references:
```json
{
  "version": "1.0",
  "rules": [
    { "keyword": "password", "references": ["PR.AC-1", "A.9.2.1"] },
    { "keyword": "patch", "references": ["DE.AE-1", "A.12.6.1"] }
  ]
}
```

---
© 2025 Karnika Kuruba. MIT License.
