import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "output"

def main():
    df = pd.read_excel(OUT / "compliance_report.xlsx")
    status_counts = df["Status"].value_counts()

    # Single chart, no explicit colors/styles
    plt.figure(figsize=(7, 5))
    status_counts.plot(kind="bar")
    plt.title("Overall Compliance Status")
    plt.xlabel("Status")
    plt.ylabel("Number of Controls")
    plt.tight_layout()
    plt.savefig(OUT / "dashboard.png")
    print("📊 Dashboard saved:", OUT / "dashboard.png")

if __name__ == "__main__":
    main()
