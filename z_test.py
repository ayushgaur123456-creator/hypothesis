"""
Z-TEST (One-sample aur Two-sample)
Use tab karte hain jab population standard deviation (sigma) pata ho
ya sample size bada (n >= 30) ho.
"""
import numpy as np
from scipy import stats

ALPHA = 0.05
np.random.seed(42)


def decision(p_value, alpha=ALPHA):
    if p_value < alpha:
        return f"p-value ({p_value:.4f}) < alpha ({alpha}) --> H0 REJECT (significant difference hai)"
    return f"p-value ({p_value:.4f}) >= alpha ({alpha}) --> H0 ACCEPT (koi significant difference nahi)"


def one_sample_z_test():
    print("=" * 60)
    print("ONE-SAMPLE Z-TEST")
    print("=" * 60)
    # Ek factory ka claim: bulb ki average life 1000 ghante hai, sigma = 50 pata hai
    mu0, sigma, n = 1000, 50, 40
    sample = np.random.normal(1015, sigma, n)
    x_bar = sample.mean()

    print("H0: mu = 1000   |   H1: mu != 1000 (two-tailed)")
    print(f"Sample size (n)     : {n}")
    print(f"Sample mean         : {x_bar:.4f}")
    print(f"Population sigma    : {sigma}")

    z = (x_bar - mu0) / (sigma / np.sqrt(n))
    p = 2 * (1 - stats.norm.cdf(abs(z)))
    z_crit = stats.norm.ppf(1 - ALPHA / 2)

    print(f"Z statistic         : {z:.4f}")
    print(f"Critical value      : +-{z_crit:.4f}")
    print(f"P-value             : {p:.4f}")
    print("Decision            :", decision(p))


def two_sample_z_test():
    print("\n" + "=" * 60)
    print("TWO-SAMPLE Z-TEST")
    print("=" * 60)
    # Do alag machines ke output ki comparison, dono ke sigma pata hain
    sigma1, sigma2 = 12, 15
    n1, n2 = 50, 60
    a = np.random.normal(100, sigma1, n1)
    b = np.random.normal(105, sigma2, n2)

    print("H0: mu1 = mu2   |   H1: mu1 != mu2 (two-tailed)")
    print(f"Mean 1 = {a.mean():.4f} (n={n1}, sigma={sigma1})")
    print(f"Mean 2 = {b.mean():.4f} (n={n2}, sigma={sigma2})")

    se = np.sqrt(sigma1**2 / n1 + sigma2**2 / n2)
    z = (a.mean() - b.mean()) / se
    p = 2 * (1 - stats.norm.cdf(abs(z)))
    z_crit = stats.norm.ppf(1 - ALPHA / 2)

    print(f"Z statistic         : {z:.4f}")
    print(f"Critical value      : +-{z_crit:.4f}")
    print(f"P-value             : {p:.4f}")
    print("Decision            :", decision(p))


if __name__ == "__main__":
    one_sample_z_test()
    two_sample_z_test()
