# Glossary

Every technical word used in this guide, in plain English. If a word confuses you anywhere in the guide, look here.

## Your computer

- **Terminal:** the Mac app where you type commands instead of clicking. Open it with `Cmd + Space`, type `Terminal`, press `Return`.
- **Command:** a line of text you type into Terminal and run by pressing `Return`. In this guide, commands are in grey boxes like `ls`. Most boxes have a copy button in the top-right corner on GitHub.
- **Home folder (`~`):** your personal folder on the Mac (the one with your Desktop, Documents and Downloads inside). `~` is shorthand for it, so `~/Downloads` means "the Downloads folder in my home folder".
- **Folder / directory:** the same thing. Programmers often say directory.
- **Path:** the address of a file, made of folder names joined by `/`. Example: `~/.claude/settings.json` means "the file `settings.json`, inside the folder `.claude`, inside my home folder".
- **Hidden file or folder:** a name that starts with a dot, like `.claude`. Finder hides these by default. Press `Cmd + Shift + .` in Finder to show or hide them.

## JSON (the settings file format)

- **JSON:** a simple text format for settings. It's made of keys and values inside curly braces `{ }`.
- **Key and value:** a pair like `"defaultMode": "default"`. The key is the name (left of the colon); the value is what it's set to (right of the colon).
- **Object:** a group of key-value pairs inside `{ }`.
- **Array (list):** several values inside square brackets `[ ]`, separated by commas: `["one", "two"]`.
- **Commas:** go *between* items, never after the last one. A missing or extra comma is the most common reason a settings file breaks.
- **Straight vs curly quotes:** JSON only accepts straight quotes `"`. Some text editors turn them into curly quotes `“ ”` as you type, which breaks the file. Chapter 1 shows how to avoid this.

## Claude Code

- **Claude Code:** Anthropic's AI assistant that runs in Terminal. It can read and edit files, run commands and use tools for you.
- **settings.json:** the file where Claude Code keeps your preferences. Your personal one is at `~/.claude/settings.json`.
- **Permission:** whether Claude may take an action, like running a command or clicking on screen.
- **Permission prompt:** the "Allow this?" question Claude Code shows before an action.
- **Permission rule:** a line in settings.json that answers that question in advance. Rules go in one of three lists:
  - **allow:** do it without asking
  - **ask:** always ask me first
  - **deny:** never do it
- **Permission mode:** Claude Code's overall attitude to asking. Set with the `defaultMode` key. `bypassPermissions` skips almost every prompt and is only meant for isolated setups.
- **Auto mode:** the permission mode where Claude Code mostly doesn't ask you; a classifier checks actions instead.
- **Manual mode:** the permission mode where Claude Code asks you. In settings it's called `default`.
- **Classifier:** a second AI that looks at an action before it runs and blocks it if it seems unsafe.
- **Sandbox:** limits your computer puts around a program, here around the Terminal commands Claude runs.
- **Container / virtual machine:** a sealed-off pretend computer inside your real one, which you can delete without harming anything.
- **Plugin:** a bundle of hooks, skills or tools that installs in one step.
- **Marketplace:** a list that tells Claude Code where to find plugins.
- **AGENTS.md / CLAUDE.md:** plain text files of instructions an AI coding tool reads before it starts.
- **Codex:** OpenAI's AI coding tool.
- **Symlink:** a signpost file that points to another file or folder.
- **MCP (Model Context Protocol):** a standard way to plug extra tools into an AI. **An MCP server** is the add-on; **an MCP tool** is one action it offers (for example "click" or "type"). Tool names look like `mcp__<server>__<tool>`.
- **Hook:** a command Claude Code runs automatically at a certain moment.
- **Event:** the moment that triggers a hook. `Stop` means "Claude finished replying"; `Notification` means "Claude needs you".
- **Skill:** a saved set of instructions Claude Code can reuse, kept in a `SKILL.md` file (Chapter 4).
- **Goal:** what you type after `/goal` to tell Claude Code when it's allowed to stop (Chapter 4).
- **Remote Control:** a Claude Code feature that lets you see and steer a session on your Mac from the Claude app or website.
- **Subagent (helper):** a separate copy of Claude that Claude Code starts to handle one part of a bigger task.
- **Slash command:** a command you type inside Claude Code that starts with `/`, like `/permissions` or `/hooks`.
- **Prompt injection:** hidden instructions in a web page, file or email that try to trick an AI into doing something you didn't ask. It's the main reason to be careful with broad permissions.

