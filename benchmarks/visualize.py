import pandas as pd
import matplotlib.pyplot as plt

runtime = pd.read_csv("results/benchmark_results.csv")
memory = pd.read_csv("results/memory_results.csv")

# Runtime comparison
for name, group in runtime.groupby("Algorithm"):
    plt.plot(group["Input Size"], group["Runtime"],
             marker="o", label=name)

plt.xlabel("Input Size")
plt.ylabel("Runtime (seconds)")
plt.title("Algorithm Runtime Comparison")
plt.yscale("log")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("figures/runtime_comparison.png")
plt.close()

# Memory comparison
plt.bar(memory["Algorithm"], memory["Peak Memory (KB)"])
plt.xlabel("Algorithm")
plt.ylabel("Peak Memory (KB)")
plt.title("Algorithm Memory Comparison")
plt.tight_layout()
plt.savefig("figures/memory_comparison.png")
plt.close()