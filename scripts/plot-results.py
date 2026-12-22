import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"

df = pd.read_csv(RESULTS_DIR / "manet-results.csv")
# Accept both the current short headers and the older long headers
# written by earlier versions of the C++ program.
df = df.rename(columns={
    "Throughput (Mbps)": "Throughput",
    "Average Delay (s)": "Delay",
    "Packet Delivery Ratio (%)": "PDR",
})

protocols = ['aodv', 'dsdv', 'olsr']
colors = {'aodv': 'tab:blue', 'dsdv': 'tab:orange', 'olsr': 'tab:green'}

# PDR vs Nodes
plt.figure()
for p in protocols:
    data = df[df['Protocol'] == p]
    plt.plot(data['Nodes'], data['PDR'], marker='o', label=p.upper(), color=colors[p])
plt.xlabel("Number of Nodes")
plt.ylabel("Packet Delivery Ratio (%)")
plt.title("PDR vs Number of Nodes")
plt.legend()
plt.grid(True)
plt.savefig(RESULTS_DIR / "pdr_vs_nodes.png", dpi=300)

# Throughput vs Nodes
plt.figure()
for p in protocols:
    data = df[df['Protocol'] == p]
    plt.plot(data['Nodes'], data['Throughput'], marker='o', label=p.upper(), color=colors[p])
plt.xlabel("Number of Nodes")
plt.ylabel("Throughput (Mbps)")
plt.title("Throughput vs Number of Nodes")
plt.legend()
plt.grid(True)
plt.savefig(RESULTS_DIR / "throughput_vs_nodes.png", dpi=300)

# Delay vs Nodes
plt.figure()
for p in protocols:
    data = df[df['Protocol'] == p]
    plt.plot(data['Nodes'], data['Delay'], marker='o', label=p.upper(), color=colors[p])
plt.xlabel("Number of Nodes")
plt.ylabel("Average Delay (s)")
plt.title("Delay vs Number of Nodes")
plt.legend()
plt.grid(True)
plt.savefig(RESULTS_DIR / "delay_vs_nodes.png", dpi=300)

print("Plots saved as: pdr_vs_nodes.png, throughput_vs_nodes.png, delay_vs_nodes.png")
