"""Opt-in local runner for the currently approved ForesightAI experiment.

No GPU job is launched by status. Do not run alongside a VS Code/Jupyter job.
The notebook remains the source of truth; this launcher does not change its cells.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import zipfile

ROOT = Path(__file__).resolve().parent
NOTEBOOK = ROOT / "notebooks" / "experiments" / "10_Hold_Lure_and_Evidence_Revision.ipynb"
RESULTS = ROOT / "notebooks" / "ForesightAI_Development10_results"
EXPECTED = 96
REQUIRED = {
    "manifest.json", "cases.json", "planned_trials.json", "responses.json",
    "metrics.csv", "paired.csv", "transitions.csv",
    "trial_summary.csv", "human_review_blank.csv", "review_key_private.json",
    "development10.png", "README.txt",
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def verify_archive(path, rows, planned):
    ids = {r["trial_id"] for r in rows}
    planned_ids = {r["trial_id"] for r in planned}
    if not (len(rows) == len(ids) == len(planned) == len(planned_ids) == EXPECTED
            and ids == planned_ids):
        raise ValueError("Trial IDs are incomplete or inconsistent.")
    with zipfile.ZipFile(path) as archive:
        if not REQUIRED.issubset(archive.namelist()) or archive.testzip() is not None:
            raise ValueError("ZIP contents or integrity check failed.")
        if json.loads(archive.read("responses.json")) != rows:
            raise ValueError("ZIP responses do not match checkpoint.")
        if json.loads(archive.read("planned_trials.json")) != planned:
            raise ValueError("ZIP plan does not match local trial plan.")


def status():
    checkpoints = sorted(RESULTS.glob("*/responses.json"))
    if not checkpoints:
        print("No Notebook 10 response checkpoint found on this PC.")
    for checkpoint in checkpoints:
        try:
            rows = read_json(checkpoint)
            print(f"{checkpoint.parent.name}: {len(rows)}/{EXPECTED} saved responses")
        except (OSError, ValueError) as exc:
            print(f"{checkpoint.parent.name}: checkpoint unavailable ({exc})")
    for archive in sorted(RESULTS.glob("ForesightAI_Development10_*.zip")):
        print(f"Archive present: {archive.name} ({archive.stat().st_size:,} bytes)")


def run(args):
    if os.name != "nt":
        raise RuntimeError("This launcher is intended for the Windows research PC.")
    expected_python = ROOT / ".venv" / "Scripts" / "python.exe"
    if Path(sys.executable).resolve() != expected_python.resolve():
        raise RuntimeError("Use the repository .venv Python executable.")
    import msvcrt
    lock_path = ROOT / "outputs" / "notebook_runner.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+b") as lock:
        if lock.tell() == 0:
            lock.write(b"0")
            lock.flush()
        lock.seek(0)
        try:
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError:
            raise RuntimeError("Another local launcher is already running.") from None
        try:
            status()
            # Never overwrite a previously exported run or its review worksheet.
            if any(RESULTS.glob("ForesightAI_Development10_*.zip")):
                print("Notebook 10 ZIP already exists. No run started.")
                print("Inspect the archive before explicitly starting another run.")
                return 0
            print("Close or restart any VS Code/Jupyter GPU kernel before proceeding.")
            print("Use the same PC, environment and research code to resume.")
            print("A different PC can produce a different run ID; checkpoints are not merged.")
            if input("Confirm no other experiment is running (type RUN): ") != "RUN":
                print("Canceled.")
                return 0
            os.chdir(ROOT / "notebooks")
            os.environ["MPLBACKEND"] = "Agg"
            ns = {"__name__": "__main__"}
            notebook = read_json(NOTEBOOK)
            for i, cell in enumerate(notebook["cells"], 1):
                if cell["cell_type"] == "code":
                    print(f"\nExecuting notebook cell {i}...", flush=True)
                    exec(compile("".join(cell["source"]), f"{NOTEBOOK.name}:cell{i}", "exec"), ns)
            path = Path(ns["result_zip"])
            verify_archive(path, ns["rows"], ns["trials"])
            print(f"SUCCESS: {EXPECTED} responses and complete ZIP verified: {path}", flush=True)
            print("Google Drive desktop sync remains separate; cloud upload is not verified.")
            if args.shutdown:
                print("Shutdown requested in 60 seconds. Ctrl+C cancels.")
                time.sleep(60)
                subprocess.run(["shutdown.exe", "/s", "/t", "0"], check=True)
            return 0
        finally:
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_UNLCK, 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("status", "run"), nargs="?", default="status")
    parser.add_argument("--shutdown", action="store_true", help="Shutdown only after verified success.")
    args = parser.parse_args()
    if args.action == "status":
        if args.shutdown:
            parser.error("--shutdown requires run")
        status()
        return 0
    try:
        return run(args)
    except KeyboardInterrupt:
        print("\nStopped. Saved response checkpoints are retained; run again to resume.")
        return 130
    except Exception:
        print("\nRun failed. No automatic shutdown; inspect the error and preserve checkpoints.", file=sys.stderr)
        raise


if __name__ == "__main__":
    sys.exit(main())
