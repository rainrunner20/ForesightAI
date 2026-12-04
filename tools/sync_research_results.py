"""Copy verified, completed ForesightAI archives to an authorized private Drive folder."""
import argparse
import hashlib
import json
import logging
from pathlib import Path
import re
import shutil
import tempfile
import zipfile

PATTERN = re.compile(r"^ForesightAI_(Pilot01|Development03|Development05|Development07|Development09|Development10|Final11)_([0-9a-f]{16})\.zip$")
COUNTS = {"Pilot01": 56, "Development03": 48, "Development05": 144, "Development07": 144, "Development09": 96, "Development10": 96, "Final11": 1000}


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def candidates(repo):
    for base in (repo, repo / "notebooks"):
        for folder in (base, *base.glob("ForesightAI_Pilot01*_results"),
                       *base.glob("ForesightAI_Development*_results"), *base.glob("ForesightAI_Final11_results")):
            if folder.is_dir():
                for p in folder.glob("ForesightAI_*.zip"):
                    if PATTERN.fullmatch(p.name):
                        yield p


def publish_bytes(target, data):
    if target.exists():
        if target.read_bytes() != data:
            raise ValueError(f"Existing file differs; retained without overwrite: {target.name}")
        return
    with tempfile.NamedTemporaryFile(dir=target.parent, suffix=".partial", delete=False) as f:
        temp = Path(f.name)
        f.write(data)
    try:
        if target.exists():
            if target.read_bytes() != data:
                raise ValueError(f"Existing file differs: {target.name}")
        else:
            temp.rename(target)
    finally:
        temp.unlink(missing_ok=True)


def sync_one(source, dest):
    stage, run_id = PATTERN.fullmatch(source.name).groups()
    start = source.stat()
    digest = sha256(source)
    with zipfile.ZipFile(source) as z:
        required = {"manifest.json", "cases.json", "responses.json", "metrics.csv",
                    "human_review_blank.csv", "review_key_private.json", "README.txt"}
        # Earlier Development03 exports may not contain README.txt.
        if stage == "Development03":
            required.remove("README.txt")
        if not required.issubset(z.namelist()) or z.testzip() is not None:
            raise ValueError("Incomplete or corrupt archive")
        rows = json.loads(z.read("responses.json"))
        if not isinstance(rows, list) or len(rows) != COUNTS[stage]:
            raise ValueError("Response count is incomplete")
        if stage != "Pilot01":
            planned = json.loads(z.read("planned_trials.json"))
            ids = {r["trial_id"] for r in rows}
            if len(ids) != COUNTS[stage] or ids != {r["trial_id"] for r in planned} or len(planned) != COUNTS[stage]:
                raise ValueError("Trial IDs are incomplete")
        metrics = z.read("metrics.csv")
    target = dest / source.name
    if target.exists():
        if sha256(target) != digest:
            raise ValueError(f"Existing ZIP differs; retained without overwrite: {target.name}")
    else:
        with tempfile.NamedTemporaryFile(dir=dest, suffix=".partial", delete=False) as f:
            temp = Path(f.name)
        try:
            shutil.copyfile(source, temp)
            end = source.stat()
            if (start.st_size, start.st_mtime_ns) != (end.st_size, end.st_mtime_ns) or sha256(temp) != digest:
                raise ValueError("Source changed during copy")
            if target.exists():
                if sha256(target) != digest:
                    raise ValueError("Destination conflict")
            else:
                temp.rename(target)
        finally:
            temp.unlink(missing_ok=True)
    summary = {"archive": source.name, "stage": stage, "run_id": run_id,
               "responses": len(rows), "bytes": start.st_size, "sha256": digest}
    publish_bytes(dest / (source.stem + "_summary.json"),
                  (json.dumps(summary, indent=2) + "\n").encode("utf-8"))
    publish_bytes(dest / (source.stem + "_metrics.csv"), metrics)
    logging.info("Verified local Drive copy: %s (%s bytes)", source.name, start.st_size)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--config", required=True, type=Path)
    args = p.parse_args()
    logging.basicConfig(filename=args.config.parent / "sync.log", level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s", encoding="utf-8")
    config = json.loads(args.config.read_text(encoding="utf-8-sig"))
    repo, dest = Path(config["repo"]), Path(config["destination"])
    if not repo.is_dir() or not dest.is_dir():
        logging.error("Repository or authorized Drive destination unavailable.")
        return 1
    paths = sorted(set(candidates(repo)))
    failures = 0
    for path in paths:
        try:
            sync_one(path, dest)
        except (OSError, ValueError, KeyError, zipfile.BadZipFile, RuntimeError) as e:
            failures += 1
            logging.warning("Skipped %s: %s", path.name, e)
    logging.info("Checked %d archives; %d skipped or failed", len(paths), failures)
    print(f"Checked {len(paths)} archives; {failures} skipped or failed. See sync.log.")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
