# Results

Aggregated predictions and performance analysis across all experiments in `../Experiments/`.

## Contents

### `expanded results/`
Consolidated prediction CSVs spanning every experimental condition (few-shot vs. codebook-guided × Llama vs. Qwen × model size). Used as the input to the analysis notebooks below.

### `per_class_performance.ipynb`
Per-class accuracy and F1 breakdown across models and prompting strategies.

### `filter_by_dataset.ipynb`
Filters and evaluates predictions on a per-source basis (Twitter vs. TikTok vs. Eco-Solve), so each dataset's performance can be inspected independently.

## Headline Findings

- Qwen models consistently outperform comparable Llama models.
- Codebook-guided prompting outperforms pure few-shot prompting on F1.
