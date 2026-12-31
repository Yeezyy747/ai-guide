# Frequently asked questions

**Do I need to know how to code?**
No. Every step gives you the exact text to copy. [Chapter 0](00-getting-started/README.md) teaches the few Terminal commands you need.

**Doesn't Claude do some of this by itself now?**
Yes, and more each month. [Do you still need this?](BUILT-IN.md) goes through the guide's setups one by one and says when the built-in version is enough.

**Does this work on Windows?**
Not as written. The sound commands (`afplay`, `say`, `osascript`) are Mac-only, and the Terminal steps assume a Mac. Claude Code itself does run on Windows, so the permission rules in Chapter 1 work there; only the file paths and sound commands differ.

**Does Claude Code cost money?**
Claude Code needs a paid Claude plan (Pro or higher). The free plan doesn't include it. Nothing in this guide costs extra.

**Is it safe to give Claude more permissions?**
It's a trade-off. Fewer prompts means less babysitting, but Claude can then act without asking. [SAFETY.md](SAFETY.md) explains the risks and how to keep a few hard limits with deny rules.

**Why don't I see any "Allow?" prompts?**
Recent versions of Claude Code start in auto mode, where a second AI checks actions instead of asking you. Press `Shift + Tab` to switch to Manual mode. [Chapter 1](01-claude-code-permissions/README.md) explains both.

**Does this work with AI tools other than Claude?**
Mostly it's about Claude. [Chapter 6](06-one-setup/README.md) shows how to share one instructions file and one skill with OpenAI's Codex. Codex finds both files, but nobody has tried the full chapter in it yet.

**Can I break my computer by editing settings.json?**
A typo in `settings.json` makes Claude Code ignore or complain about the file; it doesn't harm your Mac. Chapters 1 and 2 start with a backup step and end with undo steps.

**Will my settings be overwritten when Claude Code updates?**
No. Updates don't touch `~/.claude/settings.json`.

**Do the hooks work in the Claude desktop app or on claude.ai?**
Anthropic's docs say hooks also run in the desktop app's **Code** tab, though that hasn't been tested here. That tab already shows its own notification when a session finishes, so you may not need them there. They don't run in normal chats: for claude.ai in Chrome, see Chapter 2, Part B, and for the desktop app's chat, Part C.

**Has all of this been tested?**
Most of it, but not everything. [TESTING.md](TESTING.md) lists what robots check on every change, what I tested by hand, and what hasn't been tested yet.

**Does the Chrome extension send my chats anywhere?**
No. It has no network code at all. It reads the claude.ai page to tell when Claude is replying, and that's it. See [SAFETY.md](SAFETY.md).

**Is this an official Anthropic project?**
No. It's a personal guide. It links to Anthropic's official docs wherever it can.

**I found a mistake. What do I do?**
Open an issue on this repo. See [CONTRIBUTING.md](CONTRIBUTING.md).
