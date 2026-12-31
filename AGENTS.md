# Notes for AI tools editing this repo

This is a beginner guide to AI tools. Read [CONTRIBUTING.md](CONTRIBUTING.md) before writing: define every technical word, one action per step, and never claim something was tested when it was only checked against docs.

## Check your work

Run all of these before saying a change is done:

```bash
python3 scripts/check_repo.py
python3 tests/test_hooks.py
python3 tests/test_install.py
cd tests && npm ci && npm test && cd ..
claude plugin validate .
```

## Keep in step

- `plugins/reply-sound/hooks/hooks.json` must match `02-reply-sound/claude-code-hooks.json`.
- `plugins/build-and-test/skills/agent-build-test-loop/SKILL.md` must match `04-agent-loop/SKILL.md`.
- The hooks shown in `02-reply-sound/README.md` must match `02-reply-sound/claude-code-hooks.json`.
- When a chapter's setup changes, or Claude adds a feature that overlaps with it, update [BUILT-IN.md](BUILT-IN.md).
- Add user-visible changes to [CHANGELOG.md](CHANGELOG.md).

## Never

- Commit keys, tokens, private paths or personal data.
- Add anything that turns off Claude Code's safety checks.
