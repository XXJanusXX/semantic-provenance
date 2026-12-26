"""Synthetic-only B3 semantic validation/reconciliation development orchestration.

This is a fixture harness, not a B3 model runner or research execution tool.
It accepts only repository-generated SyntheticBoundaryCase instances.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

from semantic_reconciliation import ReconciliationReport, reconcile_semantic_records
from semantic_validation import ValidationReport, validate_semantic_record
from semantic_provenance import sha256_digest
from synthetic_cases import SyntheticBoundaryCase, generate_synthetic_boundary_cases


class B3DevelopmentError(ValueError):
    """Raised when a request falls outside the synthetic development boundary."""


@dataclass(frozen=True, slots=True)
class B3DevelopmentResult:
    case_id: str
    source_digest: str
    target_digest: str
    source_validation: ValidationReport
    target_validation: ValidationReport
    reconciliation: ReconciliationReport
    evidence_scope: str = "SYNTHETIC_DEVELOPMENT_ONLY"
    confirmatory: bool = False

    def to_evidence_dict(self) -> dict[str, Any]:
        return {
            "case_id": self.case_id,
            "source_digest": self.source_digest,
            "target_digest": self.target_digest,
            "source_validation": {
                "valid": self.source_validation.valid,
                "issues": [asdict(issue) for issue in self.source_validation.issues],
            },
            "target_validation": {
                "valid": self.target_validation.valid,
                "issues": [asdict(issue) for issue in self.target_validation.issues],
            },
            "reconciliation": [
                {
                    "collection": change.collection,
                    "item_id": change.item_id,
                    "change_type": change.change_type.value,
                    "rationale": change.rationale,
                }
                for change in self.reconciliation.changes
            ],
            "evidence_scope": self.evidence_scope,
            "confirmatory": self.confirmatory,
        }


class B3SyntheticDevelopmentOrchestrator:
    """Run LENS validation and reconciliation over a registered synthetic fixture."""

    def __init__(self) -> None:
        self._fixtures = {case.case_id: case for case in generate_synthetic_boundary_cases()}

    def run_case(self, case: SyntheticBoundaryCase) -> B3DevelopmentResult:
        if not isinstance(case, SyntheticBoundaryCase):
            raise B3DevelopmentError("only SyntheticBoundaryCase inputs are accepted")
        registered = self._fixtures.get(case.case_id)
        if registered is None or case != registered:
            raise B3DevelopmentError("case is not an unchanged registered synthetic fixture")

        source = dict(case.source_record)
        target = dict(case.target_record)
        source["record_id"] = f"{case.case_id}:source"
        target["record_id"] = f"{case.case_id}:target"
        source_report = validate_semantic_record(source)
        target_report = validate_semantic_record(target)
        if not source_report.valid or not target_report.valid:
            raise B3DevelopmentError(
                f"synthetic fixture failed semantic validation: {case.case_id}"
            )
        reconciliation = reconcile_semantic_records(source, target)
        return B3DevelopmentResult(
            case_id=case.case_id,
            source_digest=sha256_digest(source),
            target_digest=sha256_digest(target),
            source_validation=source_report,
            target_validation=target_report,
            reconciliation=reconciliation,
        )


__all__ = ["B3DevelopmentError", "B3DevelopmentResult", "B3SyntheticDevelopmentOrchestrator"]
