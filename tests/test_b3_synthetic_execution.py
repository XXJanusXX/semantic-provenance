from __future__ import annotations

import json
from pathlib import Path

import pytest

from b3_synthetic_execution import B3SyntheticExecutionError, B3SyntheticExecutionOrchestrator
from ollama_adapter import OllamaChatAdapter
from ollama_model_identity import OllamaModelIdentity
from synthetic_cases import generate_synthetic_boundary_cases

ROOT = Path(__file__).parents[1]
SEMANTIC_SCHEMA = json.loads((ROOT / "schemas/semantic-representation.schema.json").read_text())
REGISTRY_SCHEMA = json.loads((ROOT / "schemas/invariant-registry.schema.json").read_text())
EXECUTION_SCHEMA = json.loads((ROOT / "schemas/condition-execution-evidence-v0.2.schema.json").read_text())
REGISTRY = {
    "registry_id": "SYNTHETIC-TEST-REGISTRY", "registry_version": "0.0.1",
    "semantic_schema_version": "0.1.0",
    "invariants": [{
        "invariant_id": "SYN-ENTITY-COUNT", "description": "Synthetic registry structure fixture",
        "semantic_path": "$.entities", "category": "ENTITY", "criticality": "REQUIRED",
        "comparator": "EXACT", "applicability": "ALWAYS",
    }],
}

class FakeTransport:
    def __init__(self, content: str) -> None:
        self.content = content
        self.calls = 0
    def post_json(self, url, payload, timeout):
        self.calls += 1
        return {"model": payload["model"], "message": {"content": self.content}, "done": True,
                "created_at": "2026-12-27T00:00:00Z", "prompt_eval_count": 10,
                "eval_count": 10, "total_duration": 100, "load_duration": 10}

def setup(case):
    target = dict(case.target_record)
    target["record_id"] = f"{case.case_id}:target"
    identity = OllamaModelIdentity(
        requested_model="synthetic-model:latest", resolved_model="synthetic-model:latest",
        model_digest="a" * 64, model_size_bytes=1024,
        resolved_at="2026-12-27T00:00:00+00:00", endpoint="http://localhost:11434/api/tags",
    )
    transport = FakeTransport(json.dumps(target))
    adapter = OllamaChatAdapter(
        model="synthetic-model:latest", seed=11, temperature=0.0, top_p=1.0,
        num_predict=256, transport=transport, model_identity=identity,
    )
    return adapter, transport

def run(orchestrator, case, adapter, **overrides):
    args = {
        "adapter": adapter,
        "task_instruction": "Return the registered synthetic semantic record without adding facts.",
        "system_instruction": "Synthetic fixture test only.",
        "semantic_schema": SEMANTIC_SCHEMA, "invariant_registry": REGISTRY,
        "invariant_registry_schema": REGISTRY_SCHEMA,
        "execution_id": "b3-synthetic-execution-001",
        "comparison_pair_id": "b3-synthetic-pair-001", "source_revision": "1" * 40,
        "dataset_manifest_digest": "2" * 64, "environment_digest": "3" * 64,
        "configuration_digest": "4" * 64, "started_at": "2026-12-27T00:00:00Z",
        "completed_at": "2026-12-27T00:00:02Z",
    }
    args.update(overrides)
    return orchestrator.run_case(case, **args)

def test_b3_orchestrator_assembles_schema_valid_completed_synthetic_envelope():
    case = generate_synthetic_boundary_cases()[0]
    adapter, transport = setup(case)
    result = run(B3SyntheticExecutionOrchestrator(EXECUTION_SCHEMA), case, adapter)
    envelope = result.evidence_envelope
    assert transport.calls == 1
    assert envelope["condition_id"] == "B3" and envelope["status"] == "COMPLETED"
    assert envelope["case_id"] == case.case_id and envelope["confirmatory"] is False
    assert envelope["runner"]["runner_id"] == "lens-b3-synthetic-orchestrator"
    assert envelope["lens"]["invariant_registry_digest"] == result.pipeline_result.registry_report.registry_digest
    assert envelope["lens"]["semantic_contract_digest"]
    assert result.pipeline_result.registry_report.invariant_count == 1
    assert result.pipeline_result.invariant_evaluation_performed is False
    assert result.pipeline_result.execution_authorized is False
    roles = {item["role"] for item in envelope["artifacts"]}
    assert {"request", "response", "output", "semantic-source", "semantic-target", "b3-pipeline-result"} <= roles
    for item in envelope["artifacts"]:
        assert item["locator"] == f"urn:sha256:{item['sha256']}"

@pytest.mark.parametrize("field,value,match", [
    ("dataset_manifest_digest", "not-a-digest", "dataset_manifest_digest"),
    ("source_revision", "not-a-revision", "source_revision"),
    ("completed_at", "2026-12-26T00:00:00Z", "cannot precede"),
    ("started_at", "2026-12-27T00:00:00", "include a timezone"),
])
def test_b3_orchestrator_rejects_invalid_metadata_before_model_call(field, value, match):
    case = generate_synthetic_boundary_cases()[0]
    adapter, transport = setup(case)
    with pytest.raises(B3SyntheticExecutionError, match=match):
        run(B3SyntheticExecutionOrchestrator(EXECUTION_SCHEMA), case, adapter, **{field: value})
    assert transport.calls == 0
