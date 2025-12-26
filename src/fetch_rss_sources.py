import pandas as pd
import feedparser
from pathlib import Path
from datetime import datetime, timezone

# sources
SOURCES = {
    "BBC_World": "http://feeds.bbci.co.uk/news/world/rss.xml",
    "AlJazeera_All": "https://www.aljazeera.com/xml/rss/all.xml",
    "Reuters_World": "https://feeds.reuters.com/Reuters/worldNews",
    "NYT_World": "https://rss.nytimes.com/services/xml/rss/nyt/World.xml",
    "Guardian_World": "https://www.theguardian.com/world/rss",
}

def main():
    rows = []
    for source_name, url in SOURCES.items():
        feed = feedparser.parse(url)
        for entry in feed.entries:
            title = (entry.get("title") or "").strip()
            link = entry.get("link") or ""
            published = entry.get("published") or entry.get("updated") or ""

            rows.append({
                "source": source_name,
                "title": title,
                "link": link,
                "published_raw": published,
                "fetched_utc": datetime.now(timezone.utc).isoformat(),
            })

    df = pd.DataFrame(rows).drop_duplicates(subset=["source", "title"])
    out_dir = Path("data/raw")
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M")
    out_path = out_dir / f"headlines_by_source_{stamp}.csv"
    df.to_csv(out_path, index=False, encoding="utf-8")
    print(f"Saved {len(df)} headlines to {out_path}")

if __name__ == "__main__":
    main()