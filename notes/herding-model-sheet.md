Setup: N=1000, T=1000, lambda=0.0001, one run per p, seed=42

|p|final price|min|max|    
|---|---|---|---|
|0|92.61|92.44|102|
|0.001|113.93|98.38|118|
|0.005|94.95|93.4|106|
|0.01|83.57|80.98|102|
|0.02|100.61|85.43|113|
|0.03|87.96|69.61|102|
|0.05|53.17|53.17|116|
|0.1|0.0|0.0|100|

The numbers in this sheet are inconsistent. Why is the final price at p = 0.001 (113.93) higher than at p = 0 (92.61)? This is most likely random noise, because each p was run only once. Next: repeat each p with 20 different random seeds and compare the average daily volatility (std of returns).
