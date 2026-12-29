import random

random.seed(42)

N = 1000
T = 1000
p = 0.1
price = 100.0
prices = [price]
prev_dir = 0

for day in range(T):
    net = 0
    for i in range(N):
        if random.random()<p:
            net+=prev_dir
        else:
            if random.random()<0.5:
                net+=1
            else:
                net-=1
    price = price*(1+0.0001*net)
    prices.append(price)
    prev_dir = 1 if net > 0 else (-1 if net < 0 else 0)

print("final price:", round(prices[-1],2))
print("min/max price:", round(min(prices),2), round(max(prices),2))
