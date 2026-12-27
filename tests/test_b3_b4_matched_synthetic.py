"""Synthetic matched-control checks for B3/B4 evidence provenance binding."""
from dataclasses import replace
from datetime import UTC, datetime

import pytest

from b4_condition_manifest import build_b4_condition_fields
from b4_synthetic_provenance import build_b4_synthetic_provenance, verify_b4_synthetic_provenance
from condition_contract import ConditionManifestError, validate_b3_b4_pair
from semantic_provenance import sha256_digest
from synthetic_cases import generate_synthetic_boundary_cases
from trust_store import create_trust_store


def _base_manifest(condition: str, case_id: str) -> dict:
    return {
        "schema_version": "0.1.0",
        "condition_id": condition,
        "execution_id": f"{condition}-{case_id}",
        "case_id": case_id,
        "comparison_pair_id": f"PAIR-{case_id}",
        "source_revision": "a" * 40,
        "dataset_manifest_digest": "1" * 64,
        "environment_digest": "2" * 64,
        "configuration_digest": "3" * 64,
        "started_at": "2026-12-27T00:00:00Z",
        "status": "NOT_RUN",
        "confirmatory": False,
        "model_id": "fixture-model:1",
        "model_digest": "4" * 64,
        "task_instruction_digest": "5" * 64,
        "source_input_digest": "6" * 64,
        "seed": 17,
        "temperature": 0.0,
        "top_p": 1.0,
        "num_predict": 512,
        "semantic_contract_digest": "7" * 64,
        "invariant_registry_digest": "8" * 64,
        "validator_version": "0.1.0",
        "reconciliation_version": "0.1.0",
    }


def _b3_evidence(case_id: str, pair_id: str, source: dict, target: dict) -> dict:
    source_digest = sha256_digest(source)
    target_digest = sha256_digest(target)
    return {
        "case_id": case_id,
        "source_digest": source_digest,
        "target_digest": target_digest,
        "model_condition_fields": {"comparison_pair_id": pair_id},
        "invariant_evaluation": {
            "registry": {"registry_digest": "8" * 64, "approved": False},
            "source_digest": source_digest,
            "target_digest": target_digest,
            "evaluation": {"total": 1, "passed": 1, "failed": 0},
        },
    }


def _b4_fields(case_id: str, pair_id: str) -> dict:
    source = {"case_id": case_id, "source": "synthetic"}
    target = {"case_id": case_id, "target": "synthetic"}
    evidence = build_b4_synthetic_provenance(
        case_id=case_id,
        comparison_pair_id=pair_id,
        input_value=source,
        output_value=target,
        b3_evidence=_b3_evidence(case_id, pair_id, source, target),
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
    )
    trust_store = create_trust_store(
        key_id="development-placeholder",
        fingerprint="9" * 64,
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
    )
    return build_b4_condition_fields(evidence=evidence, trust_store=trust_store)


@pytest.mark.parametrize(
    "case",
    generate_synthetic_boundary_cases(),
    ids=lambda case: case.case_id,
)
def test_b3_b4_synthetic_pair_preserves_controls_and_binds_invariant_evidence(case):
    pair_id = f"PAIR-{case.case_id}"
    b3 = _base_manifest("B3", case.case_id)
    b4 = _base_manifest("B4", case.case_id)
    b4.update(_b4_fields(case.case_id, pair_id))

    validate_b3_b4_pair(b3, b4)

    assert b4["provenance_integrity_verified"] is True
    assert b4["signer_identity_authenticated"] is False
    assert b4["evidence_scope"] == "SYNTHETIC_PROVENANCE_INTEGRITY_ONLY"
    assert b4["provenance_record_count"] == 2
    assert b4["case_id"] == case.case_id
    assert b4["comparison_pair_id"] == pair_id
    assert b4["b3_invariant_evaluation_digest"]
    assert b4["b3_registry_digest"] == "8" * 64


