# Checking the project locally

Run these commands from the repository root.

```bash
python -m unittest discover -s tests -v
node --test tests/journey_concepts.test.cjs
python -m tools.check_art_scoring
```

The Python tests cover the experiment runners, scoring rules, demo and earlier utilities. The JavaScript check covers how Journey labels events.

The last command uses known answers from the public ART file. The original matcher misses all 20 exact sentences. Removing the last period on both sides gives 20 matches. The separate ranking check accepts 20 correct lists. [Why this matters](../docs/ART_SCORING.md)

These checks do not load Qwen or reproduce the private responses. A check can confirm what a scoring rule does while also showing that the rule needs work.

## Quick checks for an extracted project

Run these from the folder containing the main [README](../README.md) with Python 3.10 or newer. They use the files included in the ZIP.

| Check | Command |
|---|---|
| Sample sizes, unique case IDs and answer keys | `python -m unittest discover -s tests -p test_published_cases.py` |
| ART reference format and scoring behavior | `python -m unittest discover -s tests -p test_art_scoring_audit.py` |
| Local links and images in the main guides | `python -m unittest discover -s tests -p test_project_links.py` |

A link failure names the page and destination. Extract the entire project before running the checks so the relative paths stay intact. The link check skips external websites and page anchors.
