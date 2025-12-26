import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import ast

def main(in_path: str):
    df = pd.read_csv(in_path)

    # convert themes column to lists
    def to_list(x):
        if isinstance(x, list):
            return x
        if isinstance(x, str):
            try:
                return ast.literal_eval(x)
            except Exception:
                return []
        return []

    df["themes"] = df["themes"].apply(to_list)

    exploded = df.explode("themes")
    exploded = exploded[exploded["themes"].notna() & (exploded["themes"] != "")]

    # count themes by source
    counts = (
        exploded.groupby(["source", "themes"])
        .size()
        .reset_index(name="count")
        .sort_values(["source", "count"], ascending=[True, False])
    )

    out_dir = Path("outputs")
    charts_dir = out_dir / "charts"
    reports_dir = out_dir / "reports"
    charts_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)

    counts.to_csv(out_dir / "source_theme_counts.csv", index=False, encoding="utf-8")

    # make one chart per source
    for source in counts["source"].unique():
        s = counts[counts["source"] == source].copy()
        s = s.sort_values("count", ascending=False).head(10)

        plt.figure()
        plt.bar(s["themes"], s["count"])
        plt.title(f"Top themes covered by {source}")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.savefig(charts_dir / f"{source}_top_themes.png", dpi=150)
        plt.close()

    totals = counts.groupby("source")["count"].sum().reset_index(name="total")
    merged = counts.merge(totals, on="source")
    merged["share"] = merged["count"] / merged["total"]
    merged.to_csv(out_dir / "source_theme_shares.csv", index=False, encoding="utf-8")

    # report
    report = []
    report.append("# News Source Coverage Comparison")
    report.append("")
    report.append(f"Input file: `{in_path}`")
    report.append("")
    report.append("This report compares how different news sources cover political risk themes based on RSS headlines.")
    report.append("")
    report.append("## Top themes by source (counts)")
    report.append("")

    for source in merged["source"].unique():
        report.append(f"### {source}")
        top = merged[merged["source"] == source].sort_values("count", ascending=False).head(5)
        for _, r in top.iterrows():
            report.append(f"- {r['themes']}: {int(r['count'])} headlines ({r['share']:.0%} of that source's themed headlines)")
        report.append("")

    out_path = reports_dir / "report.md"
    out_path.write_text("\n".join(report), encoding="utf-8")
    print("Saved:")
    print(f"- outputs/source_theme_counts.csv")
    print(f"- outputs/source_theme_shares.csv")
    print(f"- outputs/reports/report.md")
    print(f"- outputs/charts/*_top_themes.png")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python src\\compare_sources.py data\\processed\\classified_*.csv")
    main(sys.argv[1])