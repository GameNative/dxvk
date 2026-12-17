#!/usr/bin/env python3
"""Package a DXVK build into the two .wcp files GameNative installs.

Usage: package-wcp.py <build dir with x64/x32/arm64x> <version name> <out dir>

  dxvk-<version>.wcp          x64 DLLs in system32, x86 in syswow64 (x86_64 Proton)
  dxvk-<version>-arm64ec.wcp  ARM64X DLLs in system32, x86 in syswow64 (ARM64EC Proton)
"""

import json
import shutil
import sys
import tarfile
import tempfile
from pathlib import Path

FLAVORS = (
    ("", "x64", "x86_64 Proton"),
    ("-arm64ec", "arm64x", "ARM64EC Proton"),
)


def package(build: Path, version: str, out: Path, suffix: str, system32_arch: str, label: str) -> Path:
    name = f"{version}{suffix}"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        files = []
        for folder, arch, target in (("system32", system32_arch, "${system32}"), ("syswow64", "x32", "${syswow64}")):
            dlls = sorted((build / arch).glob("*.dll"))
            if not dlls:
                sys.exit(f"no DLLs in {build / arch}")
            (root / folder).mkdir()
            for dll in dlls:
                shutil.copy2(dll, root / folder / dll.name)
                files.append({"source": f"{folder}/{dll.name}", "target": f"{target}/{dll.name}"})
        profile = {
            "type": "DXVK",
            "versionName": name,
            "versionCode": 1,
            "description": f"DXVK {version} for {label} (GameNative build)",
            "files": files,
        }
        (root / "profile.json").write_text(json.dumps(profile, indent=2) + "\n")
        wcp = out / f"dxvk-{name}.wcp"
        with tarfile.open(wcp, "w:xz") as tar:
            for entry in ("profile.json", "system32", "syswow64"):
                tar.add(root / entry, arcname=entry)
    return wcp


def main() -> None:
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    build, version, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    out.mkdir(parents=True, exist_ok=True)
    for suffix, arch, label in FLAVORS:
        print(package(build, version, out, suffix, arch, label))


if __name__ == "__main__":
    main()
