## 20 seeds per p (mean over seeds)

Setup: N=1000, T=1000, lambda=0.0001, seeds 1-20 per p

| p | mean daily std (%) | mean max daily move (%) | final price range |
|---|---|---|---|
| 0 | 0.32 | 1.11 | 86.4 – 126.0 |
| 0.01 | 0.332 | 1.14 | 71.5 – 137.0 |
| 0.02 | 0.373 | 1.22 | 59.0 – 145.6 |
| 0.03 | 0.433 | 1.27 | 71.8 – 172.9 |
| 0.05 | 0.588 | 1.47 | 49.1 – 292.5 |
| 0.1 | 0.56 | 2.04 | 0.0 – 2544825.0 |

Finding: mean daily std rises from 0.32% (p = 0) to 0.59% (p = 0.05), and mean max daily move rises from 1.11% to 2.04% as p goes from 0 to 0.1. 
At p = 0.1 the system is unstable: some seeds collapse to 0, others explode. 
The increase is smooth, not a sharp threshold.
