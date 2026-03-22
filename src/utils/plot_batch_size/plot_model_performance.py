import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("results/week3/model_performance/mobilenet/summary.csv")

# Group by batch size
grouped = df.groupby("batch_size").mean(numeric_only=True)

batch_sizes = grouped.index
latency = grouped["latency_ms"]
throughput = grouped["throughput_img_s"]

# ===== Batch Size vs Latency =====
plt.figure()
plt.plot(batch_sizes, latency, marker="o")
plt.xlabel("Batch Size")
plt.ylabel("Latency (ms)")
plt.title("Batch Size vs Latency")
plt.grid(True)
plt.savefig("results/week3/plots/mobilenet/batch_vs_latency.png")

# ===== Batch Size vs Throughput =====
plt.figure()
plt.plot(batch_sizes, throughput, marker="o")
plt.xlabel("Batch Size")
plt.ylabel("Throughput (img/s)")
plt.title("Batch Size vs Throughput")
plt.grid(True)
plt.savefig("results/week3/plots/mobilenet/batch_vs_throughput.png")

print("Plots saved in results/week3/plots/mobilenet/")
