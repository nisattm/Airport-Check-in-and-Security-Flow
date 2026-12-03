"""Rebuild the data for the interactive 3D replay (docs/3d/scenarios.js).

Run from the repository root:
    python scripts/build_3d.py
Then open docs/3d/index.html in a browser.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from airport_sim.web3d import write_scenarios_js  # noqa: E402

if __name__ == "__main__":
    out = write_scenarios_js(ROOT / "docs" / "3d" / "scenarios.js")
    print(f"Wrote {out.relative_to(ROOT)} ({out.stat().st_size / 1024:.0f} KB)")
