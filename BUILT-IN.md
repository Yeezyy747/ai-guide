# Do you still need this?

Claude changes fast. Some setups in this guide started as gaps in Claude that Anthropic has since filled, partly or fully. This page goes through them one by one, so you can use the built-in version when it's enough and skip the extra work.

**Last checked:** December 2026, against Anthropic's docs for Claude Code 2.1.358. To see your own version, run `claude --version`. To update, run `claude update`.

New to any word here? Check the [Glossary](GLOSSARY.md).

## The short version

| Setup in this guide | Built into Claude now? | Start with |
|---------------------|------------------------|------------|
| [Sound when Claude Code finishes](02-reply-sound/README.md#part-a-claude-code-hooks) | Partly | The built-in bell |
| [Sound when claude.ai finishes](02-reply-sound/README.md#part-b-the-chrome-extension-for-claudeai) | Partly | The built-in switch |
| [Mac app watcher](02-reply-sound/README.md#part-c-the-claude-mac-app-experimental) | Yes for the Code tab, partly for chats | The app's own notifications |
| [Fewer "Allow?" questions](01-claude-code-permissions/README.md) | Mostly | Auto mode |
| [Rules for what Claude may never do](01-claude-code-permissions/README.md#step-4-add-the-permissions) | No, you still choose them | This guide |
| [Mac says it out loud](03-next-ideas/README.md#3-have-your-mac-say-it-out-loud) | No, as far as I found | This guide |
| [Build-and-test loop](04-agent-loop/README.md) | Partly | `/goal` |
| [Several Chrome tabs at once](05-chrome-tabs/README.md) | Yes, it always was | Chapter 5 shows how to use it safely |
| [One instructions file for every AI](06-one-setup/README.md) | Yes, mostly | `AGENTS.md` |
| [One skill for every AI](06-one-setup/README.md#step-4-let-claude-code-see-it-too) | No | This guide |

## Sounds and alerts

**Built in now:**

- **A bell:** type `/config notifChannel=terminal_bell` inside Claude Code.
- **A banner:** automatic in the iTerm2, Ghostty and Kitty terminal apps (iTerm2 needs its alerts switched on), but not in Apple's Terminal.
- **An alert on your phone:** through Remote Control, since version 2.1.110 (April 2026). [How to set it up](02-reply-sound/README.md#option-1-an-alert-on-your-phone-no-install-on-your-mac).
- **The Claude app's Code tab** shows a notification when a session finishes and you're looking at something else.
- **claude.ai** has a **Response completions** switch under Settings → General → Notifications. I haven't tested it, and some people have reported that it doesn't always fire.

**This guide's version is still worth it if** you want to pick the sound, hear it the moment Claude finishes (the bell waits about a minute), have different sounds for "done" and "needs you", or get a banner in Apple's Terminal.

## Permissions

**Built in now:**

- **Auto mode** is how Claude Code starts, on every plan since version 2.1.283 (September 2026). A second AI checks actions instead of asking you each time, so long `allow` lists matter much less.
- **`/permissions`** adds and removes rules without editing a file.
- **`/fewer-permission-prompts`** suggests safe commands to allow in one project.
- **`/sandbox`** fences in Terminal commands. It's off until you turn it on, and you turn it on for each project.

**This guide's version is still worth it for** your `deny` and `ask` rules. Auto mode is an AI making judgment calls. A `deny` rule isn't: it blocks what it names in every mode. Claude can't guess which files and actions are off limits for you.

## Build-and-test loop

**Built in now:** `/goal` (since version 2.1.139, May 2026) keeps Claude working until a condition you wrote is met. `/verify` runs your app to check a change. `/batch` splits very large code changes among helpers.

**This guide's skill is still worth it when** you want to see the checks and the plan before anything is built, and want a fresh helper to try the result. `/goal` decides by reading the conversation, so it trusts what Claude reports. [Chapter 4](04-agent-loop/README.md#what-claude-code-now-does-by-itself) compares them.

## One setup for several AIs

**Built in now:** Claude Code reads `AGENTS.md` by itself when there's no `CLAUDE.md` (since version 2.1.277, September 2026). `/import codex` copies a Codex setup into Claude Code once.

**This guide's version is still worth it for** sharing one skill. Claude Code doesn't look in `.agents/`, where Codex keeps skills, so you still need the link from Chapter 6.

---

Found something here that has changed again? [Open a bug report](https://github.com/Yeezyy747/ai-guide/issues/new?template=bug_report.md).

Sources: [changelog](https://code.claude.com/docs/en/changelog), [commands](https://code.claude.com/docs/en/commands), [permission modes](https://code.claude.com/docs/en/permission-modes), [terminal setup](https://code.claude.com/docs/en/terminal-config), [Remote Control](https://code.claude.com/docs/en/remote-control), [desktop app](https://code.claude.com/docs/en/desktop#get-notified-when-a-session-finishes), [goal](https://code.claude.com/docs/en/goal), [memory](https://code.claude.com/docs/en/memory#agents-md)
