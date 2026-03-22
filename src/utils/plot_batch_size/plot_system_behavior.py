import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("results/week3/system/mobilenet/summary.csv")

# Group by batch size
batch_sizes = df["batch"]
ram = df["ram_kb"]
cpu = df["cpu_percent"]

# ===== Batch Size vs Latency =====
plt.figure()
plt.plot(batch_sizes, ram, marker="o")
plt.xlabel("Batch Size")
plt.ylabel("Ram (KB)")
plt.title("Batch Size vs Ram")
plt.grid(True)
plt.savefig("results/week3/plots/mobilenet/batch_vs_ram.png")

# ===== Batch Size vs Throughput =====
plt.figure()
plt.plot(batch_sizes, cpu, marker="o")
plt.xlabel("Batch Size")
plt.ylabel("CPU (%)")
plt.title("Batch Size vs CPU")
plt.grid(True)
plt.savefig("results/week3/plots/mobilenet/batch_vs_cpu.png")

print("Plots saved in results/week3/plots/mobilenet/")
