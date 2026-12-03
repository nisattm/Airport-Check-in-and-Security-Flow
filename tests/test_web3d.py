"""Checks for the data behind the interactive 3D replay (docs/3d/)."""

import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from airport_sim.animation import state_at  # noqa: E402
from airport_sim.config import EXPERIMENTS, Config, config_for  # noqa: E402
from airport_sim.model import run_simulation  # noqa: E402
from airport_sim.web3d import build_scenarios, passenger_rows  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def page_state(run, rows, t):
    """The state the 3D page draws at time t, using the same rules as index.html."""
    pids = [record.pid for record in run.records]
    queue_checkin, queue_security = [], []
    desks = [None] * run.config.N_DESKS
    scanners = [None] * run.config.N_SCANNERS
    departed = 0
    for i, pid in enumerate(pids):
        if t < rows["a"][i]:
            continue
        if t < rows["sc"][i]:
            queue_checkin.append(pid)
        elif t < rows["ec"][i]:
            desks[rows["desk"][i]] = pid
        elif t < rows["ss"][i]:
            queue_security.append((rows["secRank"][i], pid))
        elif t < rows["d"][i]:
            scanners[rows["scan"][i]] = pid
        else:
            departed += 1
    return {
        "queue_checkin": queue_checkin,
        "desks": desks,
        "queue_security": [pid for _, pid in sorted(queue_security)],
        "scanners": scanners,
        "departed": departed,
    }


@pytest.mark.parametrize("experiment", [EXPERIMENTS[0], EXPERIMENTS[1]], ids=lambda e: e["name"])
def test_page_state_matches_2d_replay(experiment):
    run = run_simulation(config_for(experiment, Config(LOG_EVENTS=True)), 42)
    # Exact times at events, where tied events matter most.
    exact = passenger_rows(run, decimals=None)
    for t in {0.0, run.config.OPEN_TIME, run.sim_end_time} | {e[0] for e in run.event_log[::11]}:
        assert page_state(run, exact, t) == state_at(run, t), t
    # The rounded page data between events.
    rounded = passenger_rows(run)
    for k in range(1, 400):
        t = k * run.sim_end_time / 400 + 1e-3
        assert page_state(run, rounded, t) == state_at(run, t), t


def test_rows_need_event_log():
    run = run_simulation(Config(LOG_EVENTS=False, OPEN_TIME=60.0), 1)
    with pytest.raises(ValueError, match="LOG_EVENTS"):
        passenger_rows(run)


def test_scenarios_share_passengers_and_finish():
    scenarios = build_scenarios(seed=7, base=Config(OPEN_TIME=240.0))
    assert [s["name"] for s in scenarios] == [e["name"] for e in EXPERIMENTS]
    arrivals = scenarios[0]["a"]
    for s in scenarios:
        assert s["a"] == arrivals
        assert None not in s["d"] and max(s["d"]) <= s["endTime"]
        assert sorted(s["secRank"]) == list(range(len(arrivals)))
        assert all(0 <= slot < s["desks"] for slot in s["desk"])
        assert all(0 <= slot < s["scanners"] for slot in s["scan"])


def test_committed_page_data_is_current():
    text = (ROOT / "docs" / "3d" / "scenarios.js").read_text(encoding="utf-8")
    committed = json.loads(text[text.index("["):text.rindex(";")])
    fresh = json.loads(json.dumps(build_scenarios()))
    assert committed == fresh, "run python scripts/build_3d.py"
