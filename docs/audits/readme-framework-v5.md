# METAPAT v5 — framework README audit

## Scope and identities

- Repository: `The-Interdependency/metapat`.
- Audited baseline: `548420b2e9f0b3df4dacd99b65390b1c6910f7c0`.
- Doctrine: `metapat-canon-v5`; the seven canon-bearing Markdown files remain unchanged.
- Workflow source: `The-Interdependency/skill-lib` at `8716e498b4db526f3ce8dc1e15f63ed6c185ff5d`. It supplies audit and editorial procedures, not METAPAT doctrine.
- Authorized work: audit the current framework and reader-facing claims; replace the software-centered README; create a short illustrated GIF overview with accessible static and text alternatives.
- Original local-audit scope excluded canon rotation, catalog redesign, restoration of the removed test suite, changes to domain applications, publication, and promotion of hypotheses into validated results. Later publication is a separate reviewed step.

This is an editorial and claim-boundary audit with focused local source-integrity
checks. It is not a complete independent proof audit or empirical validation of
METAPAT or its applications. Read the [claims ledger](../claims-ledger.md) for
current claim standing.

## Findings and disposition

### 1. The human entry point becomes an implementation guide too early

**Reader-guidance issue; addressed by the rewrite.** At the baseline, README
lines 54–215 cover architecture, installation, provenance envelopes, catalog
schemas, an application API, and contract topology. These are useful supporting
materials but dominate the introduction after a brief conceptual opening.

The new [README](../../README.md) leads with the framework, a language example,
state versus measurement, observation and retained history, domain restraint,
claim status, and reading paths. Existing technical material remains available
in [the implementation guide](../software.md). The GIF is a subordinate reading
aid; neither the README nor its illustrations replace canon.

### 2. Stale documentation can be mistaken for current evidence

**Verified documentation drift; not repaired outside the requested surfaces.**
Examples at the baseline:

- `ROADMAP.md:79` gives Theory 10 hypothesis status, while the current ledger and catalog classify the theories as internal derivations.
- `ROADMAP.md:80` says 43 derived-from edges; the current catalog declares 50.
- `ROADMAP.md:127` refers to ordinary tests in CI, although the executable suite was removed and the current workflow has no pytest job.
- `docs/semantic-module-catalog.md:143`, `docs/application-modules.md:153`, and `docs/electromagnetic-pipe-application.md:100` name removed Python test files.
- `docs/full-compliance-checklist.md` still describes an earlier executable-test/authority-flow state.
- Historical Markdown specs under `tests/` retain superseded formulations such as "energy-states" without a prominent local historical banner.

The new README directs readers to current canon, the claims ledger, and standing
checks rather than treating these old references as present evidence. The
implementation guide warns about the drift. Rewriting or removing those
historical surfaces requires separate scoped work; their history was preserved.

The stale 43-edge wording in `docs/graphics/README.md` is corrected to 50 while
adding the new overview to that existing index.

### 3. The historical contract graph is not a passing verification surface

**Verified baseline failure; unchanged by this documentation task.**
`python tools/check_contract_graph.py` exits 1 because source contracts lack
`CHECKS` witnesses after the executable test suite's removal. The current CI does
not run this historical graph check. A successful CI result must not be reported
as proof that this graph is complete or that all behavioral contracts are tested.

The new documentation preserves the distinction between standing source/fixture
checks and absent executable witnesses. It does not manufacture replacement
checks or relabel this failure as a pass.

### 4. Claim standing needs to remain visible in introductory material

**Reader-facing precision improvement; addressed without changing doctrine.**
Axiom 2's universal-composition premise is load-bearing for Theorems 2–4.
Postulates are revisable commitments. Internal derivations are not independent
external proof. Current applications require their own domain evidence.

The new README names those boundaries beside its examples. It also preserves the
accounting adversary's bounded result: universal energy naming was falsified;
the tested v2–v3 synthesis and several mappings remain unresolved under the
frozen criteria. It does not recast that historical result as universal success
or blanket falsification of v5.

The existing domain-status-transfer card remains a bounded formal example and
proposed clarification. Its illustrated mapping is not an implemented general
proof verifier; the recurrence classifier's transfer flags remain false.

### 5. A catalog ancestry mapping merits a separate semantic review

**Unresolved provenance question; not a demonstrated failure of the theory.**
`THEORIES.md:13` derives Theory 0 from "root restraint". The corresponding
`CATALOG_DERIVATIONS` entry in `src/metapat/catalog_theory_data.py:68` uses
`metapat.root_spine`. Its envelope constructor in
`src/metapat/envelope.py:326–351` uses the five `ROOT_SPINE` statements defined in
`src/metapat/canon.py:113–119`, with separate constraints. These are not the
complete, separately stated root-restraint text.

