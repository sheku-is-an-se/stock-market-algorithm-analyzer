import tracemalloc
import pandas as pd

from src.data_loader import load_data
from src.algorithms import brute_force, divide_and_conquer, kadane

prices = load_data()["Close"].head(10000).tolist()

algorithms = {
    "Brute Force": brute_force,
    "Divide and Conquer": divide_and_conquer,
    "Kadane": kadane
}

results = []

for name, algorithm in algorithms.items():
    tracemalloc.start()

    algorithm(prices)

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    memory = peak / 1024

    results.append({
        "Algorithm": name,
        "Peak Memory (KB)": memory
    })

    print(name, round(memory, 3), "KB")

pd.DataFrame(results).to_csv("results/memory_results.csv", index=False)