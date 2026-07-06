"""Standalone-boot smoke test: the installed `pwm-research` console script
must run and exit cleanly for --help, without needing the AI4Science repo
checked out or on PYTHONPATH (only the editable/installed venv packages)."""

import os
import subprocess
import sys


def test_help_exits_zero():
    exe = os.path.join(os.path.dirname(sys.executable), "pwm-research")
    assert os.path.exists(exe), f"console script not found at {exe}"
    r = subprocess.run(
        [exe, "--help"], capture_output=True, text=True, timeout=120
    )
    assert r.returncode == 0, f"stdout={r.stdout!r} stderr={r.stderr!r}"
    assert "Usage: pwm-research" in r.stdout
