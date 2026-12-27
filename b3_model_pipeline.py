"""Synthetic-only B3 model-output validation pipeline.

The caller supplies the exact task/system instructions and versioned schemas.
This module performs one explicit Ollama transformation on a registered synthetic
fixture, strict output validation, registry-structure validation, diagnostic
invariant comparison and reconciliation. It does not establish semantic truth or
authorize research runs.
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from typing import Any

from b3_invariant_observations import B3InvariantEvaluation, evaluate_b3_invariants
from b3_structured_output import B3StructuredOutput, parse_b3_structured_output
from invariant_registry import InvariantRegistryReport, validate_invariant_registry
from ollama_adapter import OllamaChatAdapter, OllamaTransformResult
from ollama_condition_manifest import build_model_condition_fields
from semantic_reconciliation import ReconciliationReport, reconcile_semantic_records
from semantic_validation import ValidationReport
from synthetic_cases import SyntheticBoundaryCase, generate_synthetic_boundary_cases


class B3ModelDevelopmentError(ValueError):
    """Raised when B3 model development inputs violate the synthetic boundary."""


@dataclass(frozen=True, slots=True)
class B3ModelDevelopmentResult:
    case_id: str
    source_digest: str
    target_digest: str
    source_validation: ValidationReport
    target_validation: B3StructuredOutput
    reconciliation: ReconciliationReport
    registry_report: InvariantRegistryReport
    invariant_evaluation: B3InvariantEvaluation
    transform: OllamaTransformResult
    model_condition_fields: dict[str, Any]
    evidence_scope: str = "SYNTHETIC_MODEL_DEVELOPMENT_ONLY"
    confirmatory: bool = False
    execution_authorized: bool = False
    invariant_evaluation_performed: bool = True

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
                "valid": self.target_validation.validation.valid,
                "output_digest": self.target_validation.output_digest,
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
            "registry": {
                "registry_id": self.registry_report.registry_id,
                "registry_version": self.registry_report.registry_version,
                "semantic_schema_version": self.registry_report.semantic_schema_version,
                "invariant_count": self.registry_report.invariant_count,
                "registry_digest": self.registry_report.registry_digest,
                "invariant_ids": list(self.registry_report.invariant_ids),
                "status": "STRUCTURE_VALIDATED_ONLY",
            },
            "invariant_evaluation": self.invariant_evaluation.to_evidence_dict(),
            "transform": self.transform.to_evidence_dict(),
            "model_condition_fields": self.model_condition_fields,
            "evidence_scope": self.evidence_scope,
            "confirmatory": self.confirmatory,
            "execution_authorized": self.execution_authorized,
            "invariant_evaluation_performed": self.invariant_evaluation_performed,
        }


class B3SyntheticModelPipeline:
    """Run one caller-configured B3 transformation against a registered fixture."""

    def __init__(self) -> None:
        self._fixtures = {case.case_id: case for case in generate_synthetic_boundary_cases()}

    def run_case(
        self,
        case: SyntheticBoundaryCase,
        *,
        adapter: OllamaChatAdapter,
        task_instruction: str,
        system_instruction: str,
        semantic_schema: dict[str, Any],
        invariant_registry: dict[str, Any],
        invariant_registry_schema: dict[str, Any],
        comparison_pair_id: str,
    ) -> B3ModelDevelopmentResult:
        if not isinstance(case, SyntheticBoundaryCase):
            raise B3ModelDevelopmentError("only SyntheticBoundaryCase inputs are accepted")
        registered = self._fixtures.get(case.case_id)
        if registered is None or case != registered:
            raise B3ModelDevelopmentError("case is not an unchanged registered synthetic fixture")
        if not isinstance(adapter, OllamaChatAdapter):
            raise B3ModelDevelopmentError("adapter must be an OllamaChatAdapter")
        identity = adapter.model_identity
        if identity is None:
            raise B3ModelDevelopmentError("B3 model development requires resolved model identity")
        if not isinstance(task_instruction, str) or not task_instruction.strip():
            raise B3ModelDevelopmentError("task_instruction must be supplied explicitly")
        if not isinstance(system_instruction, str) or not system_instruction.strip():
            raise B3ModelDevelopmentError("system_instruction must be supplied explicitly")
        if not isinstance(comparison_pair_id, str) or not comparison_pair_id.strip():
            raise B3ModelDevelopmentError("comparison_pair_id must be non-empty")

        source = dict(case.source_record)
        source["record_id"] = f"{case.case_id}:source"
        source_text = json.dumps(source, ensure_ascii=False, separators=(",", ":"))
        source_json = parse_b3_structured_output(
            source_text, schema=semantic_schema, expected_record_id=f"{case.case_id}:source"
        )
        registry_report = validate_invariant_registry(
            invariant_registry, invariant_registry_schema
        )
        if registry_report.semantic_schema_version != source["schema_version"]:
            raise B3ModelDevelopmentError(
                "invariant registry semantic schema version does not match source record"
            )

        # Only invoke the model after all caller-supplied contracts have passed validation.
        transform = adapter.transform(
            source_text,
            task_instruction=task_instruction,
            system_instruction=system_instruction,
            format=semantic_schema,
        )
        if transform.model_digest != identity.model_digest:
            raise B3ModelDevelopmentError("transform is not bound to the adapter model identity")
        if transform.model_identity_evidence is None:
            raise B3ModelDevelopmentError("transform is missing model identity evidence")

        target = parse_b3_structured_output(
            transform.content,
            schema=semantic_schema,
            expected_record_id=f"{case.case_id}:target",
        )
        reconciliation = reconcile_semantic_records(source_json.record, target.record)
        invariant_evaluation = evaluate_b3_invariants(
            source_json.record,
            target.record,
            invariant_registry,
            registry_report,
            evidence_prefix=f"{case.case_id}:B3",
        )
        model_fields = build_model_condition_fields(
            condition_id="B3",
            comparison_pair_id=comparison_pair_id,
            identity=identity,
            transform=transform,
        )
        return B3ModelDevelopmentResult(
            case_id=case.case_id,
            source_digest=source_json.output_digest,
            target_digest=target.output_digest,
            source_validation=source_json.validation,
            target_validation=target,
            reconciliation=reconciliation,
            registry_report=registry_report,
            invariant_evaluation=invariant_evaluation,
            transform=transform,
            model_condition_fields=model_fields,
        )


__all__ = ["B3ModelDevelopmentError", "B3ModelDevelopmentResult", "B3SyntheticModelPipeline"]
