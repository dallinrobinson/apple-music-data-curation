from __future__ import annotations
import requests, pandas as pd

BASE = "https://rss.applemarketingtools.com/api/v2/{country}/music/most-played/{limit}/songs.json"

def fetch_top_songs(country: str = "us", limit: int = 100) -> pd.DataFrame:
    url = BASE.format(country=country.lower(), limit=int(limit))
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    js = r.json()
    items = js.get("feed", {}).get("results", []) or []
    rows = []
    for rank, it in enumerate(items, start=1):
        rows.append({
            "country": country.lower(),
            "rank": rank,
            "apple_song_id": it.get("id"),
            "title": it.get("name"),
            "artist_name": it.get("artistName"),
            "release_date": it.get("releaseDate"),
            "artist_url": it.get("artistUrl"),
            "apple_url": it.get("url"),
            "genres": ", ".join([g.get("name","") for g in it.get("genres", []) if isinstance(g, dict)]),
            "content_advisory": it.get("contentAdvisoryRating", ""),
        })
    return pd.DataFrame(rows)

def fetch_many(countries: list[str], limit: int = 100) -> pd.DataFrame:
    frames = []
    for c in countries:
        try:
            frames.append(fetch_top_songs(c, limit=limit))
        except Exception as e:
            print(f"[warn] {c} failed: {e}")
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame([])
