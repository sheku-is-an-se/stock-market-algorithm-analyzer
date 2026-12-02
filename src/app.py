import time
from data_loader import load_data
from algorithms import brute_force, divide_and_conquer, kadane

data = load_data()

print("Stock Market Algorithm Analyzer")
print("1. Brute Force")
print("2. Divide and Conquer")
print("3. Kadane's Algorithm")

algorithms = {
    "1": brute_force,
    "2": divide_and_conquer,
    "3": kadane
}

choice = input("Select an algorithm: ")

if choice not in algorithms:
    print("Invalid selection.")
    exit()

size = int(input("Enter number of records (2-23323): "))

if size < 2 or size > len(data):
    print("Invalid input size.")
    exit()

prices = data["Close"].head(size).tolist()

start = time.perf_counter()
profit, buy, sell = algorithms[choice](prices)
runtime = time.perf_counter() - start

print("\nResults")
print("Records analyzed:", size)
print("Maximum gain:", round(profit, 2))

if buy is not None:
    print("Buy date:", data.iloc[buy]["Date"])
    print("Sell date:", data.iloc[sell]["Date"])

print("Runtime:", round(runtime, 6), "seconds")