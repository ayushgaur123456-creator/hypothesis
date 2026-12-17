"""
T-TEST (One-sample, Independent two-sample, Paired)
Use tab karte hain jab population sigma pata na ho aur sample chhota ho (n < 30).
"""
import numpy as np
from scipy import stats

ALPHA = 0.05
np.random.seed(42)


def decision(p_value, alpha=ALPHA):
    if p_value < alpha:
        return f"p-value ({p_value:.4f}) < alpha ({alpha}) --> H0 REJECT (significant difference hai)"
    return f"p-value ({p_value:.4f}) >= alpha ({alpha}) --> H0 ACCEPT (koi significant difference nahi)"


def one_sample_t_test():
    print("=" * 60)
    print("ONE-SAMPLE T-TEST")
    print("=" * 60)
    # Claim: students ka average marks 70 hai
    data = np.random.normal(75, 8, 15)
    print("H0: mu = 70   |   H1: mu != 70")
    print(f"Sample mean : {data.mean():.4f}, Sample std : {data.std(ddof=1):.4f}, n = {len(data)}")
    t, p = stats.ttest_1samp(data, popmean=70)
    df = len(data) - 1
    print(f"Degrees of freedom : {df}")
    print(f"T statistic        : {t:.4f}")
    print(f"Critical value     : +-{stats.t.ppf(1 - ALPHA / 2, df):.4f}")
    print(f"P-value            : {p:.4f}")
    print("Decision           :", decision(p))


def independent_t_test():
    print("\n" + "=" * 60)
    print("INDEPENDENT (TWO-SAMPLE) T-TEST")
    print("=" * 60)
    # Do alag classes ke marks
    a = np.random.normal(72, 10, 20)
    b = np.random.normal(80, 10, 22)
    print("H0: mu1 = mu2   |   H1: mu1 != mu2")
    print(f"Class A mean = {a.mean():.4f} (n={len(a)})")
    print(f"Class B mean = {b.mean():.4f} (n={len(b)})")
    t, p = stats.ttest_ind(a, b, equal_var=True)
    df = len(a) + len(b) - 2
    print(f"Degrees of freedom : {df}")
    print(f"T statistic        : {t:.4f}")
    print(f"Critical value     : +-{stats.t.ppf(1 - ALPHA / 2, df):.4f}")
    print(f"P-value            : {p:.4f}")
    print("Decision           :", decision(p))


def paired_t_test():
    print("\n" + "=" * 60)
    print("PAIRED T-TEST")
    print("=" * 60)
    # Ek hi group ke training se pehle aur baad ke scores
    before = np.random.normal(60, 8, 18)
    after = before + np.random.normal(4, 3, 18)
    print("H0: mean difference = 0   |   H1: mean difference != 0")
    print(f"Before mean = {before.mean():.4f}")
    print(f"After  mean = {after.mean():.4f}")
    t, p = stats.ttest_rel(before, after)
    df = len(before) - 1
    print(f"Degrees of freedom : {df}")
    print(f"T statistic        : {t:.4f}")
    print(f"Critical value     : +-{stats.t.ppf(1 - ALPHA / 2, df):.4f}")
    print(f"P-value            : {p:.4f}")
    print("Decision           :", decision(p))


if __name__ == "__main__":
    one_sample_t_test()
    independent_t_test()
    paired_t_test()
