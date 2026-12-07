"""Recalculate headline archived metrics from the included prediction records."""
from pathlib import Path
import pandas as pd
from sklearn.metrics import f1_score

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
checks = []

def check(name, ok, detail):
    checks.append((name, bool(ok), detail))

# Confirmatory basketball metrics are macro-F1 over the included held-out predictions.
cp = pd.read_csv(R / "basketball_confirmation_predictions.csv")
cr = pd.read_csv(R / "basketball_confirmation_results.csv")
for row in cr.itertuples():
    pred = cp[(cp.scenario == row.scenario) & (cp.arm == row.arm)]
    score = f1_score(pred.actual, pred.predicted, average="macro")
    check(f"basketball:{row.scenario}:{row.arm}", abs(score-row.macro_f1) < 1e-12, score)

# Football table scores use the same test predictions, one row per arm.
fp = pd.read_csv(R / "football_temporal_predictions.csv")
fr = pd.read_csv(R / "football_temporal_results.csv")
for row in fr.itertuples():
    pred = fp[fp.arm == row.arm]
    score = f1_score(pred.actual, pred.predicted, average="macro")
    check(f"football:{row.arm}", abs(score-row.test_macro_f1) < 1e-12, score)

# The robustness outcomes are summarized from nine constructed scenarios.
rob = pd.read_csv(R / "provenance_robustness.csv")
check("robustness_scenarios", len(rob) == 9, len(rob))
check("robustness_unsafe_executions", int(((rob.status == "executed") & (rob.invalid_executed > 0)).sum()) == 3,
      int(((rob.status == "executed") & (rob.invalid_executed > 0)).sum()))

failed = [x for x in checks if not x[1]]
for name, ok, detail in checks:
    print(f"{'PASS' if ok else 'FAIL'}\t{name}\t{detail}")
print(f"\n{len(checks)-len(failed)}/{len(checks)} checks passed")
if failed:
    raise SystemExit(1)
