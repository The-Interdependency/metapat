"""Spec-derived check for src/metapat/canon.py (rebuild Phase 2).

Written from Erin's canon declarations, not from the deleted tests:
  - AXIOMS.md sections 1-12 and CHAPTER_ZERO.md "1. Structure" (root spine)
  - GLOSSARY.md entries (definitions)
  - CHAPTER_ZERO.md "7. Registration and Questions" (Energy Theory question)
  - canon.py's declared construction: Git blob identities bind the exact
    bytes of every canon-bearing Markdown file, and drift fails closed.

The blob identity is witnessed by the `git hash-object` binary, not by
re-implementing the hash here. Drift is shown by mutating a copy of the
canon files, never by asking canon.py to grade itself.

The canon documents currently live in archive/ (Phase 1). This check reads
them from the repo root if they have been restored there, otherwise from
archive/.

Set METAPAT_CHECK_SRC to point the check at a different source tree; the
substitution harness uses that to prove the check fails on stand-ins.
"""

from __future__ import annotations

import importlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
SRC = Path(os.environ.get("METAPAT_CHECK_SRC", REPO / "src")).resolve()
SPEC_DIR = REPO if (REPO / "AXIOMS.md").is_file() else REPO / "archive"
CANON_FILES = (
    "AXIOMS.md",
    "CHAPTER_ZERO.md",
    "DOMAIN_RESTRAINT.md",
    "GLOSSARY.md",
    "POSTULATES.md",
    "THEOREMS.md",
    "THEORIES.md",
)

# definitions() is declared "compact". These four keys are not verbatim
# GLOSSARY first paragraphs; they are held as an open question for Erin
# (see archive/LEDGER.md and the Phase 2 report). Any other divergence fails.
COMPACT_PENDING_ERIN = {"METAPAT", "energy", "registration", "observer"}
AXIOM_SOURCED = {"time": 11, "domain_qualification": 12}


@pytest.fixture(scope="module")
def canon():
    sys.path.insert(0, str(SRC))
    try:
        for name in [m for m in sys.modules if m == "metapat" or m.startswith("metapat.")]:
            del sys.modules[name]
        module = importlib.import_module("metapat.canon")
    finally:
        sys.path.remove(str(SRC))
    assert Path(module.__file__).resolve() == SRC / "metapat" / "canon.py"
    return module


def _paragraphs(block: str) -> list[str]:
    text = re.sub(r"```.*?```", "", block, flags=re.S)
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip() and not p.lstrip().startswith("#")]


def _sections(path: Path, level: str) -> dict[str, list[str]]:
    text = path.read_text(encoding="utf-8")
    parts = re.split(rf"^{level} (.+)$", text, flags=re.M)
    return {parts[i].strip(): _paragraphs(parts[i + 1]) for i in range(1, len(parts), 2)}


def _axioms() -> dict[int, list[str]]:
    out = {}
    for title, paras in _sections(SPEC_DIR / "AXIOMS.md", "##").items():
        m = re.match(r"(\d+)\. ", title)
        if m:
            out[int(m.group(1))] = paras
    assert sorted(out) == list(range(1, 13)), "AXIOMS.md must declare axioms 1-12"
    return out


def _git_blob(data: bytes) -> str:
    return subprocess.run(
        ["git", "hash-object", "--stdin"], input=data, capture_output=True, check=True
    ).stdout.decode().strip()


def test_root_spine_is_first_statement_of_structure_axioms(canon):
    axioms = _axioms()
    expected = tuple(axioms[n][0] for n in range(1, 6))
    assert canon.ROOT_SPINE == expected
    assert canon.root_spine() == expected
    # Chapter Zero "1. Structure" independently declares the same five axioms.
    chapter = (SPEC_DIR / "CHAPTER_ZERO.md").read_text(encoding="utf-8")
    structure = re.search(r"^## 1\. Structure\n(.*?)^## 2\. ", chapter, flags=re.S | re.M).group(1)
    firsts = tuple(_paragraphs(body)[0] for body in re.split(r"^### .+$", structure, flags=re.M)[1:])
    assert firsts == expected


