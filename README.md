# AI Guide by AA

![License: MIT](https://img.shields.io/badge/license-MIT-blue) ![Platform: macOS](https://img.shields.io/badge/platform-macOS-lightgrey) ![Level: beginner](https://img.shields.io/badge/level-beginner-brightgreen)

A hands-on, growing guide to getting more out of AI tools, starting with Claude Code. Every chapter uses a setup I actually run, with the real config files, step-by-step instructions and screenshots, so you can copy it in a few minutes, even if you've never used Terminal.

> **Read [SAFETY.md](SAFETY.md) first.** Chapter 1 gives an AI more power on your computer. That's useful, and it also means the AI can act without asking you. The guide shows you how to keep that under control.

## Contents

| # | Chapter | What you get | Time |
|---|---------|--------------|------|
| 0 | [Getting started](00-getting-started/) | Terminal basics, installing Claude Code, your first session | 20 min |
| 1 | [Expanding Claude Code's permissions](01-claude-code-permissions/) | Let Claude type, click and run tools without asking every time, with hard limits you choose | 15 min |
| 2 | [A sound when Claude finishes](02-reply-sound/) | A chime when Claude Code or claude.ai finishes a reply or needs you | 15 min |
| 3 | [Next ideas to try](03-next-ideas/) | Banners, spoken alerts, per-project permissions, a "never do this" list | 5 min each |
| 4 | [Build-and-test agent loop](04-agent-loop/) | Claude splits a task among helpers, then tests and fixes the result | 5 min |
| 5 | [Claude in Chrome across tabs](05-chrome-tabs/) | Share several tabs with Claude at once | 2 min |

**Help pages:** [Safety](SAFETY.md) · [Glossary](GLOSSARY.md) · [FAQ](FAQ.md) · [Troubleshooting](TROUBLESHOOTING.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

## How to use this guide

1. Read [SAFETY.md](SAFETY.md) (2 minutes).
2. New to Terminal? Do [Chapter 0](00-getting-started/) first. Otherwise pick any chapter.
3. Each chapter starts with what you'll build and what you need, then walks you through numbered steps. Copy the commands from the grey boxes exactly.
4. Every chapter ends with a "Check it worked" step, a table of common problems and how to undo everything.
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
- Google Chrome, for Chapter 2's extension

## Repo layout

```
ai-guide/
├── 00-getting-started/        Terminal basics and installing Claude Code
├── 01-claude-code-permissions/ Chapter 1 guide and my settings file
├── 02-reply-sound/            Chapter 2 guide, hooks file and Chrome extension
├── 03-next-ideas/             More projects using the same skills
├── GLOSSARY.md  FAQ.md  TROUBLESHOOTING.md  SAFETY.md
├── ANALYTICS.md               How this repo tracks its own views
├── scripts/  stats/           The traffic-stats robot and its saved numbers
└── .github/                   Issue templates and the daily stats workflow
```

## For the author: tracking views

This repo saves its own view and visitor stats every day. See [ANALYTICS.md](ANALYTICS.md).

## License

MIT. See [LICENSE](LICENSE). You can copy, change and share anything here.

*This is a personal project. It is not made by, affiliated with, or endorsed by Anthropic.*
