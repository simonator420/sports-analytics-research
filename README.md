# Sports analytics research software and results

This repository contains software for feature provenance checks and executable restrictions, together with archived result files and prediction records for the reported analyses. Figures, manuscript drafts, logs, API prompts/responses, unrelated application files, and third-party source datasets are not included.

## Contents

- `code/src/`: feature provenance policy, pipeline executor, profiler, and shared schemas.
- `code/verify_archive.py`: recalculates held-out basketball and football macro-F1 values and checks the provenance robustness totals.
- `results/`: archived predictions, aggregate results, repeat summaries, historical benchmark values, provenance decisions, and result tables.
- `SHA256SUMS`: integrity hashes for the included files.

## Reproduction scope

The included result and prediction files allow independent recalculation of reported metrics and inspection of executed feature restrictions. Historical benchmark and model-training results are archived outputs; this repository alone does not retrain every model.

### Source data

Basketball source files are not included because redistribution terms have not been verified. Obtain the exact data from the original sources identified by the study and confirm their terms before redistributing them.

Football results use StatsBomb Open Data, FA Women's Super League 2018/19–2020/21. Obtain the data directly from `https://github.com/statsbomb/open-data`. The StatsBomb agreement prohibits redistributing its data. Published analysis must credit StatsBomb and use its brand logo as required by its terms.

The reported splits, seeds, sample sizes, row counts, and methodological qualifications are documented in the associated research report. Archived LLM outputs are included as results; rerunning those analyses requires a paid provider API and may produce different responses.

## Verification

Python 3.13 was used for the evidence package. Install dependencies with `pip install -r requirements.txt`, then run:

```bash
python code/verify_archive.py
```

The current archived outputs pass 38/38 metric and robustness checks. No API key is needed to inspect or recalculate these outputs.

Before depositing this repository, add the final publication citation and confirm the applicable licenses. Do not upload source datasets unless redistribution permission has been confirmed.
