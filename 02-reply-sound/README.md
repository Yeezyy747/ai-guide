# Chapter 2: A sound when Claude finishes

**Time:** about 15 minutes · **Level:** beginner · **Works on:** macOS + Google Chrome

**Last checked:** December 2026, against Anthropic's docs for Claude Code 2.1.358. The sounds themselves were not re-tested for this check.

New to any word here? Check the [Glossary](../GLOSSARY.md).

## What you'll build, and why

You give Claude a long task, switch to another tab, and forget to come back. This chapter adds a chime so you know the moment Claude is done:

- **Option 0, nothing to install:** turn on Claude Code's built-in bell. One setting, 2 minutes.
- **Part A, Claude Code (Terminal):** a sound when Claude finishes a reply or needs your input. Takes 5 minutes.
- **Part B, claude.ai in Chrome:** a small Chrome extension that plays a sound when a reply finishes in any claude.ai tab, even one in the background.

- **Part C, Claude Mac app (experimental):** a small watcher app.

The parts don't depend on each other. [TESTING.md](../TESTING.md) lists what has been tested for each part.

### How it fits together

```mermaid
flowchart LR
  A[Claude Code finishes or needs you] -->|Stop or Notification hook| B[afplay plays a sound<br>and a banner appears]
  C[Reply finishes on claude.ai] -->|content.js notices| D[background.js]
  D -->|offscreen page| E[Chime plays]
  D --> F[Banner, and an orange tab<br>if Claude needs permission]
```

## Option 0: the built-in bell (no install)

Claude Code can ring your Terminal's bell by itself. It does this when it finishes or waits for permission and you seem to be away.

1. Open your settings file:

   ```bash
   mkdir -p ~/.claude
   touch ~/.claude/settings.json
   open -e ~/.claude/settings.json
   ```

2. Add this line inside the outer `{ }` (with a comma if there are other settings). If the file is empty, paste all three lines:

   ```json
   {
     "preferredNotifChannel": "terminal_bell"
   }
   ```

3. Using Apple's Terminal app? It plays no bell until you tick **Audible bell** in **Terminal → Settings → Profiles → Advanced**.
4. Restart Claude Code.

On macOS 26 and earlier, Claude Code's `/terminal-setup` command (and its first-run setup question) can switch Apple Terminal's bell off again, so re-check step 3 if it goes quiet.

