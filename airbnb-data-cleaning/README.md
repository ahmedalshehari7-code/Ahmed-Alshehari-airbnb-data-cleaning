# Airbnb Listings Data Cleaning

A small Python/Pandas project that inspects, validates, and prepares a synthetic Airbnb listings dataset.

## Dataset

- Source: [What Makes an Airbnb Listing Sell Out? 10k Stays (Kaggle)](https://www.kaggle.com/datasets/vedauv/what-makes-an-airbnb-listing-sell-out-10k-stays)
- Size: 10,000 rows × 21 columns
- Each row represents one **synthetic** short-term rental listing.
- The dataset contains no real listings or personal data.
- License stated by the dataset author: CC0 Public Domain.

> Important: Since this is synthetic data, patterns in it should not be treated as evidence about the real Airbnb market.

## Project structure

```text
airbnb-data-cleaning/
├── data/
│   ├── raw/
│   │   └── stay_listings.csv
│   └── cleaned/
│       └── stay_listings_cleaned.csv
├── src/
│   └── clean_data.py
└── README.md
```

## Cleaning and validation steps

The dataset documentation says the original data is already complete and requires no preprocessing. The inspection confirmed that:

- There are no missing values.
- There are no duplicate rows or duplicate `listing_id` values.
- Text fields contain no blank strings.
- Binary columns (`superhost`, `instant_book`, `high_demand`) contain only 0 and 1.
- `host_response_rate` and `occupancy_rate_pct` are within 0–100.
- `review_score` is within 0–5.
- No negative values were found in numeric columns.

Because no data-quality errors were detected, **no rows or columns were deleted and no values were imputed**. The preparation performed was conservative:
1. Trim whitespace from `listing_id`.
2. Convert `city` and `property_type` to categorical data types.
3. Convert binary flags to compact `int8` types.
4. Run validation checks before exporting the cleaned CSV.

This is intentional: cleaning should correct identified problems, not change valid data just to make the process look more extensive.

## Run the project

Requirements: Python 3.9+ and pandas.

```bash
pip install pandas
python src/clean_data.py
```

The cleaned file will be saved to `data/cleaned/stay_listings_cleaned.csv`.

## Note about prediction leakage

If using `high_demand` as a machine-learning target, do not use outcome columns such as `review_score`, `reviews_count`, `occupancy_rate_pct`, or `annual_revenue_usd` as input features. They describe outcomes and can leak information into the model.
