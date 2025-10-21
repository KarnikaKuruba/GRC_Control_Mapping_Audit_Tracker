import json
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
OUT = BASE / "output"
CONFIG = BASE / "mapping_config.json"

def load_mapping():
    with open(CONFIG, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    rules = cfg.get("rules", [])
    # Normalize for simple matching
    return [(r["keyword"].lower(), r["references"]) for r in rules]

def main():
    internal = pd.read_excel(DATA / "controls_internal.xlsx")

    mapping_rules = load_mapping()

    mapped_controls = []
    for _, row in internal.iterrows():
        ctrl_name = str(row.get("Control Name", "")).lower()
        status = row.get("Implementation Status", "Unknown")
        frameworks = set()

        for keyword, refs in mapping_rules:
            if keyword in ctrl_name:
                for r in refs:
                    frameworks.add(r)

        mapped_controls.append({
            "Control ID": row.get("Control ID", ""),
            "Control Name": row.get("Control Name", ""),
            "Mapped Frameworks": ", ".join(sorted(frameworks)) if frameworks else "Not Mapped",
            "Status": status,
            "Owner": row.get("Owner", ""),
            "Evidence": row.get("Evidence", ""),
        })

    df_mapped = pd.DataFrame(mapped_controls)
    OUT.mkdir(exist_ok=True, parents=True)
    df_mapped.to_excel(OUT / "compliance_report.xlsx", index=False)
    print("✅ Compliance report generated:", OUT / "compliance_report.xlsx")

if __name__ == "__main__":
    main()
