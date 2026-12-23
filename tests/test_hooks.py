"""Checks 02-reply-sound/claude-code-hooks.json.

1. It's valid JSON with the shape Claude Code expects.
2. The quiet-mode guard at the start of each command works: the command is
   skipped when its parent process was started with -p or --print, and runs
   otherwise. Claude Code runs hook commands with `sh -c`, and the parent of
   that shell is Claude Code itself. Here a small Python process stands in for
   Claude Code, and afplay/osascript are swapped for `echo` so it runs on Linux.

Run: python3 tests/test_hooks.py
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / "02-reply-sound" / "claude-code-hooks.json").read_text())

assert set(cfg) == {"hooks"}, "only a top-level 'hooks' key"
assert set(cfg["hooks"]) == {"Stop", "Notification"}
assert cfg["hooks"]["Notification"][0]["matcher"] == "permission_prompt"

# The guard is passed in an environment variable, not as an argument, so the
# stand-in's own arguments are only the ones being tested.
LAUNCHER = "import os, subprocess, sys; sys.exit(subprocess.run([os.environ['SHELL_BIN'], '-c', os.environ['GUARD']]).returncode)"
CASES = [
    ([], True),
    (["--resume"], True),
    (["--permission-mode", "plan"], True),
    (["-p", "hello"], False),
    (["-p"], False),
    (["--print", "hello"], False),
]

failures = 0
for event, groups in cfg["hooks"].items():
    for group in groups:
        for hook in group["hooks"]:
            assert hook["type"] == "command"
            cmd = hook["command"]
            assert cmd.startswith("case "), f"{event}: guard missing"
            guard = cmd.split("esac;")[0] + "esac; echo RAN"
            for shell in ["sh", "bash"]:
                for args, should_run in CASES:
                    env = {"GUARD": guard, "SHELL_BIN": shell, "PATH": "/usr/bin:/bin"}
                    out = subprocess.run([sys.executable, "-c", LAUNCHER, *args],
                                         capture_output=True, text=True, env=env).stdout
                    ran = "RAN" in out
                    ok = ran == should_run
                    failures += not ok
                    label = " ".join(args) or "(none)"
                    print(f"{'ok  ' if ok else 'FAIL'} {event} in {shell}: parent args {label} -> {'runs' if ran else 'silent'}")
sys.exit(1 if failures else 0)
