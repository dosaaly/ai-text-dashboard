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

## Analysis

The notebook covers:

- Data quality audit and missing-value cleaning
- Stratified 50K sample for interactive analysis
- Text feature engineering (word count, sentence count, etc.)
- Matplotlib visualizations with written interpretations
