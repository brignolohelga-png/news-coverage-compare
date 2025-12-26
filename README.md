# News Source Coverage Comparison

Compares how different news outlets cover political risk themes using RSS headlines. Headlines are classified into themes using a keyword-based approach and aggregated by source.

## Outputs
- `outputs/source_theme_counts.csv` — counts of themes by source
- `outputs/source_theme_shares.csv` — within-source shares (coverage mix)
- `outputs/reports/report.md` — short markdown report
- `outputs/charts/*_top_themes.png` — charts per source

## How to run
1) Fetch:
`python src/fetch_rss_sources.py`

2) Classify:
`python src/classify_themes.py data/raw/headlines_by_source_*.csv`

3) Compare:
`python src/compare_sources.py data/processed/classified_*.csv`