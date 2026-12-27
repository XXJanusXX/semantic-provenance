"""Case-level semantic measurement records with explicit denominators.

These records expose prototype software measurements only. They do not define
or override confirmatory estimands in the approved Statistical Analysis Plan.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import isclose, isfinite
from typing import Any

from semantic_provenance import EvaluationReport, InvariantStatus


@dataclass(frozen=True, slots=True)
class CaseMeasurement:
    case_id: str
    condition_id: str
    total: int
    passed: int
    failed: int
    unknown: int
    not_applicable: int
    introduced: int
    critical_failed: int
    determinate_denominator: int
    prototype_semantic_fidelity: float | None
    prototype_semantic_loss: float | None
    status_counts: dict[str, int]
    measurement_contract: str = "LENS-PROTOTYPE-MEASUREMENT-0.1.0"

    def to_dict(self) -> dict[str, Any]:
        return {
            "measurement_contract": self.measurement_contract,
            "case_id": self.case_id,
            "condition_id": self.condition_id,
            "counts": {
                "total": self.total,
                "passed": self.passed,
                "failed": self.failed,
                "unknown": self.unknown,
                "not_applicable": self.not_applicable,
                "introduced": self.introduced,
                "critical_failed": self.critical_failed,
            },
            "determinate_denominator": self.determinate_denominator,
            "prototype_semantic_fidelity": self.prototype_semantic_fidelity,
            "prototype_semantic_loss": self.prototype_semantic_loss,
            "status_counts": dict(self.status_counts),
        }


def build_case_measurement(
    case_id: str,
    condition_id: str,
    report: EvaluationReport,
) -> CaseMeasurement:
    """Validate and preserve one case's full invariant-status accounting."""
    for name, value in (("case_id", case_id), ("condition_id", condition_id)):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{name} must be a non-empty string")
    if not isinstance(report, EvaluationReport):
        raise TypeError("report must be an EvaluationReport")

    counts = {
        InvariantStatus.PASS.value: report.passed,
        InvariantStatus.FAIL.value: report.failed,
        InvariantStatus.UNKNOWN.value: report.unknown,
        InvariantStatus.NOT_APPLICABLE.value: report.not_applicable,
        InvariantStatus.INTRODUCED.value: report.introduced,
    }
    integer_counts = (
        report.total, report.applicable, report.passed, report.failed,
        report.unknown, report.not_applicable, report.introduced, report.critical_failed,
    )
    if any(isinstance(value, bool) or not isinstance(value, int) or value < 0
           for value in integer_counts):
        raise ValueError("evaluation counts must be non-negative integers")
    if sum(counts.values()) != report.total:
        raise ValueError("status counts must sum to total")
    if report.critical_failed > report.failed:
        raise ValueError("critical_failed cannot exceed failed")
    denominator = report.passed + report.failed
    expected_applicable = denominator + report.unknown + report.introduced
    if report.applicable != expected_applicable:
        raise ValueError("applicable count is inconsistent with prototype status accounting")

    fidelity = report.passed / denominator if denominator else None
    loss = report.failed / denominator if denominator else None
    if report.semantic_fidelity is None:
        if fidelity is not None:
            raise ValueError("semantic_fidelity is missing despite a non-zero denominator")
    elif not isfinite(report.semantic_fidelity) or not isclose(
        report.semantic_fidelity, fidelity, rel_tol=1e-12, abs_tol=1e-12
    ):
        raise ValueError("semantic_fidelity does not match counts and denominator")
    if report.semantic_loss is None:
        if loss is not None:
            raise ValueError("semantic_loss is missing despite a non-zero denominator")
    elif not isfinite(report.semantic_loss) or not isclose(
        report.semantic_loss, loss, rel_tol=1e-12, abs_tol=1e-12
    ):
        raise ValueError("semantic_loss does not match counts and denominator")

    return CaseMeasurement(
        case_id=case_id,
        condition_id=condition_id,
        total=report.total,
        passed=report.passed,
        failed=report.failed,
        unknown=report.unknown,
        not_applicable=report.not_applicable,
        introduced=report.introduced,
        critical_failed=report.critical_failed,
        determinate_denominator=denominator,
        prototype_semantic_fidelity=fidelity,
        prototype_semantic_loss=loss,
        status_counts=counts,
    )


__all__ = ["CaseMeasurement", "build_case_measurement"]
