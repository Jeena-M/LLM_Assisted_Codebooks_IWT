# Data

Datasets used throughout the project, organized by processing stage.

## Subfolders

### `Raw Data/`
Unmodified exports from each source.

- **Twitter/** — ~20 CSVs containing ~2.6M tweets matching pangolin-related queries
- **TikTok/** — CSV exports from the official TikTok API
- **Zeeschuimer/** — Large (~11M-row) NDJSON exports captured via the Zeeschuimer browser extension
- **Eco-Solve/** — Facebook marketplace advertisements flagged as illegal wildlife trade, with structured metadata (origin country, destination country, item type, CITES status, taxonomy)

### `Cleaned Data/`
- **cleaned_data.csv** (~99 MB) — Consolidated, standardized records across all sources. Schema: `recordID`, `source`, `raw_text`, `clean_text`.

### `Sampled Data/`
- **testing-data.csv** — Smaller stratified sample used to evaluate classification models in `Experiments/`.

## Notes

- Text is multilingual (English, Chinese, Malay, Indonesian, and others). Translation to English is handled in `Data Cleaning & Preparation/Translate to English/`.
- Raw files are large and may not all be checked into git; see `.gitignore`.
