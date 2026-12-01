def brute_force(prices):
    max_profit = 0
    buy_index = None
    sell_index = None

    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            profit = prices[j] - prices[i]

            if profit > max_profit:
                max_profit = profit
                buy_index = i
                sell_index = j

    return max_profit, buy_index, sell_index

def divide_and_conquer(prices):
    def solve(left, right):
        if left >= right:
            return 0, None, None

        mid = (left + right) // 2

        left_result = solve(left, mid)
        right_result = solve(mid + 1, right)

        buy = min(range(left, mid + 1), key=lambda i: prices[i])
        sell = max(range(mid + 1, right + 1), key=lambda i: prices[i])

        cross_result = (prices[sell] - prices[buy], buy, sell)

        return max(left_result, right_result, cross_result,
                   key=lambda result: result[0])

    return solve(0, len(prices) - 1)

def kadane(prices):
    max_profit = 0
    current_profit = 0
    buy = None
    sell = None
    start = 0

    for i in range(1, len(prices)):
        current_profit += prices[i] - prices[i - 1]

        if current_profit < 0:
            current_profit = 0
            start = i

        if current_profit > max_profit:
            max_profit = current_profit
            buy = start
            sell = i

    return max_profit, buy, sell

if __name__ == "__main__":
    from data_loader import load_data

    data = load_data().head(1000)
    prices = data["Close"].tolist()

    profit, buy, sell = brute_force(prices)

    print("Maximum gain:", round(profit, 2))
    print("Buy date:", data.iloc[buy]["Date"])
    print("Sell date:", data.iloc[sell]["Date"])
    print("Divide and conquer:", divide_and_conquer(prices))
    print("Kadane:", kadane(prices))