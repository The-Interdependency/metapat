# Archive ledger — files left in archive and why

Method: skill-lib `construction-recovery` + `CONSTRUCTION_PERFORMANCE_INVARIANT.md` (skill-lib@8716e49). A file returns only when a new spec-derived check passes on it and fails on standard-tech stand-ins. Restored files keep their archive copy, so source and history are preserved (construction-recovery step 1). Spec used for batch 1: the v4 canon docs in archive/, pending Erin's answer on which epoch governs.

## Restored (archive copy kept)

- `src/metapat/canon.py`: restored with `tests/test_canon_spec.py`. `tests/substitutions/canon_standins.py` shows 7 stand-ins fail. Open: 4 compact `definitions()` keys and the `PRIMITIVE_EXTENSION` selection rule (questions to Erin).

## Tried in batch 1 and left in archive

- `src/metapat/validation.py`: FAILED. Theorem 3/4 check: `tensor_emerges(("x","y"), related=True)` returns True, and `recursive_closure()` accepts any object as a tensor. The caller's flag labels the relation and closure; the construction doesn't perform them. Also unclear: whether time needs ≥2 transformations.
- `src/metapat/catalog_theory_data.py`: FAILED. Theory 0 "Derived from: root restraint" is bound to `metapat.root_spine` (first statements of Axioms 1-5). AXIOMS.md says the root restraint is separate from the numbered axioms. Theory claims and the other 11 derivation edges match THEORIES.md exactly.
- `src/metapat/catalog_doctrine_data.py`: SPEC UNCLEAR. All 27 axiom/postulate/theorem sections match exactly (statements, anchors, order, class). The claim-status column (ROOT-STIPULATION, DEFINITION, WORKING-POSTULATE, INTERNAL-DERIVATION) has no source in Erin's canon docs, only Codex-written docs/claims-ledger.md and AGENTS.md.
- `src/metapat/flow_plan.py`: FAILED / cross-repo. It holds constants only, so there's no computational function to check. `UCNS_SIDE_STATUS` says the adapter "constructs actual ucns.UCNSObject geometry", which archived `ucns.py` contradicts (exact post-reset profile; the legacy adapter schema is rejected).
- `src/metapat/ucns_profile_protocol.py`: SPEC UNCLEAR / cross-repo. Its spec is the UCNS repo's post-reset profile, and nothing in metapat imports it.

## Not yet tried

Every other file has a triage verdict (restore-candidate / spec-unclear / no-spec) in the Phase 2 notes. They stay here until a batch tries them or Erin rules.