Want to choose the sound, hear it every time, and get a banner? Use Part A. Pick one of the two, or you may hear both. Source: [terminal setup docs](https://code.claude.com/docs/en/terminal-config).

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

### Step A2: Add the hooks

**Shortcut:** the [one-command installer](../README.md#try-it-in-1-minute) does this step for you. You can also install the same hooks as a Claude Code **plugin** (a ready-made add-on):

```bash
claude plugin marketplace add Yeezyy747/ai-guide
claude plugin install reply-sound@aa-ai-guide
```

Use one method only, or you may hear each sound twice. To edit the file yourself, keep reading.

Open `~/.claude/settings.json` (your Claude Code settings file). Back it up first:

```bash
mkdir -p ~/.claude
[ -f ~/.claude/settings.json ] && [ ! -f ~/.claude/settings.before-chapter-2.json ] && cp ~/.claude/settings.json ~/.claude/settings.before-chapter-2.json
touch ~/.claude/settings.json
open -e ~/.claude/settings.json
```

In TextEdit, turn off **Edit → Substitutions → Smart Quotes**. These are the hooks ([claude-code-hooks.json](claude-code-hooks.json)):

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "case \"$(ps -o args= -p $PPID) \" in *\" -p \"*|*\" --print \"*) exit 0;; esac; afplay /System/Library/Sounds/Glass.aiff; osascript -e 'display notification \"Finished. Waiting for your reply\" with title \"Claude Code\"'"
          }
        ]
      }
    ],
    "Notification": [
      {
        "matcher": "permission_prompt",
        "hooks": [
          {
            "type": "command",
            "command": "case \"$(ps -o args= -p $PPID) \" in *\" -p \"*|*\" --print \"*) exit 0;; esac; afplay /System/Library/Sounds/Sosumi.aiff; osascript -e 'display notification \"Needs your permission\" with title \"Claude Code\"'"
          }
        ]
      }
    ]
  }
}
```

If the file is empty, paste the whole block. If it already has settings, add only the `"hooks"` part inside the outer `{ }`, separated by a comma.

`Stop` plays **Glass** when a reply finishes. `Notification` with `permission_prompt` plays **Sosumi** when Claude needs your approval. Each also shows a Mac banner. The `case ... esac` part at the start keeps background runs (`claude -p`) silent, so scripts that call Claude many times don't chime over and over.

Claude Code runs each hook command in `sh`, the Mac's basic command runner, so the command line works exactly as if you typed it in Terminal.

Check for typos (no error means it's fine):

```bash
python3 -m json.tool ~/.claude/settings.json
```

### Step A3: Check it worked

Ask Claude Code anything. You should hear Glass and see a banner. Claude Code usually notices changes to the settings file by itself; if you hear nothing, type `/exit` and start `claude` again. Typing `/hooks` shows the hooks it loaded. No banner? Turn on **Script Editor** in System Settings → Notifications.

### Part A problems

| What you see | Why | Fix |
|--------------|-----|-----|
| No sound at all | Volume is low, or the hooks didn't load | Turn up the volume, run Step A1 again, then type `/hooks` to see if they're listed |
| `/hooks` shows nothing | A typo in `settings.json` | Run `python3 -m json.tool ~/.claude/settings.json` and fix the line it names |
| Sound but no banner | Notifications are off for Script Editor | System Settings → Notifications → **Script Editor** |
| Each sound plays twice | Hooks added by two methods (file, installer or plugin) | Keep one and remove the other |

---

## Part B: The Chrome extension for claude.ai

The extension's files are in [chrome-extension/](chrome-extension/README.md).

### What each file does

| File | What it does |
|------|--------------|
| `manifest.json` | The extension's ID card: name, version and what it's allowed to do. |
| `content.js` | Runs inside claude.ai tabs and works out whether Claude is replying, asking permission or idle. |
| `background.js` | Decides when to alert, shows the Mac banner and marks the tab orange. |
| `offscreen.html`, `offscreen.js` | Play the sounds. |
| `icon.png` | The picture on the banner. |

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

1. Click the extension's icon. You should hear two different sounds and see a test banner.
2. Refresh any open claude.ai tabs.
3. Send a message. About 10 seconds after the reply finishes you'll hear the two-note chime. A permission request plays three buzzy notes and moves the tab into an orange group.

No banner? Turn on **Google Chrome** in System Settings → Notifications. Each sound plays at most once every 30 seconds, across all tabs.

### Part B problems

| What you see | Why | Fix |
|--------------|-----|-----|
| "Manifest file is missing or unreadable" | You picked the wrong folder | Pick the folder that has `manifest.json` directly inside it |
| No sound | Volume is low, or the tab was open before you installed | Turn up the volume and refresh the tab |
| Stopped working after claude.ai changed | The extension looks for parts of the page that may have moved | Check this repo for an update |
| Red **Errors** button on the extension's card | Something went wrong inside the extension | Click **Errors**, copy the message into a [bug report](https://github.com/Yeezyy747/ai-guide/issues/new?template=bug_report.md), then click **Reload** (the circular arrow) |

---

## Part C: The Claude Mac app (experimental)

A small app watches the Claude window and plays Glass when a reply finishes, or Sosumi for a permission request. It switches on the Claude app's accessibility mode so it can read the window, and never clicks or types.

> **Caution:** it needs **Accessibility** access, which lets an app read and control other apps. Read [main.swift](mac-app-watcher/main.swift) first if you're unsure.

1. Install Apple's developer tools (needed to build the app): `xcode-select --install`
2. Download the ZIP as in Step B1, then run: `bash ~/Downloads/ai-guide-main/02-reply-sound/mac-app-watcher/build.sh`
3. Open **Claude Watcher** from the Applications folder in your home folder.
4. In System Settings → Privacy & Security → Accessibility, turn it on.

Limits: it only watches the chat on screen, doesn't start after a restart, and may need updating when the Claude app changes. It hasn't been fully tested yet; see [TESTING.md](../TESTING.md).

---

## Undo

- **Option 0:** delete the `preferredNotifChannel` line.
- **Part A, plugin:** run `claude plugin uninstall reply-sound@aa-ai-guide`.
- **Part A, installer:** run it again with `--uninstall`.
- **Part A, edited by hand:** remove the `"hooks"` section from `~/.claude/settings.json` (or restore your backup with `cp ~/.claude/settings.before-chapter-2.json ~/.claude/settings.json`), then restart Claude Code.
- **Part B:** on `chrome://extensions`, click **Remove** on the extension.
- **Part C:** quit `watcher` in Activity Monitor, delete "Claude Watcher" from the Applications folder in your home folder, and remove it from the Accessibility list.

Sources: [hooks guide](https://code.claude.com/docs/en/hooks-guide), [terminal setup](https://code.claude.com/docs/en/terminal-config)
