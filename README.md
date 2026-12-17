# Hypothesis Testing in Python

Z-test, T-test aur F-test ke Python programs, outputs ke saath.

## Files
| File | Kya hai |
|------|---------|
| `z_test.py` | One-sample aur Two-sample Z-test |
| `t_test.py` | One-sample, Independent aur Paired T-test |
| `f_test.py` | Variance F-test aur One-way ANOVA |
| `run_all.py` | Sab tests chalata hai aur outputs save karta hai |
| `outputs/` | Har test ka saved output |

## Run kaise kare
```bash
pip install -r requirements.txt
python run_all.py       # sab ek saath
python z_test.py        # ya alag alag
```

## Decision rule
- p-value < 0.05 → H0 reject
- p-value >= 0.05 → H0 accept (reject nahi kar sakte)
