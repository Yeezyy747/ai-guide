# What's tested

I want you to know exactly what has been checked before you copy anything. Here's the honest list.

## Checked automatically on every change

GitHub Actions (GitHub's built-in robot) runs these each time the repo changes. The green tick or red cross next to the latest commit on the repo's main page shows the result.

| Check | What it proves | File |
|-------|----------------|------|
| JSON check | Every settings and manifest file is valid JSON, so copying it won't break your settings | [scripts/check_repo.py](scripts/check_repo.py) |
| Settings snippets | Every settings example printed in the guide is valid JSON, and the hooks printed in Chapter 2 match the file you download | [scripts/check_repo.py](scripts/check_repo.py) |
| Extension files | The extension is Manifest V3 (Chrome's current extension format) and every file it uses is there | [scripts/check_repo.py](scripts/check_repo.py) |
| Links | Every link between pages in this guide goes to a file, and every `#section` link goes to a real heading | [scripts/check_repo.py](scripts/check_repo.py) |
| Plugins | Both plugins and the marketplace list pass `claude plugin validate`, and their files match the chapter copies | [checks.yml](.github/workflows/checks.yml), [scripts/check_repo.py](scripts/check_repo.py) |
| Secrets scan | No API keys, tokens or private keys are in any file | [scripts/check_repo.py](scripts/check_repo.py) |
| Syntax | The JavaScript and the Mac app's build script have no typos that would stop them running | [checks.yml](.github/workflows/checks.yml) |
| Hooks quiet mode | The `case ... esac` guard in [claude-code-hooks.json](02-reply-sound/claude-code-hooks.json) stays silent for `claude -p` and `claude --print`, and plays otherwise, in both `sh` and `bash` | [tests/test_hooks.py](tests/test_hooks.py) |
| Sound installer | In a throwaway folder, [install.py](02-reply-sound/install.py) adds the hooks, keeps your other settings, backs up first, removes only what it added and leaves a broken file alone | [tests/test_install.py](tests/test_install.py) |
| Extension page watcher | On fake claude.ai pages, `content.js` spots a reply starting, finishing (after 8 quiet seconds) and a permission prompt, marks the tab, and ignores look-alike buttons | [tests/content.test.mjs](tests/content.test.mjs) |

To run them yourself:

```bash
python3 scripts/check_repo.py
python3 tests/test_hooks.py
python3 tests/test_install.py
cd tests && npm install && npm test
```

(`npm` comes with [Node.js](https://nodejs.org/en), a tool for running JavaScript outside the browser.)

## Tested by hand on my Mac

- Chapter 2 Part A: the hooks play a sound when Claude Code finishes a reply.
- Chapter 2 Part B: the extension chimes when a reply finishes on claude.ai.

## Tested once on Linux (December 2026)

- Adding this repo as a marketplace and installing and removing both plugins, in a throwaway home folder, with Claude Code 2.1.358.
- The Chapter 6 commands that create the skill and the link. In that folder, Codex 0.180.0 loaded `AGENTS.md` and listed the skill (checked with `codex debug prompt-input`, without signing in).
- `/config notifChannel=terminal_bell` and `/config notifChannel=auto` (Chapter 2, Option 0): Claude Code saves and resets the setting. Whether you hear the bell needs a real Mac.

## Not tested yet

- **Plugin sounds on a real Mac,** and **using the Chapter 6 skill in a real Codex or Claude Code chat.**
- **Hearing the built-in bell (Chapter 2, Option 0), the phone alerts (Chapter 2, Option 1), claude.ai's Response completions switch, `/goal` (Chapter 4), the sandbox steps (Chapter 1) and the Chapter 5 safety steps:** written from Anthropic's docs.
- **The one-command installer on a real Mac:** only checked by the automated test above, on Linux.
- **Chapters 0, 1, 3, 4, 5 and 6, start to finish:** not yet re-checked step by step by hand.
- **Chapter 2 Part C:** the Mac app watcher as a whole, until I've re-checked it by hand.
- **Permission-prompt sounds in Parts A and B:** only checked by the automated tests above, not yet by hand.
- **Loading the extension in a real Chrome by a robot:** the automated tests use a fake page, not Chrome itself, and not the real claude.ai (which changes its page design from time to time).
- **Sounds and banners:** robots can't hear, so the macOS sounds (`afplay`, `osascript`) and Chrome's sounds are only tested by hand.
- **Building the Mac app:** `swiftc` (Apple's Swift compiler) only runs on a Mac, so the build is only syntax-checked here.
- **Windows and Linux:** everything here is written for macOS.

Found something that doesn't work? [Open a bug report](https://github.com/Yeezyy747/ai-guide/issues/new?template=bug_report.md).
