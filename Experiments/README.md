# Experiments

Classification experiments run on the cleaned dataset. Each experiment classifies posts/ads with respect to IWT relevance and sentiment, and produces per-model prediction CSVs that are consolidated under `../Results/`.

## Subfolders

### `TextBlob/`
Baseline lexicon-based sentiment analysis. Provides a non-LLM reference point with prediction CSV and simple visualizations.

### `Prompt w_o Codebook (with Few-Shot)/`
Few-shot prompting without a codebook. Runs cover both Llama and Qwen model families across multiple sizes (small, large, up to 70B), each in its own subdirectory with notebooks and output CSVs.

### `Prompt w_ Codebook/`
Codebook-guided classification: prompts include a taxonomy/guidelines codebook (Mistral and Qwen codebook variants). Runs again span Llama and Qwen at multiple sizes. This is the strongest-performing approach in the comparison.

## Output Convention

Each leaf experiment folder contains:
- A Jupyter notebook driving the run
- One or more prediction CSVs named by model size / configuration

These outputs are aggregated in `../Results/expanded results/`.
