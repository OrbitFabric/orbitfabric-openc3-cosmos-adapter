from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "orbitfabric_openc3_cosmos_adapter"


@pytest.mark.parametrize("line_end", [b"\n", b"\r\n"])
def test_descriptor_checks_exact_packaged_schema_bytes(tmp_path: Path, line_end: bytes) -> None:
    schema = b"{}\n"
    manifest = tmp_path / "integration_package.json"
    manifest.write_text(
        json.dumps(
            {
                "profile_schemas": [
                    {
                        "path": "schemas/profile.json",
                        "sha256": hashlib.sha256(schema).hexdigest(),
                    }
                ]
            }
        )
    )
    wheel = tmp_path / "sample.whl"
    with zipfile.ZipFile(wheel, "w") as archive:
        archive.write(manifest, f"{PACKAGE}/integration_package.json")
        archive.writestr(f"{PACKAGE}/schemas/profile.json", b"{}" + line_end)

    result = subprocess.run(
        [
            sys.executable,
            "tools/build_release_bundle.py",
            "--wheel",
            str(wheel),
            "--manifest",
            str(manifest),
            "--publisher",
            "orbitfabric",
            "--name",
            "openc3-cosmos",
            "--release-only",
            "--output-dir",
            str(tmp_path),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    descriptor = tmp_path / "adapter-release.json"
    if line_end == b"\n":
        assert result.returncode == 0, result.stderr
        assert json.loads(descriptor.read_bytes())["integration_package"]["sha256"] == (
            hashlib.sha256(manifest.read_bytes()).hexdigest()
        )
    else:
        assert result.returncode != 0
        assert "Wheel schema digest mismatch" in result.stderr
        assert not descriptor.exists()
