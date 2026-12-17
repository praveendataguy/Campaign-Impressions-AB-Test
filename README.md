## A/B Test: Ad Impressions between Two Ad Campaigns

A statistical comparison of ad impressions between two Facebook ad campaigns, using a structured assumption-testing workflow to choose the correct hypothesis test. The project shows how to check normality and variance equality before selecting a parametric or non-parametric test, rather than running a t-test by default.

## Business Question

Do two ad campaigns (`xyz_campaign_id` 936 and 916) generate a statistically different number of impressions?

## Dataset

- **File:** `data/KAG_conversion_data.csv` (Kaggle ad-conversion dataset)
- **Read with:** `encoding='unicode_escape'`
- **Key columns used:**
  - `xyz_campaign_id`: campaign identifier, used to split the groups
  - `Impressions`: the metric under test

Other columns in the dataset include `ad_id`, `fb_campaign_id`, `age`, `gender`, `interest`, `Clicks`, `Spent`, `Total_Conversion`, and `Approved_Conversion`.

## Methodology

### 1. Exploratory Data Checks
- Custom `check_df()` helper: shape, dtypes, head/tail, null counts, and descriptive statistics with percentiles (0%, 5%, 50%, 95%, 99%, 100%)
- Histograms of all numeric variables to inspect distributions and outliers
- ![Histograms of numeric variables](Hist.png)
- Missing values removed with `dropna()` (see Limitations)

### 2. Assumption Testing
| Assumption | Test | H0 | Decision rule |
|---|---|---|---|
| Normality (each group) | Shapiro-Wilk | Data is normally distributed | p < 0.05 → reject H0 |
| Equal variances | Levene's test | Variances are equal | p < 0.05 → reject H0 |

### 3. Hypothesis Test
- Both groups failed the normality check, so the parametric t-test is not appropriate.
- **Mann-Whitney U test** (non-parametric, two-sided) compares the two distributions.
- **H0:** The distributions of impressions are the same for both campaigns.
- **H1:** The distributions differ.
- Decision: p < 0.05 → reject H0.

### Why a non-parametric test?
Impression counts are typically skewed and heavy-tailed, so the normality assumption behind the t-test is often violated. Mann-Whitney does not require normality and is robust to outliers, which makes it the safer choice for this data.

## Results

| Test | Test statistic | p-value | Decision (α = 0.05) |
|---|---|---|---|
| Shapiro-Wilk, campaign 936 | `<fill in>` | `<fill in>` | Reject normality |
| Shapiro-Wilk, campaign 916 | `<fill in>` | `<fill in>` | Reject normality |
| Levene's test | `<fill in>` | `<fill in>` | `<fill in>` |
| Mann-Whitney U | `<fill in>` | `<fill in>` | `<fill in>` |

> Replace the placeholders with the values printed by the notebook. Do not publish a conclusion until these are filled in.

**Interpretation:** `<one or two sentences on whether the campaigns differ in impressions, and in which direction if the medians are compared>`

## Project Structure

```
.
├── data/
│   └── KAG_conversion_data.csv
├── ab-testing.py          # analysis script
├── Hist.png               # histograms of numeric variables
└── README.md
```

## How to Run

```bash
git clone <repo-url>
cd <repo-folder>
pip install pandas matplotlib seaborn scipy statsmodels
python ab_testing.py
```

The script prints the summary tables and shows histograms of each numeric column.

## Requirements

- Python 3.9+
- pandas
- matplotlib
- seaborn
- scipy
- statsmodels

## Limitations

- **Missing data is dropped rather than investigated.** `dropna()` removes every row with a null value. The number of rows removed should be reported, and the reason for the nulls should be checked.
- **Only two campaigns are compared.** Results do not generalize to the full set of campaigns.
- **Impressions are not conversions.** This test measures reach, not whether the ad drove sales. A conversion-based metric (`Approved_Conversion`) would answer the business question more directly.
- **Observations may not be independent.** The same ad can appear in multiple rows, which violates the independence assumption behind both tests.
- **Statistical significance is not practical significance.** With large samples, tiny differences can be significant. The effect size should also be reported.

## Possible Next Steps

- Run the same comparison on `Approved_Conversion` and `Clicks`, with conversion rate as the primary metric.
- Report effect size (for example, rank-biserial correlation for Mann-Whitney).
- Add a bootstrap confidence interval for the difference in medians.
- Compare more than two campaigns using Kruskal-Wallis with post-hoc tests.
