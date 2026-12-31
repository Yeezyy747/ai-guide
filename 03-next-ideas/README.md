# Chapter 3: Next ideas to try

You now know how to edit `settings.json`, write permission rules and add hooks. These small projects reuse those exact skills. Each one has the code ready to copy.

**Last checked:** December 2026, against Anthropic's docs. These extras have not been re-tested by hand.

New to any word here? Check the [Glossary](../GLOSSARY.md).

## How to use these snippets

1. **Back up first**, as in [Chapter 2, Step A2](../02-reply-sound/README.md#step-a2-add-the-hooks).
2. **Put each snippet in the right section** of `~/.claude/settings.json`: the hook ideas (1 to 3) go inside `"hooks": { }`, and the permission rules in ideas 4 and 5 go inside `"permissions": { }` (idea 4 puts them in a project's own file instead). If you already have a `"Stop"` or `"Notification"` list from Chapter 2, change that list instead of adding a second one.
3. **Check for typos** with `python3 -m json.tool ~/.claude/settings.json`. No error means it's fine.
4. **To undo**, delete the lines you added, or copy your backup back.

## 1. Different sounds for "done" and "needs you"

Give the two events different sounds so you know, without looking, whether Claude finished or is waiting on you.

**Did Chapter 2, Part A? You already have this.** To pick other sounds, change `Glass.aiff` or `Sosumi.aiff` in those hooks. Starting from nothing, put this in your `hooks` section:

```json
"Stop": [
  { "matcher": "", "hooks": [ { "type": "command", "command": "afplay /System/Library/Sounds/Glass.aiff" } ] }
],
"Notification": [
  { "matcher": "permission_prompt", "hooks": [ { "type": "command", "command": "afplay /System/Library/Sounds/Sosumi.aiff" } ] }
]
```

`permission_prompt` matters. With an empty `matcher`, `Notification` also fires about a minute after every finished reply, so you'd hear "needs you" when Claude is only done.

Run `ls /System/Library/Sounds` to see every sound you can pick.

## 2. A pop-up banner, not just a sound

Useful when your volume is off. Chapter 2, Part A already includes a banner; this is the banner on its own. It uses `osascript`, a built-in Mac command that can show notifications:

```json
"Notification": [
  {
    "matcher": "permission_prompt",
    "hooks": [
      { "type": "command", "command": "osascript -e 'display notification \"Claude Code needs your attention\" with title \"Claude Code\"'" }
    ]
  }
]
```

The first time, macOS may ask whether Terminal (or Script Editor) may send notifications. Click **Allow**.

## 3. Have your Mac say it out loud

`say` is a built-in Mac command that reads text aloud:

```json
"Stop": [
  { "matcher": "", "hooks": [ { "type": "command", "command": "say 'Claude is done'" } ] }
]
```

Try it in Terminal first: `say 'Claude is done'`.

## 4. Powerful permissions in one project only

Instead of giving Claude broad access everywhere, give it only inside one folder. In that project, make `.claude/settings.local.json`:

```bash
mkdir -p .claude
touch .claude/settings.local.json
open -e .claude/settings.local.json
```

Put the permissions from [Chapter 1](../01-claude-code-permissions/README.md) in that file instead of `~/.claude/settings.json`. They now apply only when you run `claude` in that folder, and the file isn't shared if you upload the project to GitHub.

## 5. A personal "never do this" list

Deny rules always win over allow rules, so a short deny list is a good backstop. It isn't complete: a different command or tool can sometimes do the same thing another way.

```json
"permissions": {
  "deny": [
    "Read(.env)",
    "Read(.env.*)",
    "Read(~/.ssh/**)",
    "Bash(rm -rf *)",
    "Bash(git push --force *)"
  ]
}
```

| Rule | Protects you from |
|------|-------------------|
| `Read(.env)`, `Read(.env.*)` | Claude reading files that usually hold passwords and API keys, in your project folder or any folder inside it |
| `Read(~/.ssh/**)` | Claude reading the keys to your GitHub and servers |
| `Bash(rm -rf *)` | Permanent folder deletion |
| `Bash(git push --force *)` | Overwriting work on GitHub that can't easily be recovered |

## 6. Share your setup as a plugin

A Claude Code **plugin** packages hooks, skills and other things so people can install them in one step. A **marketplace** is the list that tells Claude Code where to find plugins. This repo is one, with two plugins you can read as examples:

| Plugin | What it adds | Files |
|--------|--------------|-------|
| `reply-sound` | The sounds from Chapter 2, Part A (Mac only) | [plugins/reply-sound](../plugins/reply-sound/README.md) |
| `build-and-test` | The skill from Chapter 4 | [plugins/build-and-test](../plugins/build-and-test/README.md) |

```bash
claude plugin marketplace add Yeezyy747/ai-guide
claude plugin install build-and-test@aa-ai-guide
```

To make your own, start with Anthropic's [marketplace guide](https://code.claude.com/docs/en/plugins/create-marketplace), and check your files with `claude plugin validate .`

Your own marketplace needs no approval. Anthropic's directory is separate: you submit at [claude.ai/directory/manage](https://claude.ai/directory/manage), it needs a paid plan, and unless your organization is verified it refuses plugins that contain hooks ([publishing docs](https://code.claude.com/docs/en/plugins/publish)). Its security scan also looks for plugins that change Claude's permission settings, so keep permissions out of plugins.

---

Have an idea that should be in this chapter? See [CONTRIBUTING.md](../CONTRIBUTING.md).

Sources: [Claude Code hooks guide](https://code.claude.com/docs/en/hooks-guide), [permissions docs](https://code.claude.com/docs/en/permissions)
