import io
import json
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from pathlib import Path

# Single-plot charts, no explicit colors or styles
BASE = Path(__file__).resolve().parent
OUT = BASE / "output"
DATA = BASE / "data"
CONFIG = BASE / "mapping_config.json"

st.set_page_config(page_title="GRC Control Mapping & Audit Tracker", layout="wide")

st.title("GRC Control Mapping & Audit Tracker (NIST CSF + ISO 27001)")

st.markdown("""Upload your Excel files (optional), or use the included samples from the **data/** folder.
Then map controls to frameworks and generate an audit-ready report.
""")

# --- File inputs ---
col1, col2, col3 = st.columns(3)

with col1:
    uploaded_internal = st.file_uploader("Upload controls_internal.xlsx", type=["xlsx"])
with col2:
    uploaded_nist = st.file_uploader("Upload nist_csf_controls.xlsx (optional)", type=["xlsx"])
with col3:
    uploaded_iso = st.file_uploader("Upload iso_27001_annexA.xlsx (optional)", type=["xlsx"])

# Load data (use uploaded or defaults)
if uploaded_internal:
    internal = pd.read_excel(uploaded_internal)
else:
    internal = pd.read_excel(DATA / "controls_internal.xlsx")

# Optional references (not used by baseline keyword mapping but displayed for context)
nist = pd.read_excel(uploaded_nist) if uploaded_nist else pd.read_excel(DATA / "nist_csf_controls.xlsx")
iso = pd.read_excel(uploaded_iso) if uploaded_iso else pd.read_excel(DATA / "iso_27001_annexA.xlsx")

# Load mapping config
with open(CONFIG, "r", encoding="utf-8") as f:
    cfg = json.load(f)
rules = cfg.get("rules", [])

st.subheader("Mapping Rules (from mapping_config.json)")
st.dataframe(pd.DataFrame(rules))

# --- Map controls ---
def map_controls(df_internal, rules):
    mapped_rows = []
    for _, row in df_internal.iterrows():
        ctrl_name = str(row.get("Control Name", "")).lower()
        status = row.get("Implementation Status", "Unknown")
        frameworks = set()
        for r in rules:
            key = r.get("keyword", "").lower()
            refs = r.get("references", [])
            if key and key in ctrl_name:
                for ref in refs:
                    frameworks.add(ref)
        mapped_rows.append({
            "Control ID": row.get("Control ID", ""),
            "Control Name": row.get("Control Name", ""),
            "Mapped Frameworks": ", ".join(sorted(frameworks)) if frameworks else "Not Mapped",
            "Status": status,
            "Owner": row.get("Owner", ""),
            "Evidence": row.get("Evidence", ""),
        })
    return pd.DataFrame(mapped_rows)

if st.button("Run Mapping"):
    df_mapped = map_controls(internal, rules)
    st.success("Mapping completed.")
    st.dataframe(df_mapped, use_container_width=True)

    # Chart
    status_counts = df_mapped["Status"].value_counts()
    fig = plt.figure(figsize=(7, 5))
    status_counts.plot(kind="bar")
    plt.title("Overall Compliance Status")
    plt.xlabel("Status")
    plt.ylabel("Number of Controls")
    plt.tight_layout()
    st.pyplot(fig)

    # Export Excel
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df_mapped.to_excel(writer, index=False, sheet_name="Compliance Report")
    st.download_button("Download compliance_report.xlsx", data=buffer.getvalue(), file_name="compliance_report.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

    # Optional: Save to output directory
    OUT.mkdir(exist_ok=True, parents=True)
    df_mapped.to_excel(OUT / "compliance_report.xlsx", index=False)
    st.caption(f"Saved to {OUT / 'compliance_report.xlsx'} as well.")

st.info("Tip: Edit mapping rules in mapping_config.json to add new keywords and framework references without changing code.")
