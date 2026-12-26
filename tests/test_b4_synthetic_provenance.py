from dataclasses import replace
from datetime import UTC, datetime

from b4_synthetic_provenance import (
    build_b4_synthetic_provenance,
    verify_b4_synthetic_provenance,
)


def test_b4_synthetic_provenance_binds_input_output_and_verifies_chain():
    evidence = build_b4_synthetic_provenance(
        case_id="SYN-PRESERVED-001",
        input_value={"source": "alpha"},
        output_value={"target": "alpha"},
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
    )
    assert evidence.valid
    assert verify_b4_synthetic_provenance(evidence) == ()
    assert evidence.to_evidence_dict()["signer_identity_authenticated"] is False


def test_b4_detects_record_tampering_and_output_rebinding():
    evidence = build_b4_synthetic_provenance(
        case_id="SYN-OMITTED-001",
        input_value={"source": "alpha"},
        output_value={"target": "beta"},
    )
    altered = replace(evidence.records[-1], output_digest="0" * 64)
    tampered = replace(evidence, records=(evidence.records[0], altered))
    errors = verify_b4_synthetic_provenance(tampered)
    assert "RECORD_DIGEST_MISMATCH:SYN-OMITTED-001:transformation" in errors
    assert "OUTPUT_BINDING_MISMATCH" in errors


def test_b4_rejects_non_synthetic_case_ids():
    try:
        build_b4_synthetic_provenance(
            case_id="REAL-DATA-001", input_value={"x": 1}, output_value={"x": 2}
        )
    except ValueError as exc:
        assert "synthetic case IDs only" in str(exc)
    else:
        raise AssertionError("expected non-synthetic case ID to be rejected")
