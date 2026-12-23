def buySellStock(prices):
    min_so_far = prices[0]
    profit = 0

    for i in range(len(prices)):
        min_so_far = min(min_so_far,prices[i])

        profit = max(profit,prices[i] - min_so_far)
    return profit

prices = list(map(int,input().split()))
print(buySellStock(prices))