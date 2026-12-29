## 20 seeds per p (mean over seeds)

Setup: N=1000, T=1000, lambda=0.0001, seeds 1-20 per p

| p | mean daily std (%) | mean max daily move (%) | final price range |
|---|---|---|---|
| 0 | 0.32 | 1.11 | 86.4 – 126.0 |
| 0.01 | 0.332 | 1.14 | 69.7 – 132.9 |
| 0.02 | 0.375 | 1.22 | 57.4 – 133.7 |
| 0.03 | 0.435 | 1.27 | 54.2 – 149.6 |
| 0.05 | 0.59 | 1.48 | 24.7 – 223.1 |
| 0.1 | 0.596 | 2.05 | 0.0 – 2365510.5 |

Finding: volatility and the size of the largest daily move rise monotonically with p.
At p = 0.1 the system is unstable: some seeds collapse to 0, others explode.
The increase is smooth, not a sharp threshold.
