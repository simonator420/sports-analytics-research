# DKE sports analytics reproducibility package

This small release contains the core feature-policy implementation and the machine-readable result files needed to inspect the manuscript's reported analyses. Figures, manuscript drafts, logs, API prompts/responses, unrelated application files, and raw third-party datasets are intentionally excluded.

## Contents

- `code/src/`: feature provenance policy, pipeline executor, profiler, and shared schemas used by the enforcement mechanism.
- `results/`: archived predictions, aggregate results, repeat summaries, historical benchmark values, provenance decisions, and manuscript tables.
- `data/`: reserved for no source datasets. The source data were not redistributed in this deposit because redistribution rights were not established for the NBA data, and the StatsBomb agreement prohibits distributing the data.
- `SHA256SUMS`: integrity hashes for every included file.

## Reproduction scope

The included result and prediction files allow independent recalculation of reported metrics and inspection of executed feature restrictions. The feature-policy source is included. This compact deposit does **not** contain the complete experiment runners, third-party raw inputs, or all dependencies needed to retrain every model from scratch. Historical benchmark and model-training results are archived outputs; they must not be described as fully rerun from this deposit alone.

Input data needed for full reruns:

- Basketball development and confirmation data: obtain from the source records described in the manuscript and local project data manifest. The exact redistributed NBA datasets are omitted because their redistribution terms have not been verified.
- Football: StatsBomb Open Data, FA Women's Super League 2018/19–2020/21. Obtain directly from `https://github.com/statsbomb/open-data`. The StatsBomb agreement prohibits redistributing its data. Any publication of analyses must credit StatsBomb and use its brand logo as required by its terms.

The reported splits, seeds, sample sizes, row counts, limits, and key methodological qualifications are documented in the manuscript and its methods section. LLM outputs are archived results; reproducing them requires a paid provider API and may not produce identical responses.

## Minimal verification

Python 3.13 was used for the evidence package. Run `python code/verify_archive.py` to recalculate the held-out basketball and football macro-F1 values and check the nine-scenario robustness totals; the current archive passes 38/38 checks. Prediction-level outcomes are in the corresponding `*_predictions.csv` files. No API key is needed to inspect or recalculate these archived outputs.

Before Zenodo publication, add the final manuscript citation/DOI and choose the license for the authors' code and generated result files. Do not upload the excluded source datasets unless redistribution permission has been confirmed.
