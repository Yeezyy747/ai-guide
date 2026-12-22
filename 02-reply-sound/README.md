# Chapter 2: A sound when Claude finishes

**Time:** about 15 minutes · **Level:** beginner · **Works on:** macOS + Google Chrome

New to any word here? Check the [Glossary](../GLOSSARY.md).

## What you'll build, and why

You give Claude a long task, switch to another tab, and forget to come back. This chapter adds a chime so you know the moment Claude is done:

- **Part A, Claude Code (Terminal):** a sound when Claude finishes a reply or needs your input. Takes 5 minutes.
- **Part B, claude.ai in Chrome:** a small Chrome extension that plays a sound when a reply finishes in any claude.ai tab, even one in the background.

You can do just one part. They don't depend on each other.

## Before you start

- **A Mac.** The sound command, `afplay`, comes with macOS.
- **For Part A:** Claude Code installed. Check with `claude --version` in Terminal.
- **For Part B:** Google Chrome.
- **Sound on.** Turn up the volume and make sure Focus / Do Not Disturb isn't muting alerts.

---

## Part A: Claude Code hooks

A **hook** is a command Claude Code runs automatically at a certain moment, called an **event**. We'll use two events:

| Event | When it fires |
|-------|---------------|
| `Stop` | Claude has finished replying |
| `Notification` | Claude needs you, for example to approve an action |

The command we'll run is `afplay`, the Mac's built-in sound player.

### Step A1: Test the sound by itself

Before touching any settings, make sure the sound plays. In Terminal:

```bash
afplay /System/Library/Sounds/Glass.aiff
```

You should hear a short "glass" chime. To see every built-in sound you can choose from:

```bash
ls /System/Library/Sounds
```

`ls` means "list the files in this folder". Swap `Glass.aiff` for any name in that list, like `Ping.aiff` or `Hero.aiff`.

<!-- SCREENSHOT 2-1: Terminal showing the ls list of sounds. Save as images/2-1-sounds.png -->

### Step A2: Back up and open your settings file

Same as Chapter 1. Skip the backup if you already made one.

```bash
mkdir -p ~/.claude
[ -f ~/.claude/settings.json ] && cp ~/.claude/settings.json ~/.claude/settings.backup.json
touch ~/.claude/settings.json
open -e ~/.claude/settings.json
```

In TextEdit, turn off **Edit → Substitutions → Smart Quotes**.

### Step A3: Add the hooks

My real hooks setup is in [claude-code-hooks.json](claude-code-hooks.json):

```json
PASTE_FROM_REAL_FILE
```

**If your settings file is empty,** paste this whole block:

```json
{
  "hooks": {
    "Stop": [
      {
        "matcher": "",
        "hooks": [
          { "type": "command", "command": "afplay /System/Library/Sounds/Glass.aiff" }
        ]
      }
    ],
    "Notification": [
      {
        "matcher": "",
        "hooks": [
          { "type": "command", "command": "afplay /System/Library/Sounds/Glass.aiff" }
        ]
      }
    ]
  }
}
```

**If you did Chapter 1 and already have a `permissions` section,** put `hooks` next to it, separated by a comma. The whole file then looks like this:

```json
{
  "permissions": {
    "allow": ["mcp__computer-use__*"],
    "deny": ["Read(~/.ssh/**)"]
  },
  "hooks": {
    "Stop": [
      { "matcher": "", "hooks": [ { "type": "command", "command": "afplay /System/Library/Sounds/Glass.aiff" } ] }
    ],
    "Notification": [
      { "matcher": "", "hooks": [ { "type": "command", "command": "afplay /System/Library/Sounds/Glass.aiff" } ] }
    ]
  }
}
```

### What every line means

