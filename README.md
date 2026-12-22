# MANET Routing Protocol Comparison (NS-3)

An NS-3 simulation that runs a mobile ad hoc network (MANET) with different
routing protocols — AODV, DSDV, OLSR, and also DSR — and measures packet
delivery ratio (PDR), average end-to-end delay, and throughput.

> **Read the results with care.** The saved numbers in
> `results/manet-results.csv` do not come from identical traffic loads (see
> Limits), so they do not support a fair ranking of the protocols.

## Tech

C++ (NS-3), Python with pandas and Matplotlib for plotting.
The NS-3 version used for the saved results is not recorded.

## Repository structure

```text
.
├── simulation/
│   └── manet-comparison.cc   # NS-3 simulation program
├── scripts/
│   └── plot-results.py       # Plots results/manet-results.csv
├── results/
│   ├── manet-results.csv     # Saved run summaries (60–130 nodes)
│   ├── pdr_vs_nodes.png
│   ├── delay_vs_nodes.png
│   └── throughput_vs_nodes.png
├── requirements.txt          # pandas, matplotlib (for plotting)
├── .gitignore
└── README.md
```

## Simulation setup (defaults in the code)

- Nodes: 50 by default (`--nWifis`), placed randomly in a 1500 m × 900 m area
- Mobility: random waypoint, speed 1–20 m/s, pause 2 s
- Radio: IEEE 802.11b ad hoc Wi-Fi
- Traffic: 10 UDP constant-rate flows (`--nFlows`), 1024-byte packets,
  0.128 Mbps per flow (`--dataRate`), running from 1 s to the end
- Simulation time: 150 s (`--simTime`)
- Metrics come from NS-3 FlowMonitor: PDR = received/sent packets,
  delay = mean of the per-flow average delays, throughput = received bits
  divided by the full simulation time

## Run

Copy the program into the `scratch/` folder of an NS-3 tree, then run it
from the NS-3 root (modern NS-3 uses `./ns3`; very old versions used
`./waf`):

```bash
cp simulation/manet-comparison.cc <ns-3>/scratch/
cd <ns-3>
./ns3 run "manet-comparison --protocol=aodv --nWifis=60"
```

`--protocol` accepts `aodv`, `dsdv`, `olsr`, or `dsr`. Each run appends one
row to `manet-results.csv` in the current directory and also writes a
FlowMonitor XML file and per-node pcap traces — delete or move the CSV
before a fresh sweep so old rows are not mixed in, and expect the pcap
files to be large. To reproduce the saved sweep shape (60–130 nodes):

```bash
for p in aodv dsdv olsr; do
  for n in 60 70 80 90 100 110 120 130; do
    ./ns3 run "manet-comparison --protocol=$p --nWifis=$n"
  done
done
```

Then copy the resulting `manet-results.csv` to `results/` and plot:

```bash
python -m pip install -r requirements.txt
python scripts/plot-results.py
```

> The C++ program writes the short CSV headers `Throughput,Delay,PDR`
> (the form in the saved CSV), and `scripts/plot-results.py` also accepts
> the older long headers (`Throughput (Mbps)`, `Average Delay (s)`,
> `Packet Delivery Ratio (%)`), so fresh and older CSVs both plot. The
> plot script reads and writes in `results/`, resolved from its own
> location, so it can be run from any working directory.

## Saved results

`results/manet-results.csv` holds one row per protocol at 60, 70, …, 130
nodes, and the three PNGs plot it. As saved:

- OLSR has the highest PDR at every node count (38.7% at 60 nodes rising to
  70.8% at 130).
- DSDV has the lowest PDR (3.1–4.4%) and the lowest average delay
  (0.012–0.019 s).
- AODV sits in between on PDR (12.5–28.7%), has the highest delay
  (0.19–0.38 s), and its throughput swings widely (0.036–0.178 Mbps).

These are descriptions of the saved file, not conclusions about the
protocols, because of the problems below.

## Limits

- **The saved runs were not under identical load.** Sent-packet totals
  differ hugely by protocol (OLSR ≈ 2,900–3,250; DSDV = 23,120 in every
  row; AODV ≈ 26,000–35,600), while the default traffic settings imply
  roughly 23,000 sent packets. PDR and throughput comparisons across
  protocols are therefore not fair as saved.
- The AODV rows for 100 and 110 nodes have identical sent/received counts,
  delay, and PDR, which suggests a copied row.
- DSDV and OLSR rows change very smoothly from row to row; how they were
  produced is not documented, and no NS-3 version, seed, or run commands
  were recorded, so the saved results cannot be reproduced exactly.
- Only one mobility setting was tested, so nothing here shows which
  protocol is better in "stable" vs "dynamic" networks, and routing
  overhead was not measured.
- There are no tests and no licence file yet.
