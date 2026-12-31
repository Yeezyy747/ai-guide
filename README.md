# AI Guide by AA

[![Checks](https://github.com/Yeezyy747/ai-guide/actions/workflows/checks.yml/badge.svg)](TESTING.md) ![License: MIT](https://img.shields.io/badge/license-MIT-blue) ![Platform: macOS](https://img.shields.io/badge/platform-macOS-lightgrey) ![Level: beginner](https://img.shields.io/badge/level-beginner-brightgreen)

A hands-on, growing guide to getting more out of AI tools, starting with Claude Code. It's built from setups I actually run, with the real config files and step-by-step instructions, so you can copy them in a few minutes, even if you've never used Terminal.

Chapters 0 to 2 are full walkthroughs. Chapters 3 to 6 are shorter extras. [TESTING.md](TESTING.md) lists exactly what has and hasn't been tested.

> **Read [SAFETY.md](SAFETY.md) first.** Claude Code can act on your computer, often without asking. That's useful, and it needs limits. The guide shows you how to set them.

## Try it in 1 minute

Want a chime and a banner when Claude Code finishes or needs you? On a Mac with Claude Code installed, paste this into Terminal:

```bash
curl -fsSL https://raw.githubusercontent.com/Yeezyy747/ai-guide/main/02-reply-sound/install.py -o ~/Downloads/install-claude-sounds.py && python3 ~/Downloads/install-claude-sounds.py
```

The first part downloads a small script and the second part runs it. It adds two sounds to your Claude Code settings, saves a backup first and leaves your permissions alone. [Read the script](02-reply-sound/install.py) before you run it. Only want a simple bell, or an alert on your phone? Claude Code can now do both [without a script](02-reply-sound/README.md#option-0-the-built-in-bell-no-install). To remove the sounds:

```bash
python3 ~/Downloads/install-claude-sounds.py --uninstall
```

## Install as a plugin

Prefer Claude Code's own add-on system? These two lines add the same sounds (use this or the script above, not both):

```bash
claude plugin marketplace add Yeezyy747/ai-guide
claude plugin install reply-sound@aa-ai-guide
```

To remove: `claude plugin uninstall reply-sound@aa-ai-guide`. [Chapter 3](03-next-ideas/README.md#6-share-your-setup-as-a-plugin) explains plugins.

## What's built in now

Claude changes fast, and some of what this guide teaches is now partly built in. [Do you still need this?](BUILT-IN.md) goes through every setup and says when the built-in version is enough.

## Contents

| # | Chapter | What you get | Time |
|---|---------|--------------|------|
| 0 | [Getting started](00-getting-started/README.md) | Terminal basics, installing Claude Code, your first session | 20 min |
| 1 | [Expanding Claude Code's permissions](01-claude-code-permissions/README.md) | Auto and Manual mode, your own allow and deny rules, and the sandbox | 20 min |
| 2 | [A sound when Claude finishes](02-reply-sound/README.md) | A chime when Claude Code or claude.ai finishes a reply or needs you, or an alert on your phone | 15 min |
| 3 | [Next ideas to try](03-next-ideas/README.md) | Banners, spoken alerts, per-project permissions, a "never do this" list | 5 min each |
| 4 | [Build-and-test agent loop](04-agent-loop/README.md) | Claude splits a task among helpers, then tests and fixes the result. Plus the built-in `/goal` | 5 min |
| 5 | [Claude in Chrome across tabs](05-chrome-tabs/README.md) | Share several tabs with Claude, and stay safe from tricky pages | 10 min |
| 6 | [One setup for every AI](06-one-setup/README.md) | One instructions file and one skill for Claude Code and Codex | 10 min |

**Help pages:** [Do you still need this?](BUILT-IN.md) · [Safety](SAFETY.md) · [What's tested](TESTING.md) · [Glossary](GLOSSARY.md) · [FAQ](FAQ.md) · [Troubleshooting](TROUBLESHOOTING.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

## How to use this guide

1. Read [SAFETY.md](SAFETY.md) (2 minutes).
2. New to Terminal? Do [Chapter 0](00-getting-started/README.md) first. Otherwise pick any chapter.
3. Each chapter starts with what you'll build and what you need, then walks you through numbered steps. Copy the commands from the grey boxes exactly.
4. Chapters 0 to 2 end with a "Check it worked" step, a table of common problems and how to undo everything.
5. Stuck on a word? It's in the [Glossary](GLOSSARY.md). Stuck on an error? See [Troubleshooting](TROUBLESHOOTING.md).

## Five words to know before you start

- **Claude Code:** Anthropic's AI assistant that runs in Terminal and can edit files and run commands for you.
- **settings.json:** the file where Claude Code keeps your preferences, at `~/.claude/settings.json` (`~` means your home folder).
- **Permission rule:** a line in settings.json that says what Claude may do without asking (`allow`), must ask about (`ask`), or may never do (`deny`).
- **Hook:** a command Claude Code runs by itself at a set moment, like when it finishes a reply.
- **Chrome extension:** a small add-on for the Chrome browser.

The full list is in the [Glossary](GLOSSARY.md).

## What you need

- A Mac running macOS 13 or newer (the sound commands are Mac-only)
- A paid Claude plan (Pro or higher) for Claude Code
- Google Chrome, for Chapter 2's extension and Chapter 5
- Codex, only if you want to try it in Chapter 6
- Apple's free developer tools, only for Chapter 2's Mac app watcher (Chapter 2 shows how to install them)

## Repo layout

```
ai-guide/
├── 00-getting-started/          Terminal basics and installing Claude Code
├── 01-claude-code-permissions/  Chapter 1 guide
├── 02-reply-sound/              Chapter 2 guide, plus:
│   ├── claude-code-hooks.json     the sound hooks for Claude Code
│   ├── chrome-extension/          the Chrome extension for claude.ai
│   └── mac-app-watcher/           the experimental Mac app watcher
├── 03-next-ideas/               More projects using the same skills
├── 04-agent-loop/               A reusable "build and test" skill for Claude Code
├── 05-chrome-tabs/              Sharing several tabs with Claude in Chrome
├── 06-one-setup/                One instructions file and skill for several AIs
├── plugins/  .claude-plugin/    The same setups as installable Claude Code plugins
├── AGENTS.md  CLAUDE.md         Notes for AI tools that edit this repo
├── BUILT-IN.md                  What Claude now does by itself, setup by setup
├── SAFETY.md  TESTING.md  GLOSSARY.md  FAQ.md  TROUBLESHOOTING.md
├── tests/  scripts/             Automated checks (see TESTING.md)
├── stats/  ANALYTICS.md         The repo's saved view counts and how they're collected
└── .github/                     Issue forms and the robots that run the checks and save stats
```

## For the author: tracking views

This repo saves its own view and visitor stats every day. See [ANALYTICS.md](ANALYTICS.md).

## License

MIT. See [LICENSE](LICENSE). You can copy, change and share anything here.

*This is a personal project. It is not made by, affiliated with, or endorsed by Anthropic.*
