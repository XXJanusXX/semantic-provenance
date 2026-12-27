from dataclasses import replace
from datetime import UTC, datetime

import pytest

from b4_synthetic_provenance import (
    build_b4_synthetic_provenance,
    verify_b4_synthetic_provenance,
)
from semantic_provenance import sha256_digest


def _b3(case_id, pair_id, source, target):
    source_digest = sha256_digest(source)
    target_digest = sha256_digest(target)
    return {
        "case_id": case_id,
        "source_digest": source_digest,
        "target_digest": target_digest,
        "model_condition_fields": {"comparison_pair_id": pair_id},
        "invariant_evaluation": {
            "registry": {"registry_digest": "a" * 64, "approved": False},
            "source_digest": source_digest,
            "target_digest": target_digest,
            "evaluation": {"total": 1, "passed": 1, "failed": 0},
        },
    }


def _build():
    case_id = "SYN-PRESERVED-001"
    pair_id = "PAIR-SYN-PRESERVED-001"
    source = {"source": "alpha"}
    target = {"target": "alpha"}
    return build_b4_synthetic_provenance(
        case_id=case_id,
        comparison_pair_id=pair_id,
        input_value=source,
        output_value=target,
        b3_evidence=_b3(case_id, pair_id, source, target),
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
    )


def test_b4_binds_b3_invariant_evaluation_and_verifies_chain():
    evidence = _build()
    assert evidence.valid
    assert verify_b4_synthetic_provenance(evidence) == ()
    assert evidence.to_evidence_dict()["signer_identity_authenticated"] is False
    assert evidence.records[0].output_digest == evidence.records[1].input_digest
    assert evidence.invariant_evaluation_digest
    assert evidence.case_id == "SYN-PRESERVED-001"


def test_b4_detects_record_tampering_and_output_rebinding():
    evidence = _build()
    altered = replace(evidence.records[-1], output_digest="0" * 64)
    tampered = replace(evidence, records=(evidence.records[0], altered))
    errors = verify_b4_synthetic_provenance(tampered)
    assert "RECORD_DIGEST_MISMATCH:SYN-PRESERVED-001:transformation" in errors
    assert "OUTPUT_BINDING_MISMATCH" in errors


def test_b4_detects_invariant_digest_and_case_binding_tampering():
    evidence = _build()
    altered_digest = replace(evidence, invariant_evaluation_digest="0" * 64)
    assert "B3_EVIDENCE_METADATA_MISMATCH" in verify_b4_synthetic_provenance(altered_digest)
    altered_case = replace(evidence, case_id="SYN-OTHER-001")
    assert "CASE_ID_BINDING_MISMATCH" in verify_b4_synthetic_provenance(altered_case)


def test_b4_rejects_non_synthetic_case_ids():
    case_id = "REAL-DATA-001"
    source = {"source": "x"}
    target = {"target": "x"}
    with pytest.raises(ValueError, match="synthetic case IDs only"):
        build_b4_synthetic_provenance(
            case_id=case_id,
            comparison_pair_id="PAIR-REAL",
            input_value=source,
            output_value=target,
            b3_evidence=_b3(case_id, "PAIR-REAL", source, target),
        )
