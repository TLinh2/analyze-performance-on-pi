import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("results/week4/plots/aggregate", exist_ok=True)

df_resnet = pd.read_csv("results/week4/system/resnet/system_behavior.csv")
df_mobilenet = pd.read_csv("results/week4/system/mobilenet/system_behavior.csv")

grouped_resnet = df_resnet.groupby("threads").mean(numeric_only=True)
grouped_mobilenet = df_mobilenet.groupby("threads").mean(numeric_only=True)

common_cols = grouped_resnet.columns.intersection(grouped_mobilenet.columns)

for attribute in common_cols:
    plt.figure()

    plt.plot(grouped_resnet.index, grouped_resnet[attribute],
             marker="o", label="ResNet")

    plt.plot(grouped_mobilenet.index, grouped_mobilenet[attribute],
             marker="o", label="MobileNet")

    plt.xlabel("Threads")
    plt.ylabel(attribute)
    plt.title(f"Threads vs {attribute}")
    plt.legend()
    plt.grid(True)

    plt.savefig(f"results/week4/plots/aggregate/{attribute}.png")
    plt.close()