def max_profit(prices):
    if not prices:
        return 0

    min_price = prices[0]
    best_profit = 0

    for price in prices[1:]:
        profit = price - min_price

        best_profit = max(best_profit, profit)
        min_price = min(min_price, price)

    return best_profit


# Test cases
print(max_profit([7, 1, 5, 3, 6, 4]))
print(max_profit([7, 6, 4, 3, 1]))
print(max_profit([2, 4, 1]))
print(max_profit([]))
