# Data Cleaning & Preparation

ETL pipelines and notebooks that turn raw multi-source exports into the standardized, filtered datasets stored in `../Data/Cleaned Data/` and `../Data/Sampled Data/`.

## Subfolders

### `Aggregating the data sources/`
Consolidates Twitter, TikTok, Zeeschuimer, and Eco-Solve records into a single schema (`recordID`, `source`, `raw_text`, `clean_text`). Also contains LDA topic modeling on Twitter data, which surfaces three themes: illegal trade/markets, pandemic/zoonotic risk, and conservation.

### `BERTopic topic modeling/`
BERTopic-based topic modeling pipeline as an alternative to the LDA work in the aggregation folder.

### `Removing not relevant records/`
Notebooks that filter the Eco-Solve marketplace ads down to true pangolin records, dropping off-topic or mislabeled entries.

### `Processing Emojis/`
Utility for encoding/decoding emojis in multilingual posts so they survive downstream tokenization.

### `Translate to English/`
Placeholder structure for DeepL / Microsoft Translator integration to normalize multilingual text to English before classification.

### `Sampling Script/`
Placeholder for the script that produces `../Data/Sampled Data/testing-data.csv`.
