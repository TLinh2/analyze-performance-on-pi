import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("results/week4/system/mobilenet/final_system_behavior.csv")

# Group by Threads
grouped = df.groupby("threads").mean(numeric_only=True)

threads = grouped.index

for attribute in grouped.columns:
    plt.figure()
    plt.plot(threads, grouped[attribute], marker="o")
    plt.xlabel("Threads")
    plt.ylabel(attribute)
    plt.title(f"Threads vs {attribute}")
    plt.grid(True)
    plt.savefig(f"results/week4/plots/mobilenet/{attribute}.png")
    plt.close()


# print("Plots saved in results/week4/plots/")
