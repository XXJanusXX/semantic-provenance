"""Diagnostic invariant observations for synthetic B3 development runs.

This module evaluates caller-supplied registry paths against structured source and
target records. It is not an approved registry, confirmatory endpoint or research
authorization mechanism.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from invariant_registry import InvariantRegistryReport
from semantic_paths import SemanticPathError, resolve_semantic_path
from semantic_provenance import (
    EvaluationReport,
    InvariantDefinition,
    InvariantObservation,
    InvariantStatus,
    compare_invariant_values,
    evaluate_invariants,
    sha256_digest,
)
from semantic_validation import (
    ApplicabilityStatus,
    evaluate_applicability,
)


class B3InvariantObservationError(ValueError):
    """Raised when a registry cannot be evaluated without guessing."""


@dataclass(frozen=True, slots=True)
class B3InvariantEvaluation:
    registry_id: str | None
    registry_version: str
    registry_digest: str
    semantic_schema_version: str
    source_digest: str
    target_digest: str
    report: EvaluationReport
    evidence_scope: str = "SYNTHETIC_MODEL_DEVELOPMENT_ONLY"
    confirmatory: bool = False
    execution_authorized: bool = False
    approved_registry: bool = False

    def to_evidence_dict(self) -> dict[str, Any]:
        return {
            "registry": {
                "registry_id": self.registry_id,
                "registry_version": self.registry_version,
                "registry_digest": self.registry_digest,
                "semantic_schema_version": self.semantic_schema_version,
                "approved": self.approved_registry,
            },
            "source_digest": self.source_digest,
            "target_digest": self.target_digest,
            "evaluation": {
                "total": self.report.total,
                "applicable": self.report.applicable,
                "passed": self.report.passed,
                "failed": self.report.failed,
                "unknown": self.report.unknown,
                "not_applicable": self.report.not_applicable,
                "introduced": self.report.introduced,
                "critical_failed": self.report.critical_failed,
                "semantic_fidelity": self.report.semantic_fidelity,
                "semantic_loss": self.report.semantic_loss,
                "observations": [
                    {
                        "invariant_id": item.invariant_id,
                        "status": item.status.value,
                        "source_value": item.source_value,
                        "target_value": item.target_value,
                        "rationale": item.rationale,
                        "evidence_ref": item.evidence_ref,
                    }
                    for item in self.report.observations
                ],
            },
            "evidence_scope": self.evidence_scope,
            "confirmatory": self.confirmatory,
            "execution_authorized": self.execution_authorized,
        }


def evaluate_b3_invariants(
    source_record: Mapping[str, Any],
    target_record: Mapping[str, Any],
    registry: Mapping[str, Any],
    registry_report: InvariantRegistryReport,
    *,
    contextual_applicability: Mapping[str, bool] | None = None,
    evidence_prefix: str = "synthetic",
) -> B3InvariantEvaluation:
    """Resolve and compare registered paths; unresolved context remains UNKNOWN."""
    if not isinstance(source_record, Mapping) or not isinstance(target_record, Mapping):
        raise B3InvariantObservationError("source and target records must be objects")
    if not isinstance(registry, Mapping):
        raise B3InvariantObservationError("registry must be an object")
    try:
        source_digest = sha256_digest(dict(source_record))
        target_digest = sha256_digest(dict(target_record))
    except (TypeError, ValueError) as exc:
        raise B3InvariantObservationError("source or target is not canonical finite JSON") from exc
    if sha256_digest(dict(registry)) != registry_report.registry_digest:
        raise B3InvariantObservationError("registry digest does not match validated registry report")
    invariants = registry.get("invariants")
    if not isinstance(invariants, list):
        raise B3InvariantObservationError("registry invariants must be an array")

    definitions: list[InvariantDefinition] = []
    observations: list[InvariantObservation] = []
    for item in invariants:
        if not isinstance(item, Mapping):
            raise B3InvariantObservationError("registry invariant must be an object")
        identifier = item.get("invariant_id")
        path = item.get("semantic_path")
        comparator = item.get("comparator")
        if not isinstance(identifier, str) or not isinstance(path, str):
            raise B3InvariantObservationError("invariant ID and semantic path must be strings")
        comparison = comparator
        try:
            definition = InvariantDefinition(
                invariant_id=identifier,
                description=item["description"],
                semantic_path=path,
                criticality=item["criticality"],
                comparison=comparison,
                tolerance=item.get("tolerance"),
            )
            source = resolve_semantic_path(source_record, path)
            target = resolve_semantic_path(target_record, path)
            applicability = evaluate_applicability(
                item, source_record, context=contextual_applicability
            )
        except (KeyError, TypeError, ValueError, SemanticPathError) as exc:
            raise B3InvariantObservationError(
                f"invariant {identifier!r} cannot be evaluated: {exc}"
            ) from exc

        definitions.append(definition)
        evidence_ref = f"{evidence_prefix}:{identifier}:{path}"
        if not source.present and not target.present:
            observation = InvariantObservation(
                identifier, InvariantStatus.NOT_APPLICABLE,
                rationale="Semantic path is absent from both source and target.",
                evidence_ref=evidence_ref,
            )
        elif applicability.status is ApplicabilityStatus.UNKNOWN:
            observation = InvariantObservation(
                identifier, InvariantStatus.UNKNOWN,
                source_value=source.value if source.present else None,
                target_value=target.value if target.present else None,
                rationale=applicability.rationale,
                evidence_ref=evidence_ref,
            )
        elif not source.present and target.present:
            observation = InvariantObservation(
                identifier, InvariantStatus.INTRODUCED,
                target_value=target.value,
                rationale="Declared semantic path is present only in the target.",
                evidence_ref=evidence_ref,
            )
        elif applicability.status is ApplicabilityStatus.NOT_APPLICABLE:
            observation = InvariantObservation(
                identifier, InvariantStatus.NOT_APPLICABLE,
                source_value=source.value if source.present else None,
                target_value=target.value if target.present else None,
                rationale=applicability.rationale,
                evidence_ref=evidence_ref,
            )
        elif source.present and not target.present:
            observation = InvariantObservation(
                identifier, InvariantStatus.FAIL,
                source_value=source.value,
                rationale="Declared source semantic path is omitted from the target.",
                evidence_ref=evidence_ref,
            )
        else:
            observation = compare_invariant_values(
                definition,
                source.value,
                target.value,
                evidence_ref=evidence_ref,
            )
        observations.append(observation)

    report = evaluate_invariants(definitions, observations)
    return B3InvariantEvaluation(
        registry_id=registry_report.registry_id,
        registry_version=registry_report.registry_version,
        registry_digest=registry_report.registry_digest,
        semantic_schema_version=registry_report.semantic_schema_version,
        source_digest=source_digest,
        target_digest=target_digest,
        report=report,
    )


__all__ = [
    "B3InvariantEvaluation",
    "B3InvariantObservationError",
    "evaluate_b3_invariants",
]