| Line | Plain English |
|------|---------------|
| `"hooks": {` | Opens the section where all your hooks live. There's only ever one `hooks` section. |
| `"Stop": [` | Hooks to run when Claude finishes replying. The name is case-sensitive: `Stop`, not `stop`. |
| `"matcher": ""` | Which situations this hook applies to. Empty means "all of them". |
| `"hooks": [ ... ]` | The list of commands to run for this event (here, just one). |
| `"type": "command"` | This hook runs a Terminal command. |
| `"command": "afplay /System/Library/Sounds/Glass.aiff"` | The command itself: play the Glass sound. |
| `"Notification": [` | Same again, for when Claude needs you. You can give it a different sound so you can tell the two apart. |

Save with `Cmd + S`, then check for typos:

```bash
python3 -m json.tool ~/.claude/settings.json
```

### Step A4: Check it worked

1. Start Claude Code: `claude`
2. Type `/hooks` and press `Return`. You should see your `Stop` and `Notification` hooks listed.
3. Ask Claude anything, like `What's 2 + 2?`, and switch to another window. You'll hear the chime when it answers.

<!-- SCREENSHOT 2-2: The /hooks screen listing Stop and Notification. Save as images/2-2-hooks.png -->

### Part A problems

| What you see | Why | Fix |
|--------------|-----|-----|
| No sound, but Step A1 worked | Claude Code wasn't restarted, or `hooks` is inside another section | `/exit`, run `claude` again; make sure `"hooks"` sits directly inside the outer `{ }` |
| `/hooks` shows nothing | Typo in the event name or invalid JSON | Check spelling (`Stop`, `Notification`) and run the `json.tool` check |
| Sound plays twice | You added the hook in two settings files | Remove it from `<project>/.claude/settings.json` or `settings.local.json` |

---

## Part B: The Chrome extension for claude.ai

The extension's files are in [chrome-extension/](chrome-extension/).

### What each file does

<!-- AA: one row per real file once chrome-extension/ is filled in -->

| File | What it does |
|------|--------------|
| `manifest.json` | The extension's ID card: its name, version, that it runs on claude.ai, and what it's allowed to do. |
| PASTE_FROM_REAL_FILE | |

### Step B1: Download the files

1. At the top of this repo, click the green **Code** button, then **Download ZIP**.
2. Open your Downloads folder and double-click the ZIP to unzip it.

<!-- SCREENSHOT 2-3: The green Code button menu with Download ZIP. Save as images/2-3-download-zip.png -->

### Step B2: Install it in Chrome

1. In Chrome's address bar, type `chrome://extensions` and press `Return`.
2. Turn on **Developer mode** (switch in the top-right corner).
3. Click **Load unpacked**.
4. Pick the folder `ai-guide-main/02-reply-sound/chrome-extension` (the one with `manifest.json` directly inside it) and click **Select**.
5. Click the puzzle-piece icon in Chrome's toolbar and pin the extension so you can see it.

<!-- SCREENSHOT 2-4: chrome://extensions with Developer mode on and the extension loaded. Save as images/2-4-loaded.png -->

### Step B3: Check it worked

1. Open [claude.ai](https://claude.ai) and send a message.
2. Click anywhere on the page once (Chrome often blocks sound on a page you haven't interacted with yet).
3. Switch to another tab while Claude replies. You'll hear the sound when it finishes.

### Part B problems

| What you see | Why | Fix |
|--------------|-----|-----|
| "Manifest file is missing or unreadable" | You picked the wrong folder | Pick the folder that has `manifest.json` directly inside it |
| No sound | Chrome blocked audio before you interacted with the page, or the tab is muted | Click the page once; right-click the tab and choose **Unmute site** |
| Stopped working after claude.ai changed | The extension looks for parts of the page that may have moved | Check this repo for an update |

---

## Undo

- **Part A:** remove the `"hooks"` section from `~/.claude/settings.json` (or restore your backup with `cp ~/.claude/settings.backup.json ~/.claude/settings.json`), then restart Claude Code.
- **Part B:** on `chrome://extensions`, click **Remove** on the extension.

Source: [Claude Code hooks guide](https://code.claude.com/docs/en/hooks-guide)
