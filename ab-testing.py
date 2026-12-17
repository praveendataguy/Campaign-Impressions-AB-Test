from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import levene, mannwhitneyu, shapiro, ttest_ind

ALPHA = 0.05
GROUP_A, GROUP_B = 936, 916
METRIC = "Impressions"
PROJECT_DIR = Path(__file__).parent
DATA_PATH = PROJECT_DIR / "data" / "KAG_conversion_data.csv"


def check_df(dataframe, head=5):
    print("########## Info #############")
    dataframe.info()
    print("########## Shape #############")
    print(dataframe.shape)
    print("########## Data Types #############")
    print(dataframe.dtypes)
    print("########## Head of Data #############")
    print(dataframe.head(head))
    print("########## Tail of Data #############")
    print(dataframe.tail(head))
    print("########## Null Values of Data #############")
    print(dataframe.isnull().sum())
    print("########## Describe of the Numerical Data #############")
    print(dataframe.describe([0, 0.05, 0.50, 0.95, 0.99, 1]).T)


def decision(p_value):
    return "Reject H0" if p_value < ALPHA else "Cannot reject H0"


def cliffs_delta(a, b):
    """Effect size: -1 to 1. 0 means no difference between groups."""
    greater = np.sum(a[:, None] > b[None, :])
    less = np.sum(a[:, None] < b[None, :])
    return (greater - less) / (len(a) * len(b))


def main():
    df = pd.read_csv(DATA_PATH, encoding="unicode_escape")
    check_df(df)

    df.hist(bins=20, figsize=(15, 15))
    plt.tight_layout()
    plt.savefig(PROJECT_DIR / "Hist.png", dpi=120)
    plt.show()

    print(f"Rows before dropna: {len(df)}")
    df = df.dropna()
    print(f"Rows after dropna: {len(df)}")

    a = df.loc[df["xyz_campaign_id"] == GROUP_A, METRIC].to_numpy()
    b = df.loc[df["xyz_campaign_id"] == GROUP_B, METRIC].to_numpy()

    # 1. Normality (Shapiro-Wilk) for each group
    # H0: data is normally distributed.
    shapiro_a = shapiro(a)
    shapiro_b = shapiro(b)
    print(f"Normality, campaign {GROUP_A}: stat={shapiro_a.statistic:.4f}, "
          f"p={shapiro_a.pvalue:.4g} -> {decision(shapiro_a.pvalue)}")
    print(f"Normality, campaign {GROUP_B}: stat={shapiro_b.statistic:.4f}, "
          f"p={shapiro_b.pvalue:.4g} -> {decision(shapiro_b.pvalue)}")
    normal = shapiro_a.pvalue >= ALPHA and shapiro_b.pvalue >= ALPHA

    # 2. Equal variances (Levene's test)
    # H0: variances are equal.
    lev = levene(a, b)
    print(f"Equal variances: stat={lev.statistic:.4f}, "
          f"p={lev.pvalue:.4g} -> {decision(lev.pvalue)}")
    equal_var = lev.pvalue >= ALPHA

    # 3. Choose the hypothesis test from the assumption results
    if normal:
        test_name = "Student's t-test" if equal_var else "Welch's t-test"
        result = ttest_ind(a, b, equal_var=equal_var)
    else:
        test_name = "Mann-Whitney U test"
        result = mannwhitneyu(a, b, alternative="two-sided")

    print(f"\nTest used: {test_name}")
    print(f"Test statistic = {result.statistic:.4f}, p-value = {result.pvalue:.4g}")
    print(f"Decision (alpha = {ALPHA}): {decision(result.pvalue)}")

    # 4. Effect size and descriptive comparison
    print(f"\nMedian campaign {GROUP_A}: {np.median(a):.0f}")
    print(f"Median campaign {GROUP_B}: {np.median(b):.0f}")
    print(f"Cliff's delta: {cliffs_delta(a, b):.3f}")


if __name__ == "__main__":
    main()