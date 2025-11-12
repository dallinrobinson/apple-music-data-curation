from __future__ import annotations
import argparse, os
import pandas as pd
import numpy as np
from dateutil import parser as dparser
from src.apple_rss import fetch_many

def build(countries: list[str], limit: int, save_path: str | None = None):
    print(f"[1/3] Fetching Apple RSS for {countries} (limit={limit})...")
    df = fetch_many(countries, limit=limit)
    if df.empty:
        raise RuntimeError("No data returned from Apple RSS.")
    print(f"    Retrieved {len(df)} rows.")

    print("[2/3] Engineering features...")
    # Parse release_date as **UTC-aware** datetimes
    dt = pd.to_datetime(df['release_date'], errors='coerce', utc=True)

    # Year is fine directly from tz-aware datetimes
    df['release_year'] = dt.dt.year

    # Use a UTC-aware "now" so both sides match
    now_utc = pd.Timestamp.now(tz='UTC')
    df['days_since_release'] = (now_utc - dt).dt.days

    # Basic text/derived features
    df['title_len']  = df['title'].fillna('').str.len()
    df['artist_len'] = df['artist_name'].fillna('').str.len()
    df['num_genres'] = df['genres'].fillna('').apply(
        lambda s: 0 if not s else len([x for x in s.split(',') if x.strip()])
    )

    # Ensure numeric dtypes
    for c in ['rank','release_year','days_since_release','title_len','artist_len','num_genres']:
        df[c] = pd.to_numeric(df[c], errors='coerce')

    # Drop dupes
    df = df.drop_duplicates(subset=['country','apple_song_id','rank'])


    print("[3/3] Saving...")
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        df.to_csv(save_path, index=False)
        print(f"✅ Saved {len(df)} rows to {save_path}")
    else:
        print(df.head())
    return df

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--countries", nargs="+", default=["us","gb","br","mx","de","fr","jp","in"])
    ap.add_argument("--limit", type=int, default=100)
    ap.add_argument("--save", type=str, default="data/processed/apple_top_songs.csv")
    args = ap.parse_args()
    build(args.countries, args.limit, args.save)
