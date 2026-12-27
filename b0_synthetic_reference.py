"""Synthetic-only B0 direct-transformation reference diagnostics.

The runner consumes repository-registered source/target fixture pairs. It does
not perform a live transformation, infer determinism, or authorize research runs.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

from semantic_provenance import sha256_digest
from semantic_reconciliation import ReconciliationReport, reconcile_semantic_records
from semantic_validation import ValidationReport, validate_semantic_record
from synthetic_cases import SyntheticBoundaryCase, generate_synthetic_boundary_cases


class B0ReferenceError(ValueError):
    """Raised when inputs fall outside the registered synthetic fixture boundary."""


@dataclass(frozen=True, slots=True)
class B0ReferenceResult:
    case_id: str
    source_digest: str
    target_digest: str
    source_validation: ValidationReport
    target_validation: ValidationReport
    reconciliation: ReconciliationReport
    evidence_scope: str = "SYNTHETIC_B0_REFERENCE_ONLY"
    confirmatory: bool = False
    execution_authorized: bool = False
    transformation_executed: bool = False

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
            "execution_authorized": self.execution_authorized,
            "transformation_executed": self.transformation_executed,
        }


class B0SyntheticReferenceRunner:
    """Validate and reconcile unchanged, repository-registered synthetic pairs."""

    def __init__(self) -> None:
        self._fixtures = {
            case.case_id: case for case in generate_synthetic_boundary_cases()
        }

    def run_case(self, case: SyntheticBoundaryCase) -> B0ReferenceResult:
        if not isinstance(case, SyntheticBoundaryCase):
            raise B0ReferenceError("only SyntheticBoundaryCase inputs are accepted")
        registered = self._fixtures.get(case.case_id)
        if registered is None or case != registered:
            raise B0ReferenceError(
                "case is not an unchanged registered synthetic fixture"
            )

        source = dict(case.source_record)
        target = dict(case.target_record)
        source["record_id"] = f"{case.case_id}:source"
        target["record_id"] = f"{case.case_id}:target"
        source_report = validate_semantic_record(source)
        target_report = validate_semantic_record(target)
        if not source_report.valid or not target_report.valid:
            raise B0ReferenceError(
                f"registered synthetic fixture failed semantic validation: {case.case_id}"
            )

        return B0ReferenceResult(
            case_id=case.case_id,
            source_digest=sha256_digest(source),
            target_digest=sha256_digest(target),
            source_validation=source_report,
            target_validation=target_report,
            reconciliation=reconcile_semantic_records(source, target),
        )


__all__ = ["B0ReferenceError", "B0ReferenceResult", "B0SyntheticReferenceRunner"]
