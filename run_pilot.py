"""Execute the active Pilot 01 notebook directly, or watch saved progress.

No duplicated experimental code, no Jupyter kernel discovery. Run from any cwd.
Only run trusted notebooks from this repository.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
import time

REPO = Path(__file__).resolve().parent
NOTEBOOK = REPO / "notebooks" / "experiments" / "01_Preliminary_Pilot.ipynb"
RESULTS_NAME = "ForesightAI_Pilot01_4bit_results"
TOTAL = 56
STAGES = {
    "Configuration (defaults are recommended)": "1/6 Configure",
    "Install dependencies and load Qwen": "2/6 Install/check dependencies and load Qwen",
    "Case preparation (no live network analysis)": "3/6 Prepare test cases",
    "Define the protocol and observable outputs": "3/6 Build experiment prompts",
    "Run real experiments (resumable)": "4/6 Run 56 model calls",
    "Results, graphs and decision replay": "5/6 Generate graphs and metrics",
    "Export one research ZIP": "6/6 Export ZIP",
}


def run_notebook(path: Path) -> dict:
    """Run the same Python cells, in order, in this Python process."""
    path = path.resolve()
    notebook = json.loads(path.read_text(encoding="utf-8"))
    state = {"__name__": "__main__"}
    old_cwd = Path.cwd()
    old_env = {k: os.environ.get(k) for k in ("MPLBACKEND", "FORESIGHT_TERMINAL")}
    try:
        # Match nbconvert's notebook-directory working directory for resume.
        os.chdir(REPO / "notebooks" if path == NOTEBOOK.resolve() else path.parent)
        os.environ["MPLBACKEND"] = "Agg"
        os.environ["FORESIGHT_TERMINAL"] = "1"
        for i, cell in enumerate(notebook["cells"], 1):
            if cell["cell_type"] != "code":
                continue
            source = cell["source"]
            if isinstance(source, list):
                source = "".join(source)
            title = source.splitlines()[0].removeprefix("#@title ").strip() if source.strip() else ""
            print("\n>>> " + STAGES.get(title, title or f"Cell {i}"), flush=True)
            start = time.monotonic()
            exec(compile(source, f"{path.name}:cell-{i}", "exec"), state)
            print(f"Stage finished in {time.monotonic() - start:.1f}s", flush=True)
        return state
    finally:
        os.chdir(old_cwd)
        for k, value in old_env.items():
            if value is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = value


def checkpoints():
    """Find saved run manifests/checkpoints in both supported working directories."""
    found = []
    for root in (REPO / RESULTS_NAME, REPO / "notebooks" / RESULTS_NAME):
        for folder in root.glob("*/"):
            if not (folder / "manifest.json").is_file():
                continue
            cp = folder / "responses.json"
            try:
                if cp.is_file():
                    rows = json.loads(cp.read_text(encoding="utf-8"))
                    stamp = cp.stat().st_mtime
                else:
                    rows = []
                    stamp = (folder / "manifest.json").stat().st_mtime
                found.append((stamp, folder, rows))
            except (OSError, ValueError):
                continue
    return sorted(found, key=lambda item: item[0], reverse=True)


def snapshot(folder: Path, rows: list, stamp: float) -> str:
    count = len(rows)
    filled = min(30, count * 30 // TOTAL)
    last = rows[-1] if rows else {}
    label = " | ".join(str(last.get(k, "")) for k in ("suite", "case_id", "condition", "turn"))
    seconds = [float(r["seconds"]) for r in rows if isinstance(r.get("seconds"), (int, float))]
    eta = f" | rough inference ETA {sum(seconds)/len(seconds)*(TOTAL-count)/60:.1f} min" if seconds and count < TOTAL else ""
    age = max(0, int(time.time() - stamp))
    return (f"[{'#'*filled}{'-'*(30-filled)}] {count}/{TOTAL} ({100*count/TOTAL:.0f}%)"
            f" | last saved: {label or 'none'} | checkpoint age {age}s{eta}")


def watch(interval: float) -> None:
    print("Read-only monitor; does not run Qwen. Ctrl+C stops only this monitor.", flush=True)
    print("Showing the most recently updated run; verify its folder if you have several runs.", flush=True)
    previous = None
    while True:
        runs = checkpoints()
        if runs:
            stamp, folder, rows = runs[0]
            if folder != previous:
                print(f"\nRun: {folder}", flush=True)
                previous = folder
            print(snapshot(folder, rows, stamp), flush=True)
            zip_path = folder.parent / f"ForesightAI_Pilot01_{folder.name}.zip"
            if len(rows) == TOTAL:
                print("All model calls saved. Waiting for export; verify original process exits successfully.", flush=True)
                if zip_path.is_file():
                    print(f"ZIP found: {zip_path}\nWait for the original run to finish before treating the archive as complete.", flush=True)
                    return
        else:
            print("No checkpoint yet: setup/model download may still be running (or run not started).", flush=True)
        time.sleep(interval)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--watch", action="store_true", help="Monitor existing checkpoints; do not launch inference.")
    parser.add_argument("--interval", type=float, default=5, help="Monitor refresh interval in seconds.")
    args = parser.parse_args()
    if args.interval <= 0:
        parser.error("--interval must be positive")
    try:
        if args.watch:
            watch(args.interval)
            return 0
        print(f"Python: {sys.executable}\nNotebook: {NOTEBOOK}", flush=True)
        print("Running actual notebook cells; Ctrl+C interrupts, saved responses can resume.", flush=True)
        state = run_notebook(NOTEBOOK)
        zip_path = Path(state["zip_path"]).resolve()
        if len(state["rows"]) != TOTAL or not zip_path.is_file():
            raise RuntimeError("Pilot did not produce all 56 responses and an export ZIP.")
        print(f"\nCOMPLETE: {TOTAL}/{TOTAL} calls and ZIP exported.\nResearch archive saved: {zip_path}", flush=True)
        return 0
    except KeyboardInterrupt:
        print("\nStopped. Existing checkpoints are preserved.", flush=True)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