def test_b3_b4_pair_rejects_control_mismatch():
    b3 = _base_manifest("B3", "SYN-PRESERVED-001")
    b4 = _base_manifest("B4", "SYN-PRESERVED-001")
    b4.update(_b4_fields("SYN-PRESERVED-001", "PAIR-SYN-PRESERVED-001"))
    b4["invariant_registry_digest"] = "f" * 64

    with pytest.raises(ConditionManifestError, match="controlled fields"):
        validate_b3_b4_pair(b3, b4)


def test_b4_manifest_fields_reject_tampered_trust_store():
    from dataclasses import replace

    case_id = "SYN-PRESERVED-001"
    pair_id = f"PAIR-{case_id}"
    source = {"source": "x"}
    target = {"target": "x"}
    evidence = build_b4_synthetic_provenance(
        case_id=case_id,
        comparison_pair_id=pair_id,
        input_value=source,
        output_value=target,
        b3_evidence=_b3_evidence(case_id, pair_id, source, target),
    )
    trust_store = create_trust_store(
        key_id="development-placeholder",
        fingerprint="a" * 64,
    )
    tampered_store = replace(trust_store, store_digest="0" * 64)

    with pytest.raises(ValueError, match="trust store digest"):
        build_b4_condition_fields(evidence=evidence, trust_store=tampered_store)


def test_b4_rejects_tampered_invariant_evaluation_digest():
    case_id = "SYN-PRESERVED-001"
    pair_id = f"PAIR-{case_id}"
    source = {"source": "x"}
    target = {"target": "x"}
    evidence = build_b4_synthetic_provenance(
        case_id=case_id,
        comparison_pair_id=pair_id,
        input_value=source,
        output_value=target,
        b3_evidence=_b3_evidence(case_id, pair_id, source, target),
    )
    altered = replace(evidence, invariant_evaluation_digest="0" * 64)
    assert "B3_EVIDENCE_METADATA_MISMATCH" in verify_b4_synthetic_provenance(altered)


def test_b4_rejects_mismatched_case_and_pair_ids():
    case_id = "SYN-PRESERVED-001"
    pair_id = f"PAIR-{case_id}"
    source = {"source": "x"}
    target = {"target": "x"}
    b3 = _b3_evidence(case_id, pair_id, source, target)

    with pytest.raises(ValueError, match="case_id mismatch"):
        build_b4_synthetic_provenance(
            case_id="SYN-OTHER-001",
            comparison_pair_id=pair_id,
            input_value=source,
            output_value=target,
            b3_evidence=b3,
        )
    with pytest.raises(ValueError, match="comparison_pair_id mismatch"):
        build_b4_synthetic_provenance(
            case_id=case_id,
            comparison_pair_id="PAIR-OTHER",
            input_value=source,
            output_value=target,
            b3_evidence=b3,
        )


def test_b4_rejects_source_target_and_registry_digest_mismatches():
    case_id = "SYN-PRESERVED-001"
    pair_id = f"PAIR-{case_id}"
    source = {"source": "x"}
    target = {"target": "x"}
    for field, value, message in (
        ("source_digest", "0" * 64, "source digest"),
        ("target_digest", "0" * 64, "target digest"),
    ):
        b3 = _b3_evidence(case_id, pair_id, source, target)
        b3[field] = value
        with pytest.raises(ValueError, match=message):
            build_b4_synthetic_provenance(
                case_id=case_id, comparison_pair_id=pair_id,
                input_value=source, output_value=target, b3_evidence=b3,
            )
    evidence = build_b4_synthetic_provenance(
        case_id=case_id, comparison_pair_id=pair_id,
        input_value=source, output_value=target,
        b3_evidence=_b3_evidence(case_id, pair_id, source, target),
    )
    altered = replace(evidence, registry_digest="0" * 64)
    assert "B3_EVIDENCE_METADATA_MISMATCH" in verify_b4_synthetic_provenance(altered)
