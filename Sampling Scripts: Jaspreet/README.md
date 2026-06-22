# Pangolin Sentiment Classification Pilot Package

## Overview

This package contains all files required for the CAIS pilot evaluation of our pangolin-related social media sentiment classification task.

The objective of this task is to classify social media posts related to pangolins into one of three sentiment categories:

* **Positive**
* **Neutral**
* **Negative**

---

# File Descriptions

## 1. coverage_based_sampling.ipynb

### Purpose

This notebook contains the sampling procedure used to construct the additional 300-example evaluation dataset.

It is used to select examples that are both:

1. Relevant to the target sentiment labels.
2. Lexically diverse within each label category.

---

### Method

The notebook follows this general process:

1. Load the unlabeled corpus.
2. Define representative keywords or seed terms for each label:

   * Positive
   * Neutral
   * Negative
3. Use FAISS similarity search to retrieve candidate examples for each label.
4. Rank examples by similarity score.
5. Retain examples above the 75th percentile similarity threshold.
6. Apply coverage-based sampling to select diverse examples.
7. Combine the selected examples into the final 300-example evaluation sample.

---

### Output

The notebook produces the final evaluation sample:

```text
evaluation_dataset.csv
```

This file should match the same schema as the labeled dataset and use:

```text
translated_text
```

as the language model input column.

---

## 2. labels.json

### Purpose

Defines the label space for the classification task.

### Labels

#### Positive

Posts expressing support for pangolin conservation, protection efforts, awareness campaigns, rescue efforts, or positive attitudes toward pangolins.

#### Neutral

Posts mentioning pangolins without expressing a clear positive or negative sentiment.

#### Negative

Posts promoting or normalizing pangolin consumption, trade, trafficking, exploitation, misinformation harmful to conservation, or otherwise expressing negative attitudes toward pangolins.

---

## 3. task.json

### Purpose

Defines the task presented to the language model.

### Task

Given a social media post related to pangolins, predict the sentiment label:

* Positive
* Neutral
* Negative

using the definitions provided in `labels.json`.

---

