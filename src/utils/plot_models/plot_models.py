import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("results/week2/tables/summary.csv")
df["CPU(%)"] = df["CPU(%)"].str.replace("%", "").astype(float)

# PLOT week 2
# ===== Latency =====
plt.figure()
plt.bar(df["Model"], df["AvgLatency(ms)"])
plt.ylabel("Latency (ms)")
plt.title("Latency Comparison")
plt.savefig("results/week2/plots/latency.png")

# ===== Throughput =====
plt.figure()
plt.bar(df["Model"], df["Throughput(img/s)"])
plt.ylabel("Throughput (img/s)")
plt.title("Throughput Comparison")
plt.savefig("results/week2/plots/throughput.png")

# ===== RAM =====
plt.figure()
plt.bar(df["Model"], df["PeakRAM(kB)"])
plt.ylabel("RAM Usage (kB)")
plt.title("RAM Usage Comparison")
plt.savefig("results/week2/plots/ram.png")

# ===== CPU =====
plt.figure()
plt.bar(df["Model"], df["CPU(%)"])
plt.ylabel("CPU (%)")
plt.title("CPU Comparison")
plt.savefig("results/week2/plots/cpu.png")

# print("Plots saved to results/week2/plots/")