## Sound

- **afplay:** a command built into every Mac that plays a sound file. `afplay /System/Library/Sounds/Glass.aiff` plays the "Glass" sound.
- **.aiff:** an audio file format Macs use for their built-in sounds.

## Chrome extensions

- **Chrome extension:** a small add-on that changes how Chrome or a website behaves.
- **Developer mode:** a switch on `chrome://extensions` that lets you install an extension from a folder on your computer instead of the Chrome Web Store.
- **Load unpacked:** the button (shown in Developer mode) that installs an extension from a folder.
- **manifest.json:** the extension's ID card. It tells Chrome the extension's name, version, which websites it works on and what it's allowed to do.
- **Content script:** a JavaScript file the extension runs inside a web page (here, claude.ai) so it can watch what happens on the page.
- **Service worker / background script:** a JavaScript file that runs in the background, separate from any page.
- **Side panel:** a column that opens beside the web page in Chrome.
- **Chrome profile:** a separate set of logins, history and extensions inside Chrome.
- **Manifest V3:** the current format for Chrome extensions. Older formats no longer load in Chrome.
- **Offscreen document:** a hidden page an extension uses for things a service worker can't do, like playing sound.
- **Tab group:** Chrome's coloured bundle of tabs. The extension in Chapter 2 moves a tab into an orange group when Claude needs you.
- **JavaScript:** the programming language websites and Chrome extensions are written in.

## Your Mac's privacy settings

- **Accessibility access:** a permission in System Settings → Privacy & Security that lets an app read and control other apps' windows. The Mac app watcher in Chapter 2 needs it. macOS 27 gives it a new name and place.
- **Push notification:** an alert that an app sends to your phone, even when you're not using the app.
- **Notifications:** the banners in the top-right of your screen. Each app needs its own switch in System Settings → Notifications.

## Testing

- **Automated test:** a small program that checks other code still works, so mistakes are caught before you see them. See [TESTING.md](TESTING.md).
- **Node.js and npm:** Node.js runs JavaScript outside the browser; npm comes with it and installs the tools the tests need.

## GitHub

- **GitHub:** a website for storing and sharing code.
- **Repository (repo):** one project on GitHub, with all its files and history. This guide is a repo.
- **README:** the page GitHub shows first when you open a repo or folder.
- **Markdown (.md):** the simple formatting language README files are written in (`#` for headings, `**bold**`, and so on).
- **Clone:** download a full copy of a repo with its history, using the `git clone` command.
- **Download ZIP:** download the files only, from the green **Code** button. Easiest for beginners.
- **Commit:** a saved snapshot of changes, with a short message describing them.
- **Star:** a bookmark/like on a repo. **Fork:** someone's own copy of your repo. **Watcher:** someone following the repo's updates.
- **GitHub Actions:** GitHub's built-in robot that runs tasks for you on a schedule or after a change.
- **Workflow:** a file in `.github/workflows/` telling GitHub Actions what to do and when.
- **Cron schedule:** a short code that sets when something repeats, like `17 6 * * *` (every day at 6:17 AM UTC).
- **Secret:** a password-like value saved in a repo's settings so workflows can use it without anyone seeing it.
- **Personal access token:** a password that lets a program use your GitHub account with limited permissions. Treat it exactly like a password.
- **API:** a way for programs to ask a website for data. The analytics workflow uses GitHub's API to get your view counts.
