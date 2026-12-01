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

if __name__ == "__main__":
    from data_loader import load_data

    data = load_data().head(1000)
    prices = data["Close"].tolist()

    profit, buy, sell = brute_force(prices)

    print("Maximum gain:", round(profit, 2))
    print("Buy date:", data.iloc[buy]["Date"])
    print("Sell date:", data.iloc[sell]["Date"])