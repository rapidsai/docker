# Copyright (c) 2026, NVIDIA CORPORATION & AFFILIATES. All rights reserved.

import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "ci" / "normalize-rapids-version.sh"


def run(version, output_file):
    # Fixed script path and test-controlled argument; no untrusted input.
    return subprocess.run(  # noqa: S603
        [str(SCRIPT), version],
        env={"GITHUB_OUTPUT": str(output_file), "PATH": "/usr/bin:/bin"},
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.parametrize("version", ["26.12", "26.02"])
def test_already_normalized_passes_through_silently(tmp_path, version):
    out = tmp_path / "out"
    result = run(version, out)
    assert result.returncode == 0
    assert out.read_text() == f"rapids_ver={version}\n"
    assert "::notice" not in result.stdout


@pytest.mark.parametrize(
    "version",
    ["26.12.00", "v26.12", "v26.12.00", "26.12.1"],
)
def test_strips_v_and_patch_with_notice(tmp_path, version):
    out = tmp_path / "out"
    result = run(version, out)
    assert result.returncode == 0
    assert out.read_text() == "rapids_ver=26.12\n"
    assert "::notice" in result.stdout
    assert f"'{version}' to '26.12'" in result.stdout


@pytest.mark.parametrize(
    "version",
    ["", "26", "26.1", "2026.12", "V26.12", "26.12.00a", "26.12-cuda13", " 26.12", "26.12.00\n"],
)
def test_rejects_invalid_versions_without_output(tmp_path, version):
    out = tmp_path / "out"
    result = run(version, out)
    assert result.returncode == 1
    assert "::error::" in result.stderr
    assert not out.exists()


def test_requires_github_output(tmp_path):
    result = subprocess.run(  # noqa: S603  # fixed script path, constant argument
        [str(SCRIPT), "26.12"],
        env={"PATH": "/usr/bin:/bin"},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "GITHUB_OUTPUT" in result.stderr
