import random

N = 1000
T = 1000


def run(p, seed):
    random.seed(seed)
    price = 100.0
    prices = [price]
    prev_dir = 0
    returns = []

    for day in range(T):
        net = 0
        for i in range(N):
            if random.random() < p:
                net += prev_dir
            else:
                if random.random() < 0.5:
                    net += 1
                else:
                    net -= 1

        r = 0.0001 * net
        price = price * (1 + r)
        prices.append(price)
        returns.append(r)
        prev_dir = 1 if net > 0 else (-1 if net < 0 else 0)

    return prices, returns


def std(xs):
    m = sum(xs) / len(xs)
    return (sum((x - m) ** 2 for x in xs) / len(xs)) ** 0.5


for p in [0, 0.01, 0.02, 0.03, 0.05, 0.1]:
    stds = []
    maxes = []
    finals = []

    for seed in range(1, 21):
        prices, returns = run(p, seed)
        stds.append(std(returns))
        maxes.append(max(abs(r) for r in returns))
        finals.append(prices[-1])

    print("p =", p,
      "| mean std:", round(sum(stds) / 20 * 100, 3), "%",
      "| mean max:", round(sum(maxes) / 20 * 100, 2), "%",
      "| final range:", round(min(finals), 1), "-", round(max(finals), 1))
