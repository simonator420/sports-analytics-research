"""Auditable feature validity decisions made on training data only.

Statistical equivalence is evidence for review, not proof of temporal leakage.
Explicit provenance can resolve that uncertainty.
"""
from dataclasses import asdict, dataclass
from typing import Literal, Mapping, Optional
import re
import pandas as pd

Decision = Literal["allow", "exclude", "require_clarification"]


@dataclass(frozen=True)
class FeatureDecision:
    feature: str
    issue_type: str
    evidence: dict
    confidence: float
    available_at_prediction: Optional[bool]
    decision: Decision

    def to_dict(self):
        return asdict(self)


def _equivalence(x: pd.Series, y: pd.Series) -> float:
    """Best one-to-one mapping accuracy, including encoded target labels."""
    valid = x.notna() & y.notna()
    if valid.sum() < 30 or x[valid].nunique() > 25 or y[valid].nunique() > 25:
        return 0.0
    tab = pd.crosstab(x[valid].astype(str), y[valid].astype(str))
    if tab.empty:
        return 0.0
    # A proxy can use a different code for each target category.
    return float(tab.max(axis=1).sum() / tab.values.sum())


def decide_features(
    frame: pd.DataFrame,
    target: str,
    provenance: Optional[Mapping[str, Mapping]] = None,
) -> list[FeatureDecision]:
    """Return one decision per predictor; unknown high-risk features are blocked.

    provenance entries may contain ``available_at_prediction`` and ``derived_from``.
    Values are assessed on the supplied frame, which callers must restrict to training data.
    """
    if target not in frame:
        raise ValueError(f"Missing target: {target}")
    provenance = provenance or {}
    y = frame[target]
    decisions = []
    target_tokens = set(re.findall(r"[a-z0-9]+", target.lower()))
    for name in frame.columns:
        if name == target:
            continue
        x = frame[name]
        meta = provenance.get(name, {})
        available = meta.get("available_at_prediction")
        if available not in (True, False, None):
            raise ValueError(f"Invalid availability for {name}")
        derived = set(meta.get("derived_from", []))
        equivalence = _equivalence(x, y)
        tokens = set(re.findall(r"[a-z0-9]+", name.lower()))
        alias = bool(target_tokens and target_tokens <= tokens)
        post_name = bool(tokens & {"post", "final", "outcome", "result"})
        evidence = {"target_mapping_accuracy": round(equivalence, 6),
                    "target_alias_name": alias, "post_outcome_name": post_name,
                    "derived_from_target": target in derived,
                    "provenance": dict(meta)}
        if available is False or target in derived:
            decision, issue, confidence = "exclude", "provenance", 1.0
        elif available is True:
            decision, issue, confidence = "allow", "confirmed_pre_outcome", 1.0
        elif equivalence >= 0.995 or alias or post_name:
            decision, issue, confidence = "require_clarification", "possible_leakage", max(equivalence, .7)
        else:
            decision, issue, confidence = "allow", "no_high_risk_evidence", 0.5
        decisions.append(FeatureDecision(name, issue, evidence, confidence, available, decision))
    return decisions


def apply_decisions(plan, decisions: list[FeatureDecision]):
    """Attach immutable policy outcomes to an ActionPlan before evaluation."""
    from dataclasses import replace
    return replace(
        plan,
        excluded_columns=sorted(set(plan.excluded_columns) | {d.feature for d in decisions if d.decision == "exclude"}),
        blocked_columns=sorted(set(plan.blocked_columns) | {d.feature for d in decisions if d.decision == "require_clarification"}),
    )
