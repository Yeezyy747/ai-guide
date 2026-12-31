# Safety first

Claude Code can run commands and change files on your computer. Newer versions start in **auto mode**, where it often does this without asking you. Know what that means before you use it, and before you allow more in Chapter 1.

## Safe auto mode in five steps

In auto mode a second AI, called a **classifier**, checks actions and blocks ones that look dangerous. By default that includes running a script straight from the internet, mass deletion, force-pushing to GitHub and sending private data out. It helps, but it is an AI making judgment calls, so it can miss things.

1. **Know which mode you're in.** The bottom of the screen says `⏵⏵ auto mode on` or `⏸ manual mode on`. `Shift + Tab` switches.
2. **Add deny rules** for things that must never happen. They work in every mode (see Chapter 1).
3. **Add ask rules** for things you want to see first, like `Bash(git push *)`. Claude asks even in auto mode.
4. **Turn on the sandbox** with `/sandbox`, once in each project ([how, and its limits](01-claude-code-permissions/README.md#a-second-wall-the-sandbox)).
5. **Use Manual mode for anything sensitive:** accounts, money, other people's files, or instructions copied from a stranger.

To always start in Manual mode, put this in `~/.claude/settings.json`:

```json
{
  "permissions": {
    "defaultMode": "default"
  }
}
```

**Never use `--dangerously-skip-permissions`** on your everyday computer. It turns the checks off. It belongs only inside a **container** or **virtual machine** (a sealed-off pretend computer that you can throw away).

Sources: [permission modes](https://code.claude.com/docs/en/permission-modes), [sandboxing](https://code.claude.com/docs/en/sandboxing).

## What broad permissions mean

- **Claude can act without asking.** With an `allow` rule, Claude runs that action the moment it decides to. If it misreads your request, or reads a web page or file that contains hidden instructions (called *prompt injection*), it can act on that too.
- **Typing and clicking reach everything on screen.** A tool that can type and click on your computer can reach your email, your bank tab, and your settings, not just your project.
- **`bypassPermissions` mode skips almost all prompts.** Anthropic's docs say to use it only in isolated environments like containers or virtual machines. This guide does not recommend it on your everyday computer.

**Deny rules are not a full safety net.** A rule like `Read(~/.ssh/**)` or `Bash(rm -rf *)` covers that tool and pattern only. Some other commands (for example a script that opens files itself) or a tool that types and clicks on your screen can do the same things another way.

## How to keep it under control

1. **Allow tools by name, not everything.** `"mcp__puppeteer__*"` allows one server's tools. A bare `"*"` allow is ignored by Claude Code anyway, and that is a good thing.
2. **Deny the dangerous things outright.** Deny rules always win over allow rules. Examples: `"Bash(rm -rf *)"`, `"Bash(curl *)"`, `"Read(.env)"`, `"Read(~/.ssh/**)"`.
3. **Use `ask` for actions you want to see first,** like `"Bash(git push *)"`.
4. **Keep powerful settings per project** in `.claude/settings.local.json` (not committed to git) instead of in your global `~/.claude/settings.json`, so they only apply where you chose.
5. **Lock yourself out of bypass mode** if you never want it: set `"disableBypassPermissionsMode": "disable"` under `permissions`.
6. **Watch the first runs.** Stay at the keyboard the first few times you use new permissions.
7. **Undo is one edit away.** Remove the rule in `/permissions`, or delete it from settings.json and restart Claude Code.

## Add-ons that can see your screen

- **The Chrome extension (Chapter 2, Part B)** reads the claude.ai page to tell when Claude is replying. It only runs on claude.ai, keeps nothing, and sends nothing anywhere: there's no network code in it. You can read all of it in [chrome-extension/](02-reply-sound/chrome-extension/README.md).
- **The Mac app watcher (Chapter 2, Part C)** needs Accessibility access, which lets an app read and control other apps. It switches on the Claude app's accessibility mode so it can read the window, and never clicks or types. Only turn it on if you're comfortable with that, and read [main.swift](02-reply-sound/mac-app-watcher/main.swift) first.

## Phone alerts and Remote Control

Chapter 2's phone alerts use **Remote Control**, which lets you steer Claude Code on your Mac from the Claude app. Anyone signed in to your Claude account could do the same while it's on. Keep that account to yourself, and disconnect with `/remote-control` when you don't need it.

## Never commit secrets

Before you share your own settings, remove API keys, tokens, passwords and anything else private, like your username or home folder path. The config and code files in this repo contain no keys, tokens or passwords, and an automated check scans for them on every change (see [TESTING.md](TESTING.md)).

## Browsers and web pages

An AI that reads web pages can be tricked by text hidden in them. [Chapter 5](05-chrome-tabs/README.md) shows how to limit the damage with a separate Chrome profile and manual approvals.

Source: [Claude Code permissions docs](https://code.claude.com/docs/en/permissions).
