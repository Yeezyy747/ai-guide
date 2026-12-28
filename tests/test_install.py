"""Checks 02-reply-sound/install.py in a throwaway home folder.

Run: python3 tests/test_install.py
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "02-reply-sound" / "install.py"
EXPECTED = json.loads((ROOT / "02-reply-sound" / "claude-code-hooks.json").read_text())


def run(home, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          env={**os.environ, "HOME": home}, capture_output=True, text=True)


with tempfile.TemporaryDirectory() as home:
    path = pathlib.Path(home) / ".claude" / "settings.json"
    assert run(home).returncode == 0
    assert json.loads(path.read_text()) == EXPECTED, "installer and JSON file differ"
    first = path.read_text()
    assert run(home).returncode == 0 and path.read_text() == first, "second run must change nothing"
    assert run(home, "--uninstall").returncode == 0
    assert json.loads(path.read_text()) == {}

    mine = {"permissions": {"deny": ["Read(~/.ssh/**)"]},
            "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "say hi"}]}]}}
    path.write_text(json.dumps(mine))
    assert run(home).returncode == 0
    merged = json.loads(path.read_text())
    assert merged["permissions"] == mine["permissions"] and len(merged["hooks"]["Stop"]) == 2
    assert list(path.parent.glob("settings.backup-*.json")), "no backup made"
    assert run(home, "--uninstall").returncode == 0
    assert json.loads(path.read_text()) == mine, "uninstall must keep the user's own settings"

    path.write_text("{ broken")
    assert run(home).returncode == 1 and path.read_text() == "{ broken"
    assert run(home, "--oops").returncode == 2

print("Installer checks passed")
