# AI Guide by AA

A hands-on, growing guide to getting more out of AI tools, starting with Claude Code. Every chapter uses a setup I actually run, with the real config files and step-by-step screenshots, so you can copy it in a few minutes.

> **Read [SAFETY.md](SAFETY.md) first.** Chapter 1 gives an AI more power on your computer. That is useful, and it also means the AI can act without asking you. The guide shows you how to keep that under control.

## Chapters

| # | Chapter | What you get |
|---|---------|--------------|
| 1 | [Expanding Claude Code's permissions](01-claude-code-permissions/) | Let Claude type, click and run tools without stopping to ask every time, and scope that power down to what you trust |
| 2 | [A sound when Claude finishes](02-reply-sound/) | A chime when Claude Code or claude.ai finishes a reply or needs you, so you can switch tabs and come back on time |

More chapters are coming.

## Words used in this guide

- **Claude Code:** Anthropic's AI coding assistant that runs in your terminal and can edit files and run commands.
- **settings.json:** the file where Claude Code keeps your preferences, at `~/.claude/settings.json` (`~` means your home folder).
- **Permission rule:** a line in settings.json that says which actions Claude may take without asking (`allow`), must ask about (`ask`), or may never take (`deny`).
- **Hook:** a shell command that Claude Code runs on its own at a set moment, for example when it finishes a reply.
- **MCP tool:** a tool that an add-on server gives Claude (MCP stands for Model Context Protocol). Their names look like `mcp__<server>__<tool>`.
- **Chrome extension:** a small add-on for the Chrome browser, loaded here in Developer mode.

## Requirements

- macOS (the sound commands use `afplay`, which ships with macOS)
- [Claude Code](https://code.claude.com/docs/en/setup) installed and signed in
- Google Chrome, for chapter 2's extension

## License

MIT. See [LICENSE](LICENSE).

*This is a personal project. It is not made by, affiliated with, or endorsed by Anthropic.*
