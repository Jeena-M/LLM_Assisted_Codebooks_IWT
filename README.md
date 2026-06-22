# TikTok-IWT

Research pipeline for detecting and classifying online discussion and trafficking of **pangolins** (Illegal Wildlife Trade, IWT) across social media platforms and online marketplaces.

## Project Overview

This repository combines multi-source data collection with a comparative study of LLM-based text classification approaches. Posts and advertisements are collected from Twitter, TikTok, and Facebook marketplaces, cleaned and standardized, then classified using a progression of methods — from a TextBlob sentiment baseline, through zero/few-shot prompting of Llama and Qwen models, up to codebook-guided LLM classification.

## Data Sources

- **Twitter** — ~2.6M tweets matching pangolin-related queries (20 CSVs)
- **TikTok** — Official API exports plus Zeeschuimer browser-scraped NDJSON
- **Eco-Solve** — Structured Facebook marketplace ads with origin/destination country, item type, and CITES status

## Pipeline

```
Raw Data  ──►  Cleaning & Preparation  ──►  Experiments (LLM classification)  ──►  Results
```

## Repository Layout

```
TikTok-IWT/
├── Data/                          Raw, cleaned, and sampled datasets
├── Data Cleaning & Preparation/   ETL, aggregation, filtering, topic modeling
├── Experiments/                   LLM and baseline classification runs
├── Results/                       Aggregated predictions and performance analysis
└── Archive/                       Legacy zero-shot experiments and raw exports
```

See the `README.md` inside each folder for details on its contents.
