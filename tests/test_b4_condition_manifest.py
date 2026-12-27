from datetime import UTC, datetime

import pytest

from b4_condition_manifest import build_b4_condition_fields
from b4_synthetic_provenance import build_b4_synthetic_provenance
from semantic_provenance import sha256_digest
from trust_store import create_trust_store


def _evidence():
    case_id = "SYN-PRESERVED-001"
    pair_id = "PAIR-SYN-PRESERVED-001"
    source = {"source": "x"}
    target = {"target": "x"}
    source_digest = sha256_digest(source)
    target_digest = sha256_digest(target)
    b3_evidence = {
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
    return build_b4_synthetic_provenance(
        case_id=case_id,
        comparison_pair_id=pair_id,
        input_value=source,
        output_value=target,
        b3_evidence=b3_evidence,
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
    )


def test_b4_manifest_fields_bind_verified_chain_and_trust_store():
    evidence = _evidence()
    trust = create_trust_store(
        key_id="development-placeholder",
        fingerprint="a" * 64,
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
    )
    fields = build_b4_condition_fields(evidence=evidence, trust_store=trust)
    assert fields["trust_store_digest"] == trust.store_digest
    assert fields["provenance_integrity_verified"] is True
    assert fields["signer_identity_authenticated"] is False
    assert fields["canonicalization_profile"] == "LENS-CONSTRAINED-JSON-NFC-SORTED-V1"
    assert fields["b3_invariant_evaluation_digest"] == evidence.invariant_evaluation_digest


def test_b4_manifest_helper_rejects_tampered_provenance():
    from dataclasses import replace

    evidence = _evidence()
    altered = replace(evidence.records[-1], output_digest="0" * 64)
    tampered = replace(evidence, records=(evidence.records[0], altered))
    trust = create_trust_store(key_id="placeholder", fingerprint="b" * 64)
    with pytest.raises(ValueError, match="failed verification"):
        build_b4_condition_fields(evidence=tampered, trust_store=trust)
