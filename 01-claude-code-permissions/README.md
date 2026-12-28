# Chapter 1: Expanding Claude Code's permissions

**Time:** about 15 minutes · **Level:** beginner · **Works on:** macOS

New to any word here? Check the [Glossary](../GLOSSARY.md).

> **Read [SAFETY.md](../SAFETY.md) before you start.** This chapter lets Claude act without asking you each time. You'll also learn how to limit that power.

## What you'll build, and why

Out of the box, Claude Code stops and asks "Allow this?" before it runs a command, edits a file, or uses a tool that types and clicks on your screen. That's safe, but on a long task you end up clicking "Allow" over and over.

By the end of this chapter you'll have:

1. A `settings.json` file that pre-approves the tools you trust, so Claude can run them without asking each time.
2. Rules that block the things you never want Claude to do, even by accident.
3. A tested way to undo everything in under a minute.

## How it works (two-minute version)

Claude Code reads a settings file every time it starts. Inside, a `permissions` section holds three lists:

| List | Meaning | Example |
|------|---------|---------|
| `allow` | do it without asking | `"mcp__my-server__*"` |
| `ask` | always ask me first | `"Bash(git push *)"` |
| `deny` | never do it | `"Read(~/.ssh/**)"` |

Claude Code checks the lists in the order **deny → ask → allow**, and the first match wins. That means a `deny` rule always beats an `allow` rule, so you can open things up while keeping a few hard limits.

Which file you put the rules in decides where they apply:

| File | Applies to |
|------|-----------|
| `~/.claude/settings.json` | every project on your computer |
| `<project>/.claude/settings.json` | one project, and shared with anyone who downloads that project |
| `<project>/.claude/settings.local.json` | one project, only on your computer |

This chapter uses the first one, your personal settings file.

## Before you start

You need:

- **A Mac.**
- **Claude Code installed and signed in.** Check by opening Terminal and running:

  ```bash
  claude --version
  ```

  If you see a version number, you're set. If you see `command not found`, install it first from the [official setup page](https://code.claude.com/docs/en/setup).

## Step 1: Back up your current settings

If you already have a settings file, save a copy so you can always go back.

```bash
mkdir -p ~/.claude
[ -f ~/.claude/settings.json ] && cp ~/.claude/settings.json ~/.claude/settings.backup.json
```

What these lines do:

- `mkdir -p ~/.claude` makes the hidden `.claude` folder in your home folder. `-p` means "don't complain if it already exists".
- The second line means "if `settings.json` exists, copy it to `settings.backup.json`". If you have no settings file yet, it does nothing.

<!-- SCREENSHOT 1-1: Terminal after running the two backup commands. Save as images/1-1-backup.png -->

## Step 2: Open the settings file

```bash
touch ~/.claude/settings.json
open -e ~/.claude/settings.json
```

- `touch` creates the file if it doesn't exist (and changes nothing if it does).
- `open -e` opens it in TextEdit.

**Turn off smart quotes before you type anything.** In TextEdit's menu bar choose **Edit → Substitutions** and untick **Smart Quotes**. Otherwise TextEdit may change `"` into `“ ”`, which breaks the file.

<!-- SCREENSHOT 1-2: TextEdit's Edit > Substitutions menu with Smart Quotes unticked. Save as images/1-2-smart-quotes.png -->

## Step 3: Find the name of your typing-and-clicking tool

Permission rules for add-on tools use the tool's exact name. Start Claude Code in Terminal:

```bash
claude
```

Then type this inside Claude Code and press `Return`:

```
/mcp
```

This lists your connected MCP servers (add-ons). Note the name of the one that types and clicks. Tool names follow the pattern `mcp__<server>__<tool>`, so a server called `computer-use` has tools like `mcp__computer-use__click`.

Type `/exit` to leave Claude Code.

<!-- SCREENSHOT 1-3: The /mcp list inside Claude Code, with the typing/clicking server visible. Save as images/1-3-mcp-list.png -->

