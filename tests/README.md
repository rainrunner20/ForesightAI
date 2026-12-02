# Automated checks

## Current notebook development

- `test_pilot_runner.py`: Pilot 01 runner.
- `test_social_controls.py`: Notebook 03 helper.
- `test_consistency_controls.py`: Notebook 05 helper.
- `test_structured_verification.py`: Notebook 07 helper.

Notebook 07 runs its own three CPU tests during preflight. These checks do not establish GPU performance or research accuracy.

## Earlier engine

Other test modules cover the earlier Python engine, stance classifier, metrics, dataset preparation, evidence audit, token controls, and trace/diffusion-related prototype behavior. Keep their paths stable for CI and reproducibility.

Run the suite from the repository root with `python -m unittest discover -s tests -v` in an appropriate environment. Do not launch a second GPU inference run while another is running. Passing software tests is not evidence that an experimental safeguard works.
