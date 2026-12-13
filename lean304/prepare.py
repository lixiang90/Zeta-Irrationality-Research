"""Export only the immutable OAI import closure needed for this Lake project."""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

PIN = "0a7d702ba75db81ba09de7600adeefcd637588c1"
TREE = "af2469e86b22f8630945633eb306d60c2b5c0575"
MANIFEST = "910774d188bf2eeea62e010e4fa55f17f9b5310795d38b6fd9067143fec4fc7b"
ROOT = Path(__file__).resolve().parent
PREFIX = "OAI.NumberTheory.Transcendence."
OMEGA = PREFIX + "Deep.Absolute.PPOmegaAction"
OMEGA_SHA = "5f21f6e356de98a0829ffaedbdc5bdd422fc8cef38fbd263d593fefd0dbff9cc"
SLICE_SHA = "0ced8fea7d618af69a69493375f9629238d4c0137e413f398c7475ee359e1d9b"
ROOTS = {PREFIX + name for name in [
    "Proofs.CommonPeriodFields", "Proofs.EulerPi", "Proofs.ExponentialIndependence",
    "Proofs.ExponentialPi", "Proofs.GeometricPeriodFields",
    "MixedTate.Dirichlet.TrivialIndex", "Shared.PrimeLogs", "MixedTate.OneKummer",
    "MumfordTate.Example.Graded", "MumfordTate.Example.Frames", "MumfordTate.Example.Shape",
]}
IMPORT = re.compile(r"(?m)^\s*(?:(?:public|private|meta|all)\s+)*import\s+(?:(?:all|meta)\s+)*([^\s/-]+)")


def imports(source):
    return set(IMPORT.findall(source))


def write_if_new(path, data):
    if path.exists():
        if path.read_bytes() != data:
            raise RuntimeError(f"Conflicting local source: {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def omega_slice(data):
    """Remove exactly two unused declarations. Do not replace them by assumptions."""
    if hashlib.sha256(data).hexdigest() != OMEGA_SHA:
        raise ValueError("Unexpected PPOmegaAction source")
    lines = data.splitlines(keepends=True)
    # 1-based lines 68–82 and 91–97: trunc_preserves and snTruncate_zero.
    result = b"".join(lines[:67] + lines[82:90] + lines[97:])
    if hashlib.sha256(result).hexdigest() != SLICE_SHA:
        raise ValueError("Unexpected PPOmegaAction slice")
    return result


def main(repo, omit_unused=False):
    todo = ROOTS.copy()
    for local in (ROOT / "FourRows").rglob("*.lean"):
        todo |= {x for x in imports(local.read_text(encoding="utf8")) if x.startswith("OAI.")}
    seen, other = {}, set()
    git = ["git", "-C", str(repo)]
    tree = subprocess.check_output(git + ["rev-parse", PIN + "^{tree}"]).decode().strip()
    if tree != TREE:
        raise ValueError(f"Unexpected Git tree: {tree}")
    with subprocess.Popen(git + ["cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as p:
        def blob(name):
            p.stdin.write(f"{PIN}:lean/{name}\n".encode())
            p.stdin.flush()
            header = p.stdout.readline().split()
            if len(header) != 3 or header[1] != b"blob":
                raise ValueError((name, header))
            data = p.stdout.read(int(header[2]))
            if p.stdout.read(1) != b"\n":
                raise ValueError(name)
            if hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() != header[0].decode():
                raise ValueError(f"Git blob mismatch: {name}")
            return data

        if blob("lean-toolchain").strip() != (ROOT / "lean-toolchain").read_bytes().strip():
            raise ValueError("toolchain")
        upstream = json.loads(blob("lake-manifest.json"))
        pins = {p["name"]: p["rev"] for p in upstream["packages"]}
        for dep in json.loads((ROOT / "lake-manifest.json").read_bytes())["packages"]:
            if pins[dep["name"]] != dep["rev"]:
                raise ValueError(f"Dependency pin differs: {dep['name']}")
        write_if_new(ROOT / "LICENSE.openai", blob("LICENSE"))
        while todo:
            mod = todo.pop()
            if mod in seen:
                continue
            if not re.fullmatch(r"OAI(?:\.[^\s.\\/:]+)+", mod):
                raise ValueError(mod)
            name = mod.replace(".", "/") + ".lean"
            data = blob(name)
            seen[mod] = hashlib.sha256(data).hexdigest()
            if omit_unused and mod == OMEGA:
                data = omega_slice(data)
                print("Omitted two unused declarations in", mod, SLICE_SHA)
            write_if_new(ROOT / name, data)
            for dep in imports(data.decode("utf8")):
                if dep.startswith("OAI."):
                    todo.add(dep)
                else:
                    other.add(dep.split(".")[0])
        p.stdin.close()
        if p.wait():
            raise RuntimeError("git cat-file")
    manifest = "".join(f"{seen[m]}  {m.replace('.', '/')}.lean\n" for m in sorted(seen)).encode()
    digest = hashlib.sha256(manifest).hexdigest()
    print(PIN, len(seen), sorted(other), digest)
    if digest != MANIFEST or other != {"Lean", "Mathlib"}:
        raise ValueError("Review the changed OAI import closure")
    (ROOT / "upstream.sha256").write_bytes(manifest)


def populate_cache():
    """Relocate the auxiliary package artifacts unpacked at Mathlib's default paths."""
    subprocess.run(["lake", "exe", "cache", "get"], cwd=ROOT, check=True)
    for dep in json.loads((ROOT / "lake-manifest.json").read_bytes())["packages"]:
        if dep["name"] == "mathlib":
            continue
        package = ROOT / ".lake" / "pinned" / dep["name"]
        src = ROOT / ".lake" / "packages" / dep["name"] / ".lake" / "build"
        if src.is_dir():
            shutil.copytree(src, package / ".lake" / "build", dirs_exist_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, help="openai/math Git checkout")
    parser.add_argument("--mathlib-cache", action="store_true", help="fetch official Mathlib cache")
    parser.add_argument("--omit-unused", action="store_true",
                        help="omit two unused, memory-intensive lemmas in PPOmegaAction")
    options = parser.parse_args()
    main(options.repo, options.omit_unused)
    if options.mathlib_cache:
        populate_cache()
