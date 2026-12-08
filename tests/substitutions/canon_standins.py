"""Usage: python tests/substitutions/canon_standins.py  (needs pytest and git)

Run tests/test_canon_spec.py against plausible standard-tech stand-ins for canon.py.

Each stand-in must make the check FAIL. Exit code 0 only if every stand-in fails
and the unmodified archived file passes.
"""
import subprocess, sys, tempfile, pathlib, os
REPO = pathlib.Path(__file__).resolve().parents[2]
ORIG = (REPO / "archive/src/metapat/canon.py").read_text()
PY = sys.executable

def sub(old, new):
    assert old in ORIG, old
    return ORIG.replace(old, new, 1)

STANDINS = {
    "S0 unmodified archived canon.py (control: must PASS)": ORIG,
    "S1 plain SHA-1 of file bytes instead of Git blob identity":
        sub('header = f"blob {len(data)}\\0".encode("ascii")\n    return hashlib.sha1(header + data).hexdigest()',
            'return hashlib.sha1(data).hexdigest()'),
    "S2 SHA-256 truncated to 40 hex (standard content hash)":
        sub('header = f"blob {len(data)}\\0".encode("ascii")\n    return hashlib.sha1(header + data).hexdigest()',
            'return hashlib.sha256(data).hexdigest()[:40]'),
    "S3 size+mtime change detection instead of byte identity":
        sub('observed[name] = git_blob_sha1(path.read_bytes())',
            'observed[name] = CANON_FILE_BLOBS[name] if path.stat().st_size > 0 else git_blob_sha1(path.read_bytes())'),
    "S4 verifier that never reports drift":
        sub('    observed = observed_canon_file_blobs(root)\n    return {',
            '    observed = observed_canon_file_blobs(root)\n    return {} or {'
            ).replace('if observed[name] != expected\n    }', 'if False\n    }'),
    "S5 paraphrased root spine (summary instead of exact text)":
        sub('"Thing is that which is.",\n    "Boundary', '"A thing is whatever exists.",\n    "Boundary'),
    "S6 paraphrased glossary definition":
        sub('"state": "A metricable property of a thing."', '"state": "A measurable property of a thing."'),
    "S7 reordered extension (sorted for convenience)":
        sub('TIME_DEFINITION = "Time is sequential transformation."',
            'PRIMITIVE_EXTENSION = tuple(sorted(PRIMITIVE_EXTENSION))\nTIME_DEFINITION = "Time is sequential transformation."'),
}
ok = True
for label, text in STANDINS.items():
    with tempfile.TemporaryDirectory() as d:
        pkg = pathlib.Path(d) / "metapat"; pkg.mkdir()
        (pkg / "canon.py").write_text(text)
        r = subprocess.run([PY, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_canon_spec.py"],
                           cwd=REPO, env={**os.environ, "METAPAT_CHECK_SRC": d}, capture_output=True, text=True)
        summary = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip()[-200:]
        failed = [l.split(" - ")[0].replace("FAILED tests/test_canon_spec.py::", "") for l in r.stdout.splitlines() if l.startswith(("FAILED", "ERROR"))]
        want_pass = label.startswith("S0")
        good = (r.returncode == 0) if want_pass else (r.returncode != 0)
        ok &= good
        print(f"{'OK ' if good else 'BAD'} | {label} | exit={r.returncode} | {summary} | {', '.join(failed)}")
sys.exit(0 if ok else 1)
