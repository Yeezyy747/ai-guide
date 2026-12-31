# Changelog

Notable changes to this guide, newest first.

## 1.3.0 (2026-12-31)

Every chapter re-checked against Anthropic's current docs. Claude Code 2.1.358 is still the newest version.

- **New page, [Do you still need this?](BUILT-IN.md):** what Claude now does by itself, setup by setup, and when this guide's version is still worth using
- **Chapter 2, new:** alerts on your phone, using Claude Code's own Remote Control
- **Chapter 2:** the built-in bell is now one line typed inside Claude Code, with no file to edit. Explains when each alert fires: the bell about a minute after Claude finishes, permission alerts after about 6 seconds. Points to the built-in alerts in claude.ai and the Claude app
- **Chapter 3, fixed:** the "needs you" sound and banner also went off about a minute after every finished reply. They now go off only for permission questions
- **Chapters 1 and 3, fixed:** the `.env` rules covered only the top folder of a project. They now cover the folders inside it too
- **Chapter 1, fixed:** `/sandbox` turns the sandbox on for one project, not everywhere. Adds how to turn it on everywhere, and `/permissions` as the quick way to add a rule
- **Chapter 4:** compares the skill with the built-in `/goal`, `/verify` and `/batch`. A new skill no longer needs a restart
- **Chapter 6:** `CLAUDE.local.md` also stops Claude Code from reading `AGENTS.md`
- **Chapter 6:** checked in Codex itself for the first time: it loads the instructions file and lists the skill
- FAQ, fixed: hooks also run in the Claude app's Code tab
- Checks: every settings snippet in the guide must be valid JSON, and Chapter 2's hooks must match the file you download. The robots use newer GitHub actions, because the old ones ran on a retired version of Node.js

If you copied Chapter 1's or 3's rules or Chapter 3's sounds before today, copy them again to get the fixes.

## 1.2.2 (2026-12-30)

- Chapter 4 is now a full short lesson: what it does, a practice task, how to check the skill loaded, common problems and undo
- Chapter 3: where each snippet goes, how to check it and how to undo it

## 1.2.1 (2026-12-29)

- Chapters 1 and 2 each keep their own settings backup (`settings.before-chapter-1.json`, `settings.before-chapter-2.json`), and running a backup step twice no longer overwrites the first copy. Before, doing Chapter 2 after Chapter 1 replaced Chapter 1's backup, so its undo step brought the new permissions back.
- Chapter 1's undo now says it also removes later changes, and how to remove only the permissions
- Troubleshooting: lists every backup file, no longer says settings are read only at start, and orders chapters by number

## 1.2.0 (2026-12-28)

Checked against the docs for Claude Code 2.1.358.

- Chapter 1: explains auto mode and Manual mode, and adds the sandbox
- Chapter 2: built-in bell option (nothing to install), plugin install, and the missing "Part A problems" table
- Chapter 4: one command downloads the skill to the right place
- Chapter 5: rewritten with prompt-injection safety, a separate Chrome profile and approval modes
- New Chapter 6: one instructions file and skill for Claude Code and Codex
- Safety page: "Safe auto mode in five steps"
- Two installable plugins: `reply-sound` and `build-and-test`
- Checks now catch broken `#section` links and invalid plugins
- Links that redirected now go straight to the final page, and a preview image was added in `assets/`

## 1.1.0 (2026-12-28)

- One-command installer (and uninstaller) for the Claude Code sounds
- Chapter 1: corrected what permission rules can skip with the built-in computer-use server

## 1.0.0 (2026-12-23)

First public release.

- Chapters 0 to 5, plus safety, glossary, FAQ and troubleshooting pages
- Automated checks on every change, and [TESTING.md](TESTING.md) listing what's tested
- Chrome extension: toolbar icon added (version 2.1)

## Before 1.0.0

- Chapter 0: Terminal basics and installing Claude Code
- Chapter 1: Expanding Claude Code's permissions, step by step
- Chapter 2: A sound when Claude finishes (Claude Code hooks and a Chrome extension)
- Chapter 3: Next ideas to try
- Chapter 2: added the extension files, permission alerts and an experimental Mac app watcher
- Chapter 4: an agent build-and-test loop
- Chapter 5: using Claude in Chrome across several tabs
- Glossary, FAQ, troubleshooting index and safety guide
- Daily saving of the repo's traffic stats