The declared source/fixture checks pass, but do not establish that this endpoint
fully represents the intended semantic ancestry. The new README keeps root
restraint distinct from the starting vocabulary. No catalog endpoint, count,
claim status, or canon byte was changed to resolve this question by fiat.

## What was not classified as a defect

- Open questions about completeness or domain applicability remain genuine research boundaries, not implementation bugs.
- Theory 9's dependence on Theorems 2–3 is available through Theorem 4; omission from its immediate dependency list alone does not establish a broken derivation.
- The domain-status-transfer card already declares its proposal status; the rewrite preserves rather than promotes it.
- Identical scalar endpoints need not identify a unique action. That declared limitation is retained, not treated as a failed promise of full mechanism reconstruction.
- No new doctrine was imported; all canonical files remained byte-unchanged.

## Baseline verification actually run

The following checks ran locally against the pinned starting state using the
repository's `src` import path. No package installation was required for these
base checks.

| Check | Result | Scope |
|---|---|---|
| Canon byte identity, catalog completeness and exact source bindings | PASS | Declared canon bytes and catalog references |
| `python tools/generate_catalog.py --check` | PASS | Two packaged semantic fixtures |
| `python tools/generate_application_fixtures.py --check` | PASS | Packaged application fixtures |
| CI's four-application catalog/source binding assertions | PASS | Affixiation, quantum magnetism, EPAC, pipe |
| `python tools/generate_msdmd.py --check` | PASS | Current generated metadata projection |
| Root-spine fixture equals its live constructor | PASS | Exact serialized fixture |
| `python tools/check_contract_graph.py` | FAIL, exit 1 | Missing historical `CHECKS` witnesses |

GitHub reports baseline [CI run 49897558905](https://github.com/The-Interdependency/metapat/actions/runs/49897558905)
as completed successfully at the same source SHA. This is a remote baseline
status, not evidence for this documentation change and not independent domain
validation.

The full remote UCNS/Stack integration matrix, pinned-runner `llms.txt` replay,
and package build/twine checks were not rerun locally. The local environment
lacks the build/twine/setuptools/wheel modules; the task did not install that
separate verification toolchain. No pytest suite exists in this revision.

## Final documentation and media verification

The six source/fixture checks listed above passed again after the documentation
and media changes, with output identical to the baseline. The historical
contract-graph check still exits 1, with the same 111 recorded `GAP` lines; its
failure was not hidden or converted into a passing check.

The actual saved overview was verified as six 720 × 900 frames, 54 seconds in
total, and 173,585 bytes, with no looping extension. Saved GIF frames match the
quantized render; the PNG panels, poster, static storyboard, and transcript
match their generating source. The checks also cover exact source quotations,
text bounds/overlap, a 24-pixel minimum rendered font, and text contrast ratios
of at least 4.5. These are documentation checks, not measurements of the
framework's validity.

The complete storyboard and an individual panel were inspected visually. A
separate read-only editorial review found that one diagram description claimed
a comparison condition not drawn in panel 4; that description was corrected at
its storyboard source. The panel remains explicitly illustrative, not a
psychological experiment.

Pre-merge review also identified that Python optimization could disable the
renderer’s original `assert` checks. The original committed renderer was tested
in an isolated copy: four altered-artifact cases were wrongly accepted under
`python -O`. Explicit guards now replace those assertions. The five optional
renderer regression tests pass, with each valid or invalid case checked in both
normal and optimized modes. The checks cover changed PNG pixels, an unexpected
GIF loop, transcript mismatch, and a stale validation record; they do not
restore the removed runtime suite or validate doctrine.

The optional Pillow pin has a known `ImageMath` advisory. Its scoped exposure
assessment and remaining dependency-maintenance obligation are documented in
[the graphics guide](../graphics/framework-overview/README.md#dependency-advisory);
the advisory is not claimed fixed or dismissed.

Local Markdown/image paths and heading anchors were checked. `git diff --check`
passed. Canon bytes, source modules, fixtures, package configuration, `llms.txt`,
and generated metadata have no changes. At local verification, the remote
default-branch head still matched the audited SHA.

The checks listed as unrun above describe the local audit stage. Publication,
current-head CI, review, and merge status belong to the associated pull request,
not this fixed local-audit record. The local result is not a blanket "all tests
passed" claim.

## Preservation and remaining work

Canonical Markdown, source modules, application records, packaged fixtures,
`llms.txt`, and generated metadata are not editorial inputs to this rewrite and
must remain byte-unchanged. Documentation and media changes do not confer
semantic, empirical, topology, measurement, or theorem-transfer validity.

Remaining work is the separately scoped documentation drift and catalog-ancestry
review above, plus whatever domain investigations the canon's open questions
require. No such work is claimed complete by the README or GIF.
