import time
import statistics
import pandas as pd

from src.data_loader import load_data
from src.algorithms import brute_force, divide_and_conquer, kadane


data = load_data()
sizes = [100, 1000, 5000, 10000]

algorithms = {
    "Brute Force": brute_force,
    "Divide and Conquer": divide_and_conquer,
    "Kadane": kadane
}

results = []

for size in sizes:
    prices = data["Close"].head(size).tolist()

    for name, algorithm in algorithms.items():
        times = []

        for trial in range(3):
            start = time.perf_counter()
            profit, buy, sell = algorithm(prices)
            end = time.perf_counter()

            times.append(end - start)

        runtime = statistics.median(times)

        results.append({
            "Algorithm": name,
            "Input Size": size,
            "Runtime": runtime,
            "Maximum Gain": round(profit, 2)
        })

        print(name, size, round(runtime, 6))

pd.DataFrame(results).to_csv("results/benchmark_results.csv", index=False)