# Safety first

Chapter 1 removes some of the "Can I do this?" prompts Claude Code shows you. Those prompts are a safety feature. Before you remove any, know what you give up.

## What broad permissions mean

- **Claude can act without asking.** With an `allow` rule, Claude runs that action the moment it decides to. If it misreads your request, or reads a web page or file that contains hidden instructions (called *prompt injection*), it can act on that too.
- **Typing and clicking reach everything on screen.** A tool that can type and click on your computer can reach your email, your bank tab, and your settings, not just your project.
- **`bypassPermissions` mode skips almost all prompts.** Anthropic's docs say to use it only in isolated environments like containers or virtual machines. This guide does not recommend it on your everyday computer.

**Deny rules are not a full safety net.** A rule like `Read(~/.ssh/**)` or `Bash(rm -rf *)` covers that tool and pattern only. A tool that types and clicks on your screen can do the same things another way.

## How to keep it under control

1. **Allow tools by name, not everything.** `"mcp__puppeteer__*"` allows one server's tools. A bare `"*"` allow is ignored by Claude Code anyway, and that is a good thing.
2. **Deny the dangerous things outright.** Deny rules always win over allow rules. Examples: `"Bash(rm -rf *)"`, `"Bash(curl *)"`, `"Read(./.env)"`, `"Read(~/.ssh/**)"`.
3. **Use `ask` for actions you want to see first,** like `"Bash(git push *)"`.
4. **Keep powerful settings per project** in `.claude/settings.local.json` (not committed to git) instead of in your global `~/.claude/settings.json`, so they only apply where you chose.
5. **Lock yourself out of bypass mode** if you never want it: set `"disableBypassPermissionsMode": "disable"` under `permissions`.
6. **Watch the first runs.** Stay at the keyboard the first few times you use new permissions.
7. **Undo is one edit away.** Delete the rule from settings.json and restart Claude Code.

## Add-ons that can see your screen

- **The Chrome extension (Chapter 2, Part B)** reads the claude.ai page to tell when Claude is replying. It only runs on claude.ai, keeps nothing, and sends nothing anywhere: there's no network code in it. You can read all of it in [chrome-extension/](02-reply-sound/chrome-extension/).
- **The Mac app watcher (Chapter 2, Part C)** needs Accessibility access, which lets an app read and control other apps. It switches on the Claude app's accessibility mode so it can read the window, and never clicks or types. Only turn it on if you're comfortable with that, and read [main.swift](02-reply-sound/mac-app-watcher/main.swift) first.

## Never commit secrets

Before you share your own settings, remove API keys, tokens, passwords and anything else private, like your username or home folder path. The config and code files in this repo contain no keys, tokens or passwords, and an automated check scans for them on every change (see [TESTING.md](TESTING.md)).

Source: [Claude Code permissions docs](https://code.claude.com/docs/en/permissions).
