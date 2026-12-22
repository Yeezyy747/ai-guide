# Chapter 1: Expanding Claude Code's permissions

By default, Claude Code stops and asks before it runs a command, edits a file, or uses a tool like typing and clicking on your screen. That keeps you safe, and it also means you babysit every step. This chapter shows the settings change I made so Claude can type, click and run its tools on its own, and how to keep that power scoped.

> Read [SAFETY.md](../SAFETY.md) before you copy anything here.

## How it works in one minute

Claude Code reads a file called `settings.json`. Inside it, a `permissions` block holds three lists:

- `allow`: actions Claude may take without asking
- `ask`: actions Claude must always ask about
- `deny`: actions Claude may never take

Claude Code checks them in the order **deny, then ask, then allow**, and the first match wins. So a deny rule always beats an allow rule.

Where the file lives decides where the rules apply:

| File | Applies to |
|------|-----------|
| `~/.claude/settings.json` | every project on your computer |
| `.claude/settings.json` in a project | that project, shared with anyone who clones it |
| `.claude/settings.local.json` in a project | that project, only on your computer |

## Step by step

<!-- AA: real screenshots go in images/ and are linked below -->

1. **Open your settings file.** In Terminal: `open -e ~/.claude/settings.json` (create it if it doesn't exist).
2. **Add the permissions block.** My real, cleaned file is [settings.example.json](settings.example.json). The part that matters:

   ```json
   PASTE_FROM_REAL_FILE
   ```

3. **Restart Claude Code** so it loads the new rules.
4. **Check them:** type `/permissions` inside Claude Code to see every rule it loaded.
5. **Test it:** ask Claude to do a task that types or clicks. It should go ahead without the "Allow?" prompt.

## Scope it down

If you don't need everything, trade the broad rules for narrow ones:

```json
{
  "permissions": {
    "allow": ["mcp__<your-server>__*"],
    "ask":   ["Bash(git push *)"],
    "deny":  ["Read(./.env)", "Read(~/.ssh/**)", "Bash(rm -rf *)"]
  }
}
```

Replace `<your-server>` with the name of the tool server you trust. MCP tool names follow the pattern `mcp__<server>__<tool>`, and `mcp__<server>__*` covers all of one server's tools.

## Undo

Delete the rules you added from `settings.json`, save, and restart Claude Code.

Source: [Claude Code permissions docs](https://code.claude.com/docs/en/permissions).
