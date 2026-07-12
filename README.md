# AI vs Human Text — Data Analysis Dashboard

Jupyter notebook dashboard analyzing the [Kaggle AI vs Human Text dataset](https://www.kaggle.com/datasets/shanegerami/ai-vs-human-text) using Pandas and Matplotlib.

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Download the dataset from [Kaggle](https://www.kaggle.com/datasets/shanegerami/ai-vs-human-text) and place the CSV in the `data/` folder:

```
data/AI_Human.csv
```

3. Launch the notebook:

```bash
jupyter notebook ai_text_dashboard.ipynb
```

4. Run all cells.

## Project Structure

```
ai-text-dashboard/
├── data/                  # Place Kaggle CSV here
├── outputs/figures/       # Saved chart PNGs
├── ai_text_dashboard.ipynb
├── requirements.txt
└── README.md
```

## Dataset

| Column | Type | Meaning |
|--------|------|---------|
| `text` | string | Essay/passage content |
| `generated` | int | `0` = human, `1` = AI |

## Analysis Workflow

The notebook executes the following pipeline:

### 1. Data Quality Audit
Before cleaning, we inspect missing values, empty text, invalid labels, and duplicates:
- **Missing Values:** Each column is checked for null/missing values
- **Empty Text:** Identifies essays with no content
- **Invalid Labels:** Ensures all labels are 0 (human) or 1 (AI)
- **Duplicates:** Finds and removes duplicate passages

### 2. Data Cleaning
Five sequential cleaning steps remove problematic rows:
1. Drop rows with null text
2. Drop rows with empty/whitespace-only text
3. Drop rows with null labels
4. Drop rows with invalid labels (values outside {0, 1})
5. Drop duplicate text (keeping first occurrence)

The cleaning summary chart reveals which issues matter most (typically duplicates and nulls have the largest impact).

### 3. Stratified Sampling
A 50,000-row stratified sample is drawn to preserve the Human/AI class ratio while keeping analysis fast in Jupyter. This is essential for interactive exploration while remaining representative.

### 4. Feature Engineering
Five text features are derived to compare writing style:
- **word_count:** Total words per essay
- **char_count:** Total characters (excluding whitespace)
- **sentence_count:** Estimated sentence count (split on `.`, `!`, `?`)
- **avg_word_length:** Average characters per word
- **unique_word_ratio:** Proportion of unique words relative to total words

### 5. Visualizations

#### Class Balance
Shows the distribution of Human vs AI essays in the sample. A roughly balanced split ensures fair comparisons; large imbalances would require caution when interpreting differences.

#### Word Count Distribution
Overlapping histograms reveal essay length distributions. If AI essays cluster around a narrower peak while human essays spread wider, length becomes a useful classification signal (though not definitive).

#### Word Count Boxplot
Summarizes median, interquartile range, and outliers for essay length. Differences in median or IQR suggest systematic length variation between sources.

#### Average Word Length
Compares typical word length (characters per word) between labels. AI text may favor shorter, more uniform words or longer technical terms — shifts hint at stylistic fingerprints. This is a crude proxy and does not capture vocabulary richness or readability scores.

#### Sentence Count Distribution
Histogram of estimated sentence counts per essay. Structural differences (e.g., uniform paragraph pacing in AI text) show up as distribution shifts. Note: sentence splitting is heuristic; abbreviations and decimals can inflate counts.

#### Feature Correlation Heatmap
Shows how derived features correlate with each other (e.g., word count vs char count). Highly correlated features carry redundant information; weak cross-feature correlation suggests multiple independent signals exist. Correlation does not imply causation; all features are engineered from the same `text` column.

#### Cleaning Impact Chart
Bar chart of rows removed at each cleaning step. Reveals which data quality issues matter most and builds trust in downstream analysis through transparency.

#### Dashboard Grid
A 2×2 panel combining class balance, word count histogram, boxplot, and average word length — provides a single-page overview of the most important trends for presentations or reports.

## Key Findings

- **Class balance:** The stratified sample preserves the Human/AI ratio from the cleaned dataset, enabling fair comparisons.
- **Text length:** Word count distributions and boxplots reveal whether AI essays are more uniform in length than human essays.
- **Lexical style:** Average word length and unique-word ratio hint at vocabulary differences between labels.
- **Structure:** Sentence count distributions show pacing and structural patterns that may differ by source.
- **Data quality:** The cleaning pipeline removes nulls, invalid labels, and duplicates — typically only a small percentage of rows are removed.

## Next Steps

- Run analysis on the full 487K dataset (chunked loading) to confirm sample findings
- Add TF-IDF or bag-of-words features for vocabulary analysis
- Train a simple classifier (logistic regression, Naive Bayes) using engineered features
- Explore topic modeling if metadata becomes available
