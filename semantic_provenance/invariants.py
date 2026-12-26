"""Semantic invariant contracts and observation-bounded evaluation."""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Any


class InvariantStatus(StrEnum):
    PASS = "PASS"
    FAIL = "FAIL"
    UNKNOWN = "UNKNOWN"
    NOT_APPLICABLE = "NOT_APPLICABLE"


@dataclass(frozen=True, slots=True)
class InvariantDefinition:
    invariant_id: str
    description: str
    semantic_path: str
    criticality: str = "REQUIRED"

    def __post_init__(self) -> None:
        if not self.invariant_id.strip():
            raise ValueError("invariant_id must be non-empty")
        if not self.description.strip():
            raise ValueError("description must be non-empty")
        if not self.semantic_path.strip():
            raise ValueError("semantic_path must be non-empty")
        if self.criticality not in {"REQUIRED", "OPTIONAL"}:
            raise ValueError("criticality must be REQUIRED or OPTIONAL")


@dataclass(frozen=True, slots=True)
class InvariantObservation:
    invariant_id: str
    status: InvariantStatus
    source_value: Any = None
    target_value: Any = None
    rationale: str = ""
    evidence_ref: str | None = None


@dataclass(frozen=True, slots=True)
class EvaluationReport:
    total: int
    applicable: int
    passed: int
    failed: int
    unknown: int
    not_applicable: int
    semantic_fidelity: float | None
    semantic_loss: float | None
    observations: tuple[InvariantObservation, ...]

    @property
    def has_material_failure(self) -> bool:
        return self.failed > 0


def evaluate_invariants(
    definitions: tuple[InvariantDefinition, ...] | list[InvariantDefinition],
    observations: tuple[InvariantObservation, ...] | list[InvariantObservation],
) -> EvaluationReport:
    """Reconcile declared invariants and observations without treating UNKNOWN as PASS.

    The score denominators include only determinate, applicable outcomes.
    UNKNOWN and NOT_APPLICABLE are counted separately and never imputed as zero.
    Callers must retain report-level UNKNOWN counts alongside any fidelity score.
    """
    definition_ids = [item.invariant_id for item in definitions]
    if len(definition_ids) != len(set(definition_ids)):
        raise ValueError("invariant definitions contain duplicate IDs")

    observation_ids = [item.invariant_id for item in observations]
    if len(observation_ids) != len(set(observation_ids)):
        raise ValueError("observations contain duplicate invariant IDs")

    unknown_ids = sorted(set(observation_ids) - set(definition_ids))
    if unknown_ids:
        raise ValueError(f"observations contain undeclared invariant IDs: {unknown_ids}")

    by_id = {item.invariant_id: item for item in observations}
    reconciled: list[InvariantObservation] = []
    for definition in definitions:
        observation = by_id.get(definition.invariant_id)
        if observation is None:
            reconciled.append(
                InvariantObservation(
                    invariant_id=definition.invariant_id,
                    status=InvariantStatus.UNKNOWN,
                    rationale="No observation supplied for declared invariant.",
                )
            )
        else:
            reconciled.append(observation)

    passed = sum(row.status is InvariantStatus.PASS for row in reconciled)
    failed = sum(row.status is InvariantStatus.FAIL for row in reconciled)
    unknown = sum(row.status is InvariantStatus.UNKNOWN for row in reconciled)
    not_applicable = sum(
        row.status is InvariantStatus.NOT_APPLICABLE for row in reconciled
    )
    determinate = passed + failed
    fidelity = passed / determinate if determinate else None
    loss = failed / determinate if determinate else None

    return EvaluationReport(
        total=len(definitions),
        applicable=determinate + unknown,
        passed=passed,
        failed=failed,
        unknown=unknown,
        not_applicable=not_applicable,
        semantic_fidelity=fidelity,
        semantic_loss=loss,
        observations=tuple(reconciled),
    )
