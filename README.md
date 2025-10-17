# Slotted ALOHA - Python Simulation

A compact Python simulation of the **slotted ALOHA** random-access protocol. It models time-slotted transmissions from multiple nodes, tracks collisions/successes, and reports throughput/efficiency. Optionally, you can plot the classic **throughput vs. offered load (G)** curve to compare against the analytical result \(T = G e^{-G}\).

## Why this project?
- Clear, readable reference for the slotted ALOHA mechanism
- Reproducible results (seedable RNG)
- Small, dependency-light, easy to extend (e.g., backoff, variable packet arrivals, fairness metrics)

## Getting started

### 1) Clone & setup
```bash
git clone https://github.com/OmriL997/slotted-aloha-simulation-in-python.git
cd slotted-aloha-simulation-in-python
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
### 2) Run
```bash
python main.py
```

Note: If main.py exposes parameters (e.g., number of nodes, slots, attempt probability, plotting), you can pass them as CLI args. Otherwise, edit the constants at the top of the file and re-run.

## What the simulation does (default behavior)

The simulation simulates N nodes over a fixed number of time slots
Each time slot: nodes may attempt transmission; a success occurs iff exactly one node transmits

Measures and prints:
* Success count / collision count
* Throughput
* successful slots per total slots

Optionally, plot(s) of throughput vs. offered load or vs. node count

## Analytical reference
For slotted ALOHA, the theoretical throughput curve is:

𝑇(𝐺)=𝐺𝑒^(−𝐺),max at 𝐺=1⇒𝑇max≈1/𝑒≈0.368

Use this to sanity-check your simulation results.

## Ideas for extensions
* Geometric or binary exponential backoff
* Variable arrival processes (e.g., Poisson) to control offered load G
* Per-node fairness metrics (success distribution)
* Multiple channels or capture effects

## License
MIT
