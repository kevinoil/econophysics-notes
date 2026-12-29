import random

random.seed(42)

N = 1000
T = 1000
price = 100.0
prices = [price]

for day in range(T):
    net = 0
    for i in range(N):
        if random.random()<0.5:
            net+=1
        else:
            net-=1

    price = price*(1+0.0001*net)
    prices.append(price)

print("top 10 prices:", [round(p,2)for p in prices[:10]])
print("final price", round(prices[-1],2))
print("min/max", round(min(prices),2), round(max(prices),2))


