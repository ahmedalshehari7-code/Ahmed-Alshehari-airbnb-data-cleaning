# Datasheet: What Makes an Airbnb Listing Sell Out? 10k Stays

## Motivation

**What is this dataset for?**
Practicing classification, regression and exploratory analysis on short-term rental listings in 12 cities. Primary target `high_demand`; secondary target `annual_revenue_usd`.

**Why was it created?**
Many public tabular datasets lack a clean target or are full of missing values. This one is complete, documented and leakage-aware.

## Composition

**What do the instances represent?**
Each row is one synthetic short-term rental listing. No real entities are described.

**How many instances?** 10,000

**What data does each instance consist of?**
21 columns: identifiers (listing_id), features, outcome columns (review_score, reviews_count, occupancy_rate_pct, annual_revenue_usd, high_demand).

**Is there a label or target?**
Yes. `high_demand` is binary (25.0% positive); `annual_revenue_usd` is continuous and right-skewed (log-transform recommended).

**Missing data?** None.

**Recommended splits:** random stratified split on `high_demand`; rows are independent.

## Collection Process

**How was the data created?**
Synthetically generated with NumPy/pandas (seed 2401). A latent quality variable and context variables drive the features; outcomes are derived with logistic / log-normal links plus noise. `high_demand` = 1 if the listing is in the top 25% of `occupancy_rate_pct`.

## Preprocessing

None. Data is generated in its final format.

## Uses

**Suitable:** teaching, benchmarking, notebooks, EDA practice, evaluating leakage-awareness.
**Not suitable:** drawing conclusions about real listings, real-world forecasting, or commercial decisions.

## Limitations

Relationships are programmatic and cleaner than real-world data. Names are random and not real. Outcome columns are deterministic-ish functions of the latent variables, so do not use them as features for `high_demand`.

## Distribution and License

CC0 Public Domain.

## Maintenance

Maintained by the author on Kaggle (vedauv).
