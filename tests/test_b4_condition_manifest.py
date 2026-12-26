from datetime import UTC, datetime

import pytest

from b4_condition_manifest import build_b4_condition_fields
from b4_synthetic_provenance import build_b4_synthetic_provenance
from trust_store import create_trust_store


def test_b4_manifest_fields_bind_verified_chain_and_trust_store():
    evidence = build_b4_synthetic_provenance(
        case_id="SYN-PRESERVED-001",
        input_value={"source": "x"},
        output_value={"target": "x"},
        created_at=datetime(2026, 12, 27, tzinfo=UTC),
    )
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


def test_b4_manifest_helper_rejects_tampered_provenance():
    from dataclasses import replace

    evidence = build_b4_synthetic_provenance(
        case_id="SYN-PRESERVED-001",
        input_value={"source": "x"},
        output_value={"target": "x"},
    )
    altered = replace(evidence.records[-1], output_digest="0" * 64)
    tampered = replace(evidence, records=(evidence.records[0], altered))
    trust = create_trust_store(key_id="placeholder", fingerprint="b" * 64)
    with pytest.raises(ValueError, match="failed verification"):
        build_b4_condition_fields(evidence=tampered, trust_store=trust)