> **Using the built-in `computer-use` server?** A permission rule doesn't remove all its prompts. Claude Code still asks you to approve each app once per session, and it limits what Claude can do in some apps: browsers are view-only, and Terminal and code editors are click-only. You also need macOS 14 or newer, and you turn the server on in `/mcp` first. See Anthropic's [computer use docs](https://code.claude.com/docs/en/computer-use).

## Step 4: Add the permissions

### A starter version you can copy

If your file is empty, paste this whole block in. Replace `computer-use` with your server's name from Step 3.

```json
{
  "permissions": {
    "allow": [
      "mcp__computer-use__*"
    ],
    "ask": [
      "Bash(git push *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(~/.ssh/**)",
      "Bash(rm -rf *)"
    ]
  }
}
```

If your file already has content, add only the `"permissions": { ... }` part inside the outer braces, with a comma between it and whatever is already there.

### What every line means

| Line | Plain English |
|------|---------------|
| `{` and the last `}` | The start and end of the whole settings file. Everything goes between them. |
| `"permissions": {` | Opens the permissions section. |
| `"allow": [` ... `],` | The list of things Claude may do without asking. The comma after `]` is there because another list follows. |
| `"mcp__computer-use__*"` | Every tool from the `computer-use` server (typing, clicking, screenshots). The `*` means "any tool name". |
| `"ask": [` ... `],` | Things Claude must always ask about, even if something else allows them. |
| `"Bash(git push *)"` | Running any `git push` command in Terminal (uploading code to GitHub). Worth checking every time. |
| `"deny": [` ... `]` | Things Claude may never do. No comma after `]` because it's the last list. |
| `"Read(./.env)"` | Never read a `.env` file in your project. These often hold passwords and API keys. |
| `"Read(~/.ssh/**)"` | Never read anything in your `.ssh` folder, which holds the keys to your servers and GitHub. `**` means "every file in every subfolder". |
| `"Bash(rm -rf *)"` | Never run `rm -rf`, the command that deletes folders permanently without asking. |

Save the file with `Cmd + S`.

## Step 5: Check the file has no typos

```bash
python3 -m json.tool ~/.claude/settings.json
```

- If the file is valid, Terminal prints it back neatly.
- If not, you'll see something like `Expecting ',' delimiter: line 5 column 7`. Go to that line and look for a missing comma or a curly quote.
- If macOS asks to install "command line developer tools", click **Install** and run the command again when it finishes.

<!-- SCREENSHOT 1-4: Terminal showing the file printed back without errors. Save as images/1-4-valid-json.png -->

## Step 6: Restart Claude Code and confirm

Claude Code usually notices changes to the settings file by itself, but restarting it makes sure. Type `/exit` if it's open, then start it again:

```bash
claude
```

Then type:

```
/permissions
```

You should see your allow, ask and deny rules listed.

<!-- SCREENSHOT 1-5: The /permissions screen showing the new rules. Save as images/1-5-permissions.png -->

## Step 7: Check it worked

Ask Claude to do a small task that uses the typing-and-clicking tool, for example:

```
Take a screenshot of my screen and tell me which apps are open.
```

It should go ahead without the "Allow?" prompt for the tool itself. With the built-in `computer-use` server, you may still be asked to approve an app; that's expected. Stay at the keyboard and watch the first few runs.

<!-- SCREENSHOT 1-6: Claude finishing the task with no permission prompt. Save as images/1-6-no-prompt.png -->

## Common problems

| What you see | Why | Fix |
|--------------|-----|-----|
| Claude still asks every time | Claude Code wasn't restarted, or the tool name doesn't match | Type `/exit`, run `claude` again; recheck the name with `/mcp` |
| `Expecting ',' delimiter` | Missing comma between items | Add a comma between the two items on the line it names |
| `Expecting property name enclosed in double quotes` | A comma after the last item, or curly quotes | Remove the last comma in that list; retype quotes with smart quotes off |
| A rule like `mcp__server__tool(something)` is ignored | Claude Code skips `mcp__` rules with brackets | Use the bare name, like `mcp__server__tool` or `mcp__server__*` |
| `"*"` in `allow` does nothing | Claude Code ignores a bare `*` allow on purpose | Name the server: `mcp__<server>__*` |
| The rule works in one project but not another | It's in that project's `.claude/settings.local.json` | Move it to `~/.claude/settings.json` if you want it everywhere |

## Scope it down

Give Claude only as much as the task needs:

- **Allow one tool, not the whole server:** `"mcp__computer-use__screenshot"` instead of `"mcp__computer-use__*"`.
- **Keep powerful rules in one project:** put them in `<project>/.claude/settings.local.json` instead of your personal file.
- **Lock yourself out of skip-everything mode:** add `"disableBypassPermissionsMode": "disable"` inside `"permissions"`.

## Undo

To go back to how things were before this chapter:

```bash
cp ~/.claude/settings.backup.json ~/.claude/settings.json
```

If you had no settings file before, delete the one you made:

```bash
rm ~/.claude/settings.json
```

Then restart Claude Code.

---

Next: [Chapter 2: A sound when Claude finishes](../02-reply-sound/)

Sources: [Claude Code permissions docs](https://code.claude.com/docs/en/permissions), [computer use docs](https://code.claude.com/docs/en/computer-use)
