"""Generate synthetic test data and execute notebook logic for verification."""
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).parent
DATA_PATH = ROOT / "data" / "AI_Human.csv"
FIGURES_DIR = ROOT / "outputs" / "figures"


def create_test_csv():
    rng = np.random.default_rng(42)
    n = 60_000
    words_pool = [
        "the", "and", "essay", "analysis", "data", "model",
        "human", "text", "writing", "study", "research", "learning",
    ]

    def make_text(word_count):
        return " ".join(rng.choice(words_pool, size=word_count)) + "."

    human_texts = [make_text(w) for w in rng.integers(80, 400, n // 2)]
    ai_texts = [make_text(w) for w in rng.integers(120, 280, n // 2)]
    df = pd.DataFrame({
        "text": human_texts + ai_texts,
        "generated": [0] * (n // 2) + [1] * (n // 2),
    })

    df.loc[0, "text"] = np.nan
    df.loc[1, "text"] = "   "
    df.loc[2, "generated"] = np.nan
    df.loc[3, "generated"] = 2
    df = pd.concat([df, df.iloc[10:12]], ignore_index=True)

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_PATH, index=False)
    print(f"Created test CSV: {len(df):,} rows at {DATA_PATH}")


def execute_notebook():
    result = subprocess.run(
        [
            sys.executable, "-m", "jupyter", "nbconvert",
            "--to", "notebook",
            "--execute",
            str(ROOT / "ai_text_dashboard.ipynb"),
            "--output", "ai_text_dashboard_executed.ipynb",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    print(result.stdout)
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    result.check_returncode()


def check_outputs():
    expected = [
        "class_balance.png",
        "word_count_dist.png",
        "word_count_boxplot.png",
        "avg_word_length.png",
        "sentence_count_dist.png",
        "correlation_heatmap.png",
        "cleaning_summary.png",
        "dashboard_grid.png",
    ]
    missing = [f for f in expected if not (FIGURES_DIR / f).exists()]
    if missing:
        raise FileNotFoundError(f"Missing figures: {missing}")
    print(f"All {len(expected)} figures saved to {FIGURES_DIR}")


if __name__ == "__main__":
    create_test_csv()
    execute_notebook()
    check_outputs()
    print("Verification passed.")
