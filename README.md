# Apple Music Top Songs — Data Curation (No API Key)

Curate an original dataset by combining **Apple Music RSS Top Songs** feeds across multiple countries. Built for STAT 386 data curation: 200+ observations, 5+ features, 1+ numeric.

## Quickstart (uv)
```bash
uv add pandas requests python-dateutil matplotlib numpy
uv run python -m src.build_apple_dataset \  --countries us gb br mx de fr jp in \  --limit 100 \  --save data/processed/apple_top_songs.csv
uv run python notebooks/quick_eda.py
```