def test_primitive_extension_lines_are_verbatim_axioms_in_order(canon):
    axioms = _axioms()
    positions = []
    for line in canon.PRIMITIVE_EXTENSION:
        hits = [(n, i) for n in range(6, 13) for i, p in enumerate(axioms[n]) if p == line]
        assert len(hits) == 1, f"not a verbatim statement of Axioms 6-12: {line!r}"
        positions.append(hits[0])
    assert positions == sorted(positions), "extension must preserve source order"
    assert canon.primitive_extension() == tuple(canon.PRIMITIVE_EXTENSION)


def test_named_definitions_are_verbatim_canon(canon):
    axioms = _axioms()
    assert canon.TIME_DEFINITION == axioms[11][0]
    assert canon.DOMAIN_QUALIFICATION_DEFINITION == axioms[12][0]
    chapter = (SPEC_DIR / "CHAPTER_ZERO.md").read_text(encoding="utf-8")
    assert re.search(rf"^{re.escape(canon.ENERGY_THEORY_QUESTION)}$", chapter, flags=re.M)


def test_definitions_match_glossary_except_declared_pending(canon):
    glossary = {k: v for k, v in _sections(SPEC_DIR / "GLOSSARY.md", "##").items()}
    axioms = _axioms()
    defs = canon.definitions()
    pending = set()
    for key, value in defs.items():
        if key in AXIOM_SOURCED:
            assert value == axioms[AXIOM_SOURCED[key]][0], key
            continue
        entry = glossary.get(key.replace("_", " "))
        if entry and value == entry[0]:
            continue
        pending.add(key)
    assert pending == COMPACT_PENDING_ERIN, f"unexpected non-glossary definitions: {sorted(pending - COMPACT_PENDING_ERIN)}"


def test_manifest_names_every_canon_file_with_git_blob_identity(canon):
    assert set(canon.CANON_FILE_BLOBS) == set(CANON_FILES)
    for name in CANON_FILES:
        assert canon.CANON_FILE_BLOBS[name] == _git_blob((SPEC_DIR / name).read_bytes()), name
    assert canon.canon_file_mismatches(SPEC_DIR) == {}
    canon.assert_canon_files_match(SPEC_DIR)


@pytest.mark.parametrize("data", [b"", b"\n", b"State is not measurement.", bytes(range(256)) * 4097])
def test_git_blob_sha1_is_git_identity(canon, data):
    assert canon.git_blob_sha1(data) == _git_blob(data)


def _copy_canon(tmp_path: Path) -> Path:
    for name in CANON_FILES:
        shutil.copy2(SPEC_DIR / name, tmp_path / name)
    return tmp_path


def test_same_size_byte_drift_is_visible_and_fails_closed(canon, tmp_path):
    root = _copy_canon(tmp_path)
    assert canon.canon_file_mismatches(root) == {}
    target = root / "AXIOMS.md"
    stat = target.stat()
    data = bytearray(target.read_bytes())
    i = data.index(b"Thing is that which is.")
    data[i] = ord("t")  # one byte, same length
    target.write_bytes(bytes(data))
    os.utime(target, ns=(stat.st_atime_ns, stat.st_mtime_ns))  # same mtime too
    mismatches = canon.canon_file_mismatches(root)
    assert list(mismatches) == ["AXIOMS.md"]
    assert mismatches["AXIOMS.md"]["observed"] == _git_blob(bytes(data))
    with pytest.raises(canon.CanonIntegrityError):
        canon.assert_canon_files_match(root)


def test_missing_canon_file_fails_closed(canon, tmp_path):
    root = _copy_canon(tmp_path)
    (root / "GLOSSARY.md").unlink()
    assert canon.canon_file_mismatches(root)["GLOSSARY.md"]["observed"] is None
    with pytest.raises(canon.CanonIntegrityError):
        canon.assert_canon_files_match(root)


def test_canon_digest_is_stable_and_binds_spine_and_manifest(canon, monkeypatch):
    first = canon.canon_digest()
    assert first == canon.canon_digest()
    assert re.fullmatch(r"[0-9a-f]{64}", first)
    monkeypatch.setattr(canon, "ROOT_SPINE", canon.ROOT_SPINE[:-1] + ("A tensor is a thing.",))
    assert canon.canon_digest() != first
    monkeypatch.undo()
    blobs = dict(canon.CANON_FILE_BLOBS, **{"AXIOMS.md": "0" * 40})
    monkeypatch.setattr(canon, "CANON_FILE_BLOBS", blobs)
    assert canon.canon_digest() != first
