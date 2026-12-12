"""WF-007 regression: type-equivalent mutations must not verify.

Python dict equality treats True == 1 == 1.0, so normative artifact
comparisons must use canonical JSON serialization. These tests pin the
receipt path that accepted a boolean-to-integer mutation in a signed
export (independent red-team Phase III, 2026-12-12).
"""

from __future__ import annotations

import copy

import pytest

from governance_ledger.policy_translation_publication import (
    validate_publication_receipt_v3,
)
from governance_ledger.publication_provenance import canonical_json
from tests.test_policy_translation_publication_v3 import _publish
from tests.test_policy_translation import SUPPORTED_SOURCE, _proposal


def test_canonical_json_distinguishes_bool_int_float() -> None:
    assert canonical_json({"a": True}) != canonical_json({"a": 1})
    assert canonical_json({"a": True}) != canonical_json({"a": 1.0})
    assert canonical_json({"a": 1}) != canonical_json({"a": 1.0})


def test_receipt_type_mutation_rejected() -> None:
    result = _publish(_proposal(SUPPORTED_SOURCE))
    bundle = result["authority_bundle"]
    receipt = result["publication_receipt"]
    assert receipt["provenance_complete"] is True
    validate_publication_receipt_v3(bundle, receipt)
    for value in (1, 1.0, False, "true"):
        mutated = copy.deepcopy(receipt)
        mutated["provenance_complete"] = value
        with pytest.raises(ValueError):
            validate_publication_receipt_v3(bundle, mutated)
