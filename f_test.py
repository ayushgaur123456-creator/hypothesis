"""
F-TEST
1) Variance ka F-test  : do populations ki variance barabar hai ya nahi
2) One-way ANOVA F-test: 2 se zyada groups ke means barabar hain ya nahi
"""
import numpy as np
from scipy import stats

ALPHA = 0.05
np.random.seed(42)


def decision(p_value, alpha=ALPHA):
    if p_value < alpha:
        return f"p-value ({p_value:.4f}) < alpha ({alpha}) --> H0 REJECT"
    return f"p-value ({p_value:.4f}) >= alpha ({alpha}) --> H0 ACCEPT"


def variance_f_test():
    print("=" * 60)
    print("F-TEST FOR EQUALITY OF VARIANCES")
    print("=" * 60)
    a = np.random.normal(50, 5, 25)
    b = np.random.normal(50, 9, 30)
    print("H0: var1 = var2   |   H1: var1 != var2 (two-tailed)")

    var_a, var_b = a.var(ddof=1), b.var(ddof=1)
    print(f"Variance A = {var_a:.4f} (n={len(a)})")
    print(f"Variance B = {var_b:.4f} (n={len(b)})")

    # Bada variance numerator me rakhte hain
    if var_a >= var_b:
        F, df1, df2 = var_a / var_b, len(a) - 1, len(b) - 1
    else:
        F, df1, df2 = var_b / var_a, len(b) - 1, len(a) - 1

    p = 2 * (1 - stats.f.cdf(F, df1, df2))
    f_crit = stats.f.ppf(1 - ALPHA / 2, df1, df2)
    print(f"F statistic        : {F:.4f}  (df1={df1}, df2={df2})")
    print(f"Critical value     : {f_crit:.4f}")
    print(f"P-value            : {p:.4f}")
    print("Decision           :", decision(p))


def anova_f_test():
    print("\n" + "=" * 60)
    print("ONE-WAY ANOVA (F-TEST FOR MEANS)")
    print("=" * 60)
    g1 = np.random.normal(70, 8, 20)
    g2 = np.random.normal(75, 8, 20)
    g3 = np.random.normal(82, 8, 20)
    print("H0: mu1 = mu2 = mu3   |   H1: kam se kam ek mean alag hai")
    print(f"Group means: {g1.mean():.4f}, {g2.mean():.4f}, {g3.mean():.4f}")
    F, p = stats.f_oneway(g1, g2, g3)
    df1, df2 = 3 - 1, 60 - 3
    print(f"F statistic        : {F:.4f}  (df1={df1}, df2={df2})")
    print(f"Critical value     : {stats.f.ppf(1 - ALPHA, df1, df2):.4f}")
    print(f"P-value            : {p:.6f}")
    print("Decision           :", decision(p))


if __name__ == "__main__":
    variance_f_test()
    anova_f_test()
