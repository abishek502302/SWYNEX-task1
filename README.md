# Palmer Penguins — Data Cleaning Project

## Objective
Select a public dataset, inspect its quality, handle missing values and data types,
and document the assumptions made during cleaning.

## Dataset
- **Name:** Palmer Penguins
- **Rows / columns:** 344 observations and 8 columns before cleaning
- **Source CSV:** https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv
- **Dataset information and citation:** https://allisonhorst.github.io/palmerpenguins/
- **License:** CC0 (public domain), as stated by the dataset maintainers.

The data contains penguin species, island, bill measurements, flipper length,
body mass, sex, and year.

## Project structure
```text
palmer_penguins_data_cleaning/
├── data/
│   ├── raw/                 # Downloaded source CSV (created when run)
│   └── processed/           # Cleaned CSV (created when run)
├── notebooks/
│   └── data_cleaning.ipynb
├── scripts/
│   └── clean_data.py
├── README.md
└── requirements.txt
```

## How to run
1. Install Python 3.9 or later.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the script from the project root:
   ```bash
   python scripts/clean_data.py
   ```
   Or open `notebooks/data_cleaning.ipynb` in Jupyter and run all cells.

The script downloads the original CSV into `data/raw/` the first time it runs,
then saves the cleaned dataset to `data/processed/penguins_cleaned.csv`.

## Cleaning steps
1. Inspect dataset dimensions, missing-value counts, and data types.
2. Remove rows where all four physical measurement columns are missing.
3. Convert measurement columns to numeric values; invalid values are treated as missing.
4. Fill missing numeric measurements using the median for the same species.
   If that median is unavailable, use the overall column median.
5. Fill missing categorical values (`species`, `island`, `sex`) using each
   column's most frequent value (mode).
6. Convert `species`, `island`, and `sex` to categorical data types; convert
   `year` to nullable integer.

