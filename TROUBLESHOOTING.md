# Troubleshooting

Start with the general checks, then jump to the chapter you're on.

## General checks (fix most problems)

1. **Is your settings file valid?**

   ```bash
   python3 -m json.tool ~/.claude/settings.json
   ```

   An error names the line with the problem. Usually it's a missing comma, an extra comma after the last item, or curly quotes `“ ”` instead of straight quotes `"`.

2. **Did you restart Claude Code?** It usually notices changes to settings by itself, but not always. Type `/exit`, then run `claude` again.

3. **Ask Claude Code for a health check:**

   ```bash
   claude doctor
   ```

   It lists install problems and settings it couldn't read. Typing `/doctor` inside Claude Code goes further: it also offers to fix what it finds, and asks you first.

4. **See what Claude Code actually loaded:** inside Claude Code, run `/permissions` (for Chapter 1) or `/hooks` (for Chapter 2).

5. **Still stuck? Go back to a backup.** See which ones you have:

   ```bash
   ls ~/.claude/settings.*.json
   ```

   `settings.before-chapter-1.json` and `settings.before-chapter-2.json` come from those chapters' backup steps. `settings.backup-` plus a date comes from the sound installer. Copy the one from before your problem started back into place, for example:

   ```bash
   cp ~/.claude/settings.before-chapter-1.json ~/.claude/settings.json
   ```

## By chapter

| Chapter | Problems table |
|---------|----------------|
| 0: Getting started | [Common problems](00-getting-started/README.md#common-problems) |
| 1: Permissions | [Common problems](01-claude-code-permissions/README.md#common-problems) |
| 2: Reply sound, Claude Code hooks | [Part A problems](02-reply-sound/README.md#part-a-problems) |
| 2: Reply sound, Chrome extension | [Part B problems](02-reply-sound/README.md#part-b-problems) |
| 4: Agent loop | [Common problems](04-agent-loop/README.md#common-problems) |
| 5: Claude in Chrome | [Common problems](05-chrome-tabs/README.md#common-problems) |
| 6: One setup for every AI | [Common problems](06-one-setup/README.md#common-problems) |
| Traffic stats | [Test it](ANALYTICS.md#step-3-test-it) |

## Reporting a problem

If none of this helps, [open an issue](https://github.com/Yeezyy747/ai-guide/issues/new/choose) and include what you did, what you expected and what happened instead. Paste error messages as text, and remove anything private (names, emails, keys) first.
