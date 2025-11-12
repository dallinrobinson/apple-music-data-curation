import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

Path("figures").mkdir(exist_ok=True)
df = pd.read_csv("data/processed/apple_top_songs.csv")

plt.figure()
df['days_since_release'].dropna().astype(float).hist(bins=30)
plt.title("Days Since Release (Top Songs)")
plt.xlabel("Days"); plt.ylabel("Count")
plt.tight_layout(); plt.savefig("figures/days_since_release_hist.png")

plt.figure()
top_genres = (df['genres'].fillna('')
                .str.get_dummies(sep=',')
                .rename(columns=lambda c: c.strip())
                .sum().sort_values(ascending=False).head(15))
top_genres.plot(kind='bar')
plt.title("Top Genres in Apple Top Songs")
plt.ylabel("Count"); plt.tight_layout()
plt.savefig("figures/top_genres_bar.png")

plt.figure()
g = df[['rank','days_since_release']].dropna()
plt.scatter(g['days_since_release'], g['rank'], s=12, alpha=0.6)
plt.gca().invert_yaxis()
plt.title("Rank vs. Days Since Release")
plt.xlabel("Days since release"); plt.ylabel("Chart rank (1=top)")
plt.tight_layout(); plt.savefig("figures/rank_vs_age_scatter.png")

import itertools
pivot = df.pivot_table(index='apple_song_id', columns='country', values='rank', aggfunc='min')
countries = list(pivot.columns)
import numpy as np
jacc = pd.DataFrame(index=countries, columns=countries, dtype=float)
for a, b in itertools.product(countries, countries):
    seta = set(pivot[a].dropna().index)
    setb = set(pivot[b].dropna().index)
    inter = len(seta & setb); union = len(seta | setb) if seta | setb else np.nan
    jacc.loc[a,b] = inter/union if union else np.nan
jacc.to_csv("figures/country_overlap_jaccard.csv", float_format="%.3f")
print("Saved figures and overlap table in figures/.")
