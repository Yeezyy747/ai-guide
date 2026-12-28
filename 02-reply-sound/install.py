#!/usr/bin/env python3
"""Add (or remove) this guide's Claude Code sound hooks.

    python3 install.py              add the sounds
    python3 install.py --uninstall  remove them

It only touches the "hooks" part of ~/.claude/settings.json, never your
permissions, and saves a backup copy before changing an existing file.
"""
import json
import pathlib
import shutil
import sys
import time

GUARD = 'case "$(ps -o args= -p $PPID) " in *" -p "*|*" --print "*) exit 0;; esac; '


def command(sound, message):
    return (GUARD + f"afplay /System/Library/Sounds/{sound}.aiff; "
            f"""osascript -e 'display notification "{message}" with title "Claude Code"'""")


# The same hooks as claude-code-hooks.json (tests/test_install.py checks this).
HOOKS = {
    "Stop": [{"hooks": [{"type": "command",
                         "command": command("Glass", "Finished. Waiting for your reply")}]}],
    "Notification": [{"matcher": "permission_prompt",
                      "hooks": [{"type": "command",
                                 "command": command("Sosumi", "Needs your permission")}]}],
}


def add(settings):
    hooks = settings.setdefault("hooks", {})
    for event, groups in HOOKS.items():
        have = hooks.setdefault(event, [])
        have.extend(g for g in groups if g not in have)


def remove(settings):
    hooks = settings.get("hooks", {})
    for event, groups in HOOKS.items():
        if event in hooks:
            hooks[event] = [g for g in hooks[event] if g not in groups]
            if not hooks[event]:
                del hooks[event]
    if "hooks" in settings and not hooks:
        del settings["hooks"]


def main(args):
    if args not in ([], ["--uninstall"]):
        print(__doc__)
        return 0 if args in (["-h"], ["--help"]) else 2
    path = pathlib.Path.home() / ".claude" / "settings.json"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    try:
        settings = json.loads(text) if text.strip() else {}
        before = json.dumps(settings, sort_keys=True)
        (remove if args else add)(settings)
    except (ValueError, AttributeError, TypeError) as error:
        print(f"Nothing changed. {path} has a mistake in it: {error}")
        return 1
    if json.dumps(settings, sort_keys=True) == before:
        print("Nothing to change.")
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        backup = path.with_name(f"settings.backup-{time.strftime('%Y%m%d-%H%M%S')}.json")
        shutil.copy2(path, backup)
        print(f"Backup saved: {backup}")
    path.write_text(json.dumps(settings, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Sounds removed." if args else "Sounds added. Restart Claude Code, then ask it anything.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
