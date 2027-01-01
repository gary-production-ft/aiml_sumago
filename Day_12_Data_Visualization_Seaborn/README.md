# Day 12 — Data Visualization & EDA with Seaborn

## Topics Covered

- **Part A — Data Loading & Inspection (Q1–Q4):** Loading `student_marks.csv` with Pandas and inspecting `head()`, `shape`, `columns`, and `dtypes`.
- **Part B — Data Cleaning (Q5–Q13):** Detecting/dropping duplicates, replacing `"?"` placeholders with `NaN`, numeric type coercion (`Maths`, `Science`, `English`), mean imputation for numerical columns, `"Unknown"` imputation for missing `Student Name` and `Department` entries, and `Department` standardization (`strip().title()`).
- **Part C — Seaborn Visualization (Q14–Q24):** `scatterplot`, `boxplot`, `lineplot`, `barplot`, `histplot` (`bins=7`), `kdeplot` (`fill=True`), `countplot`, correlation `heatmap`, and `violinplot` with `sns.set_style("whitegrid")`.
- **Part D — Plot Interpretation (Q25):** Concise one-line purpose summaries for all 9 chart types.

## Files

| File | Description |
| :--- | :--- |
| [seaborn.py](seaborn.py) | Seaborn Practical Assignment 02 (dated `1-1-2027`, 25 tasks across Parts A–D; includes a `sys.path` guard so the script name does not shadow the `seaborn` package). |
| [student_marks.csv](student_marks.csv) | 50-row student marks dataset (`Student Name`, `Maths`, `Science`, `English`, `Department`) with duplicates, `"?"` entries, missing values, and inconsistent department casing/whitespace for cleaning practice. |

## Usage

Requires `numpy`, `pandas`, `matplotlib`, and `seaborn`:

```powershell
pip install numpy pandas matplotlib seaborn
python seaborn.py
```
