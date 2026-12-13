"""Build from the pinned Lake manifest and fail on an unexpected axiom report."""
from pathlib import Path
import argparse
import hashlib
import os
import re
import subprocess
import sys

from prepare import MANIFEST, OMEGA, OMEGA_SHA, SLICE_SHA

ROOT = Path(__file__).resolve().parent
EXPECTED = {"propext", "Classical.choice", "Quot.sound"}


def check_export():
    """Require the original source closure or the explicit two-declaration slice."""
    manifest = (ROOT / "upstream.sha256").read_bytes()
    if hashlib.sha256(manifest).hexdigest() != MANIFEST:
        raise ValueError("Run prepare.py to regenerate the pinned source manifest")
    entries = dict(line.split("  ", 1)[::-1] for line in manifest.decode().splitlines())
    paths = {p.relative_to(ROOT).as_posix() for p in (ROOT / "OAI").rglob("*.lean")}
    if paths != entries.keys():
        raise ValueError(f"Unexpected or missing OAI file: {paths ^ entries.keys()}")
    mode = "original"
    for name, expected in entries.items():
        actual = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        if actual == expected:
            continue
        if (name == OMEGA.replace(".", "/") + ".lean" and
                expected == OMEGA_SHA and actual == SLICE_SHA):
            mode = f"two unused declarations omitted in {OMEGA}, SHA256 {actual}"
            continue
        raise ValueError(f"Unexpected OAI source contents: {name}")
    print(f"Checked {len(entries)} upstream files, {mode}", flush=True)


def verify(weights):
    check_export()
    os.environ.setdefault("LEAN_NUM_THREADS", "2")
    target = "FourRows.Tower" if weights else "FourRows"
    audit = "AuditWeights.lean" if weights else "Audit.lean"
    names = set(re.findall(r"^#print axioms ([\w.]+)$", (ROOT / audit).read_text(encoding="utf8"), re.M))
    required = "FourRows.CRT.original_independent" if weights else "FourRows.joint_independence"
    if required not in names:
        raise ValueError("Missing required audit target")
    subprocess.run(["lake", "build", target], cwd=ROOT, check=True)
    result = subprocess.run(
        ["lake", "env", "lean", "-j2", "-DautoImplicit=false", audit],
        cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf8",
    )
    print(result.stdout)
    result.check_returncode()
    checked = set()
    for name, raw in re.findall(r"'([\w.]+)' depends on axioms:\s*\[([^\]]*)\]", result.stdout):
        found = set(re.findall(r"[\w.]+", raw))
        if not found <= EXPECTED:
            raise ValueError(f"Unexpected axioms for {name}: {found - EXPECTED}")
        checked.add(name)
    if names - checked:
        raise ValueError(f"Missing axiom reports: {names - checked}")
    print(f"Verified {len(names)} reports including {required}")


if __name__ == "__main__":
    if sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", action="store_true", help="only audit the weight theorem and tower implication")
    verify(parser.parse_args().weights)
