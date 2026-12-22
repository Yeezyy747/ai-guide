# Frequently asked questions

**Do I need to know how to code?**
No. Every step gives you the exact text to copy. [Chapter 0](00-getting-started/) teaches the few Terminal commands you need.

**Does this work on Windows?**
Not as written. The sound commands (`afplay`, `say`, `osascript`) are Mac-only, and the Terminal steps assume a Mac. Claude Code itself does run on Windows, so the permission rules in Chapter 1 work there; only the file paths and sound commands differ.

**Does Claude Code cost money?**
Claude Code needs a paid Claude plan (Pro or higher). The free plan doesn't include it. Nothing in this guide costs extra.

**Is it safe to give Claude more permissions?**
It's a trade-off. Fewer prompts means less babysitting, but Claude can then act without asking. [SAFETY.md](SAFETY.md) explains the risks and how to keep a few hard limits with deny rules.

**Can I break my computer by editing settings.json?**
A typo in `settings.json` makes Claude Code ignore or complain about the file; it doesn't harm your Mac. Every chapter starts with a backup step and ends with undo steps.

**Will my settings be overwritten when Claude Code updates?**
No. Updates don't touch `~/.claude/settings.json`.

**Do the hooks work in the Claude desktop app or on claude.ai?**
The hooks in Chapter 2 run in Claude Code. For claude.ai in Chrome, use the extension in Chapter 2, Part B. For the desktop app's chat, see the experimental watcher in Part C.

**Is this an official Anthropic project?**
No. It's a personal guide. It links to Anthropic's official docs wherever it can.

**I found a mistake. What do I do?**
Open an issue on this repo. See [CONTRIBUTING.md](CONTRIBUTING.md).
