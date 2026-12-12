# Waveframe Ledger v0.9.4 Release Notes

Ledger 0.9.4 makes markdown headings explicitly non-normative: committed
to the source bytes, generating no authority, no longer blocking
approval. Arbitrary prose is never inferred to be commentary.

## 0.9.3

Ledger 0.9.3 fixes two defects found by independent red-team mutation
testing of the signed evaluation package. WF-007: normative artifact
comparisons now use canonical JSON serialization, so a signed receipt
mutated from `true` to `1` or `1.0` no longer verifies (PR #34). WF-001:
ambiguity detection ignores literal path operands, so a path such as
`docs/sensitive.md` has the same eligibility in every sentence form
(PR #35).

# Waveframe Ledger v0.9.2 Release Notes

Ledger 0.9.2 packages the catalog-1 source-coverage correction merged in
[PR #29](https://github.com/Waveframe-Labs/Waveframe-Ledger/pull/29).
New approval and issuance require every clause to match the supported repository
policy language. Review keeps unsupported text and reports its exact UTF-8 spans.
See [Catalog 1 authoring](docs/CATALOG_1_AUTHORING.md) for the supported forms.

Historical authorities remain verifiable through their original artifact bindings.
Pass `require_supported_source=True` to additionally check the current source
language on a standalone commitment. New issuance always applies the current
gate. The repository-policy integration checks use Compiler 0.5.0 and Guard 0.19.1.

# Waveframe Ledger v0.9.1 Release Notes (retained security patch notes)

New pack-1 repository approval/finalization requires a confirmed, enforceable
affirmative path allow. Candidate controls, deny-only policies and role-only
policies cannot supply that grant. Changed grants require a new source/authority
revision and fresh human acceptance; historical approvals are not reusable.
Historical artifact validation, hashes and receipts remain intact. Upgrade both
Ledger 0.9.1 and Guard 0.19.1 after separate publication approval; previously
published 0.9.0/0.19.0 packages remain affected in the reproduced scope and the
unchanged dependency ranges still admit them. Cloud consumers are untouched.

See [patch acceptance and publication gates](docs/SECURITY_PATCH_RELEASE_ACCEPTANCE.md)
and [authoring/upgrade guidance](docs/PACK1_AUTHORING_CONTAINMENT.md).
No historical action-policy certification is claimed for these candidates.

# Waveframe Ledger v0.9.0 Release Notes (retained historical candidate notes)

Raw legacy contract/execution-state replay requires an explicit injected evaluator.
Guard 0.19's retired evaluator is reported through Ledger integration errors and
CLI exit code 2; the `[guard]` extra does not restore it. Native publication and
saved logical replay use Guard's supported SDK/store, with mediated repository
writes. Issue #25 validates exact candidate archives and installed resource bytes
and requires all four source/installed/combined acceptance cells. Release readiness
remains false pending Guard repinning, Cloud final-set acceptance and coordination.

Ledger 0.9.0 prepares the coordinated Windows/Linux create+modify release.
Explicit catalog 3 isolates action grants and roles and requires fresh approval;
catalog 1 remains the default and catalog 2 keeps its development opt-in and
immutable approved meaning. A compatible Guard runtime and separate activation
are required before execution availability can be claimed.

Runtime dependencies use ordinary version ranges:
`cricore-contract-compiler>=0.5.0,<0.6.0`, and optional `[guard]`
`waveframe-guard>=0.19.0,<0.20.0`. The exact Guard #51 candidate requires
`governance-ledger>=0.9.0,<0.10.0`. Combined installation and execution are required in all four issue #25 matrix cells.
Release coordination remains pending. Guard 0.17/0.18 results
are historical evidence only.

See [0.9.0 acceptance and remaining gates](docs/LEDGER_090_ACCEPTANCE.md) for
the exact Compiler pin, reproducible base/extra entry points, provenance audit,
artifact retention and publication sequencing. No tag or publication is authorized.

---

# Waveframe Ledger v0.8.0 Release Notes

## Untrusted policy-translation boundary

Waveframe Ledger v0.8.0 introduces a strict authoring boundary for untrusted policy
translation proposals. An external model or deterministic form may propose bounded
controls, but every control is independently confirmed by a human before it can become
authority. Ledger validates exact source provenance, trusted capability confinement,
human decisions, chronology, and deterministic lowering. It does not call or bundle an
AI/model provider and does not claim arbitrary English policy comprehension.

One source clause may produce multiple independently confirmed controls. A partially
covered clause preserves exact residual unsupported spans and requires explicit human
acknowledgement. Only the confirmed controls become executable; residual meaning stays
visible as public provenance and never becomes implicit runtime behavior.

## Additive native v3 publication

The new `policy_translation_commitment.v1`, `authority_bundle.v3`, and
`publication_receipt.v3` artifacts are additive. They bind confirmed controls,
acknowledged residual meaning, Constraint IR, source and approval identities, and the
complete publication chain without changing existing v1/v2 artifacts. The runtime
payload remains `compiled_authority_contract.v2`.

Provider/model attribution, prompts, requests, responses, retries, failures,
explanations, and token usage remain private authoring evidence. They are independently
deletable and are not required to validate, load, or enforce the published v3 authority.

## Guard compatibility

Ledger 0.8.0 restores its optional `guard` extra with the exact release-tested
dependency:

```text
waveframe-guard==0.17.0
```

Guard 0.17.0 declares `governance-ledger>=0.7.0,<0.9.0`. It verifies native v3 bundles
and their mandatory matching receipts before enforcing the unchanged v2 compiled
runtime payload. Existing v1/v2 loading, verification, caching, runtime-fact, and
enforcement behavior remains compatible.

Install the release pair with normal dependency resolution:

```text
pip install "governance-ledger[guard]==0.8.0"
```

## Availability

Local authoring, publication, registry resolution, verification, and Guard enforcement
are available in this release. Hosted Cloud authoring and native v3 serving are not yet
available. This release does not modify or deploy Cloud or Guard.

This pull request prepares the release only. It does not merge the branch, create a tag
or GitHub release, upload to PyPI, publish a package, or deploy a service.
