# Chapter 2: A sound when Claude finishes

When you hand Claude a long task, you switch tabs and forget to come back. This chapter adds a chime in two places:

- **Part A, Claude Code (terminal):** a sound when Claude finishes a reply or needs your input.
- **Part B, claude.ai in Chrome:** a small Chrome extension that plays a sound when a reply finishes in any claude.ai tab, even in the background.

## Part A: Claude Code hooks

A **hook** is a shell command Claude Code runs by itself at a set moment. Two moments matter here:

- `Stop`: Claude finished responding
- `Notification`: Claude needs you (for example, a permission prompt)

1. Open `~/.claude/settings.json`.
2. Add this `hooks` block (if you already have a `hooks` key, add `Stop` and `Notification` inside it instead of replacing it):

   ```json
   PASTE_FROM_REAL_FILE
   ```

   `afplay` is the Mac's built-in audio player, and `Glass.aiff` is one of the sounds in `/System/Library/Sounds/`. Swap in `Ping.aiff`, `Hero.aiff` or `Submarine.aiff` if you like.
3. Type `/hooks` in Claude Code to confirm both hooks are listed.
4. Ask Claude anything and switch away. You'll hear the chime when it's done.

The real file is [claude-code-hooks.json](claude-code-hooks.json).

## Part B: the Chrome extension

The extension's code is in [chrome-extension/](chrome-extension/).

1. Download this repo (green **Code** button, then **Download ZIP**) and unzip it.
2. In Chrome, go to `chrome://extensions`.
3. Turn on **Developer mode** (top right).
4. Click **Load unpacked** and pick the `02-reply-sound/chrome-extension` folder.
5. Pin it from the puzzle-piece menu so you can see it in your toolbar.
6. Open claude.ai, send a message, and switch tabs. You'll hear the sound when the reply finishes.

### How it works

<!-- AA: fill from the real extension files -->

## Undo

- Part A: remove the `Stop` and `Notification` entries from `settings.json`.
- Part B: click **Remove** on the extension in `chrome://extensions`.

Source: [Claude Code hooks guide](https://code.claude.com/docs/en/hooks-guide).
