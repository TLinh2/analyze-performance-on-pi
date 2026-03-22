import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("results/week4/model_performance/mobilenet/model_performance.csv")

# Group by Threads
grouped = df.groupby("threads").mean(numeric_only=True)

threads = grouped.index
latency = grouped["latency_ms"]
throughput = grouped["throughput_img_s"]

# ===== Threads vs Latency =====
plt.figure()
plt.plot(threads, latency, marker="o")
plt.xlabel("Threads")
plt.ylabel("Latency (ms)")
plt.title("Threads vs Latency")
plt.grid(True)
plt.savefig("results/week4/plots/mobilenet/threads_vs_latency.png")

# ===== Threads vs Throughput =====
plt.figure()
plt.plot(threads, throughput, marker="o")
plt.xlabel("Threads")
plt.ylabel("Throughput (img/s)")
plt.title("Threads vs Throughput")
plt.grid(True)
plt.savefig("results/week4/plots/mobilenet/threads_vs_throughput.png")

print("Plots saved in results/week4/plots/")
