# Airport Check-in and Security Flow

Term project (Project 2) for SENG-331 Modelling and Simulation with Python.
We model the flow of passengers through check-in desks and security scanners as a discrete-event simulation with **SimPy**.

**Team:** Ceren Yüksel · Burkay Çakar · Nisa Atım

![2D animation of passengers moving through check-in and security](docs/assets/animation.gif)

The [submission notebook](notebooks/Airport_Checkin_Security.ipynb) contains the complete model, Event Graph, experiments, and animation. It can be opened and rerun as a standalone file with the Python dependencies below.

The work was split into three lanes (A: Model, B: Analysis, C: Design & animation). The [project plan](docs/PLAN.md) (in Turkish) describes the academic requirements and who worked on which lane in each phase.

## Results at a glance

With 3 scanners, security capacity (0.6 passengers/min) is below the arrival rate (0.667 passengers/min), so the security queue keeps growing until admissions close and the system drains.

![Queue length Q(t) over one simulated day](docs/assets/Qt_baseline.png)

The 2×2 factorial experiment compares 3 or 5 check-in desks with 2 or 4 security scanners. The number of scanners dominates: going from 2 to 4 scanners cuts the mean time in system from about 500 minutes to under 25 minutes, while extra desks mainly shorten the check-in queue.

![Interaction plot for desks and scanners](docs/assets/stage_b_interaction.png)

## Interactive 3D replay

**[Open the 3D replay in your browser](https://nisattm.github.io/Airport-Check-in-and-Security-Flow/3d/)**

[![3D replay of the baseline run: passengers queue for check-in and security](docs/assets/3d_replay.gif)](https://nisattm.github.io/Airport-Check-in-and-Security-Flow/3d/)

[`docs/3d/index.html`](docs/3d/index.html) replays the same SimPy event log in a 3D terminal built with Three.js. Passengers walk from the entrance through the serpentine queues to the desks and scanners. The label above each desk and scanner shows who it is serving and who is walking up to it. Clicking a passenger, or "Follow a passenger", shows that passenger's desk, scanner and waiting times. The page has play, pause, speed and timeline controls, camera views, live statistics and a Q(t) chart. A menu switches between the baseline and the four factorial scenarios. Every scenario replays the same 958 passengers, so only the capacity changes.

To run it from a clone, open the file in a browser with an internet connection, because the page loads Three.js from a CDN. To rebuild its data after a model change, run the following from the repository root.

```bash
python scripts/build_3d.py
```

The 3D replay is an addition to the 2D animation in the submission notebook and does not change it.

## Model summary

| Parameter | Value |
|---|---|
| Passenger arrivals | Exponential, mean 1.5 min |
| Check-in | 5 desks, exponential service, mean 4 min |
| Security | 3 scanners, exponential service, mean 5 min |
| Experiment factors | Desks {3, 5} × scanners {2, 4} |
| Simulation type | Terminating: passengers accepted for 1440 min (one full day), then run until the system is empty |

## Repository structure

```
├── requirements.txt
├── notebooks/
│   └── Airport_Checkin_Security.ipynb   Submission notebook
├── src/airport_sim/
│   ├── config.py               Parameters and experiment scenarios
│   ├── model.py                SimPy model (Lane A)
│   ├── monitor.py              Monitoring and metrics (Lane A)
│   ├── plots.py                B(t), Q(t) plots (Lane A)
│   ├── validation.py           Little's Law and Erlang-C checks (Lane A)
│   ├── analysis.py             Replications, confidence intervals, β, experiments (Lane B)
│   ├── animation.py            2D animation, 10% bonus (Lane C)
│   └── web3d.py                Data export for the 3D replay
├── scripts/build_3d.py         Rebuilds docs/3d/scenarios.js
├── docs/
│   ├── 3d/                     Interactive 3D replay (Three.js)
│   ├── PLAN.md                 Project plan and task division (Turkish)
│   ├── assets/                 Images used in this README
│   ├── event_graph/            Event graph drawing (Lane C)
│   └── handoff/                Handoff notes between phases
├── results/                    Generated plots and tables
└── tests/                      Unit and integration tests
```

## Run the notebook

Use a Python 3.11 or newer environment. From the repository root, install the dependencies and open the submission notebook.

```bash
python -m pip install -r requirements.txt
python -m notebook notebooks/Airport_Checkin_Security.ipynb
```

Use **Restart Kernel and Run All Cells** in Jupyter. A clean-kernel command-line run and the regression suite can also be launched from the repository root.

```bash
python -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=180 notebooks/Airport_Checkin_Security.ipynb
python -m pytest -q
```

## Generated results

The notebook reproduces the following files in `results/`. When the notebook is copied out of the repository, it creates that directory beside the copy.

| Analysis | Files |
|---|---|
| Single-run traces and validation | `Bt_baseline.png`, `Qt_baseline.png`, `run_length.png`, `stage_a_baseline_metrics.csv`, `stage_a_little_law.csv`, `stage_a_erlang_c.csv`, `stage_a_run_length.csv` |
| Repeated runs and factorial analysis | `stage_b_replications.csv`, `stage_b_initial_ci.csv`, `stage_b_beta.csv`, `stage_b_scenario_intervals.csv`, `stage_b_paired_comparisons.csv`, `stage_b_factorial_effects.csv`, `stage_b_runtime.csv`, `stage_b_interaction.png`, `stage_b_effects.png` |
| Animation | `animation.gif` |

The Event Graph is embedded in the notebook and also available as a [PNG](docs/event_graph/event_graph.png). [Graphviz instructions](docs/event_graph/README.md) cover regenerating the PNG from its DOT source.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
