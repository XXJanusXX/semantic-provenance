import json
from pathlib import Path

import pytest

from b3_model_pipeline import B3ModelDevelopmentError, B3SyntheticModelPipeline
from invariant_registry import InvariantRegistryError
from ollama_adapter import OllamaChatAdapter
from ollama_model_identity import OllamaModelIdentity
from synthetic_cases import generate_synthetic_boundary_cases

ROOT = Path(__file__).parents[1]
SEMANTIC_SCHEMA = json.loads(
    (ROOT / "schemas" / "semantic-representation.schema.json").read_text(encoding="utf-8")
)
REGISTRY_SCHEMA = json.loads(
    (ROOT / "schemas" / "invariant-registry.schema.json").read_text(encoding="utf-8")
)
TEST_REGISTRY = {
    "registry_id": "TEST-ONLY-NOT-APPROVED",
    "registry_version": "0.0.1",
    "semantic_schema_version": "0.1.0",
    "invariants": [
        {
            "invariant_id": "TEST-ENTITY-COUNT",
            "description": "Test-only registry structure fixture",
            "semantic_path": "$.entities",
            "category": "ENTITY",
            "criticality": "REQUIRED",
            "comparator": "EXACT",
            "applicability": "ALWAYS",
        }
    ],
}


class FakeTransport:
    def __init__(self, content):
        self.content = content
        self.calls = []

    def post_json(self, url, payload, timeout):
        self.calls.append((url, payload, timeout))
        return {
            "model": payload["model"],
            "message": {"content": self.content},
            "done": True,
            "created_at": "2026-12-27T00:00:00Z",
            "prompt_eval_count": 10,
            "eval_count": 10,
            "total_duration": 100,
            "load_duration": 10,
        }


def _adapter(content):
    identity = OllamaModelIdentity(
        requested_model="test-model:latest",
        resolved_model="test-model:latest",
        model_digest="a" * 64,
        model_size_bytes=1024,
        resolved_at="2026-12-27T00:00:00+00:00",
        endpoint="http://localhost:11434/api/tags",
    )
    transport = FakeTransport(content)
    adapter = OllamaChatAdapter(
        model="test-model:latest",
        seed=7,
        temperature=0,
        top_p=1,
        num_predict=512,
        transport=transport,
        model_identity=identity,
    )
    return adapter, transport


def _target(case):
    target = dict(case.target_record)
    target["record_id"] = f"{case.case_id}:target"
    return target


def test_b3_model_pipeline_runs_registered_synthetic_fixture_with_bound_evidence():
    case = generate_synthetic_boundary_cases()[0]
    adapter, transport = _adapter(json.dumps(_target(case)))
    result = B3SyntheticModelPipeline().run_case(
        case,
        adapter=adapter,
        task_instruction="Return the source as one semantic JSON record with the requested target record_id.",
        system_instruction="Synthetic development test only. Do not add or infer facts.",
        semantic_schema=SEMANTIC_SCHEMA,
        invariant_registry=TEST_REGISTRY,
        invariant_registry_schema=REGISTRY_SCHEMA,
        comparison_pair_id="TEST-PAIR-001",
    )
    evidence = result.to_evidence_dict()
    assert len(transport.calls) == 1
    assert result.source_validation.valid
    assert result.target_validation.validation.valid
    assert result.registry_report.invariant_count == 1
    assert evidence["registry"]["status"] == "STRUCTURE_VALIDATED_ONLY"
    assert evidence["execution_authorized"] is False
    assert evidence["confirmatory"] is False
    assert evidence["invariant_evaluation_performed"] is True
    assert evidence["invariant_evaluation"]["confirmatory"] is False
    assert result.model_condition_fields["model_digest"] == "a" * 64
    invariant_evaluation = evidence["invariant_evaluation"]
    assert invariant_evaluation["evaluation"]["total"] == 1
    assert invariant_evaluation["evaluation"]["passed"] == 1
    assert invariant_evaluation["evaluation"]["failed"] == 0
    assert invariant_evaluation["registry"]["approved"] is False


def test_b3_model_pipeline_rejects_unregistered_fixture_before_model_call():
    case = generate_synthetic_boundary_cases()[0]
    adapter, transport = _adapter(json.dumps(_target(case)))
    changed = type(case)(
        case_id=case.case_id,
        category=case.category,
        source_record={**case.source_record, "record_id": "modified"},
        target_record=case.target_record,
    )
    with pytest.raises(B3ModelDevelopmentError, match="unchanged registered"):
        B3SyntheticModelPipeline().run_case(
            changed,
            adapter=adapter,
            task_instruction="explicit test instruction",
            system_instruction="explicit test instruction",
            semantic_schema=SEMANTIC_SCHEMA,
            invariant_registry=TEST_REGISTRY,
            invariant_registry_schema=REGISTRY_SCHEMA,
            comparison_pair_id="TEST-PAIR-001",
        )
    assert transport.calls == []


def test_b3_model_pipeline_rejects_missing_model_identity():
    case = generate_synthetic_boundary_cases()[0]
    adapter, _ = _adapter(json.dumps(_target(case)))
    unbound = OllamaChatAdapter(
        model="test-model:latest",
        seed=7,
        transport=FakeTransport(json.dumps(_target(case))),
    )
    with pytest.raises(B3ModelDevelopmentError, match="resolved model identity"):
        B3SyntheticModelPipeline().run_case(
            case,
            adapter=unbound,
            task_instruction="explicit test instruction",
            system_instruction="explicit test instruction",
            semantic_schema=SEMANTIC_SCHEMA,
            invariant_registry=TEST_REGISTRY,
            invariant_registry_schema=REGISTRY_SCHEMA,
            comparison_pair_id="TEST-PAIR-001",
        )


def test_b3_model_pipeline_rejects_invalid_registry_before_accepting_output():
    case = generate_synthetic_boundary_cases()[0]
    adapter, transport = _adapter(json.dumps(_target(case)))
    invalid_registry = {**TEST_REGISTRY, "semantic_schema_version": "9.9.9"}
    with pytest.raises(InvariantRegistryError):
        B3SyntheticModelPipeline().run_case(
            case,
            adapter=adapter,
            task_instruction="explicit test instruction",
            system_instruction="explicit test instruction",
            semantic_schema=SEMANTIC_SCHEMA,
            invariant_registry=invalid_registry,
            invariant_registry_schema=REGISTRY_SCHEMA,
            comparison_pair_id="TEST-PAIR-001",
        )
    assert transport.calls == []
