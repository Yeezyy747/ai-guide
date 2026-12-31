### (P.S. Windows version coming soon! pester me at ayan1arvind@gmail.com if you want it quicker lol or have any questions)

# Chapter 0: Getting started

**Time:** about 20 minutes · **Level:** total beginner · **Works on:** macOS

**Last checked:** December 2026, against Anthropic's docs for Claude Code 2.1.358.

Never opened Terminal before? Start here. By the end you'll know the handful of Terminal commands this guide uses, and you'll have Claude Code installed, signed in and answering you.

New to any word here? Check the [Glossary](../GLOSSARY.md).

> **Rather not use Terminal?** Anthropic's [desktop app](https://code.claude.com/docs/en/desktop-quickstart) runs Claude Code in a normal window. This guide uses Terminal, because that's where most of its setups live.

## Part 1: Terminal in 10 minutes

### Open Terminal

Press `Cmd + Space`, type `Terminal`, and press `Return`. A window with a blinking cursor opens. The text before the cursor is the **prompt**; it usually shows your Mac's name and the folder you're in.

<!-- SCREENSHOT 0-1: a fresh Terminal window. Save as images/0-1-terminal.png -->

### The seven commands you'll use

Type each one and press `Return` to try it.

| Command | What it does | Try it |
|---------|--------------|--------|
| `pwd` | **P**rint **w**orking **d**irectory: shows which folder you're in | `pwd` |
| `ls` | **L**i**s**t the files in the current folder | `ls` |
| `cd` | **C**hange **d**irectory: move into a folder | `cd Downloads` |
| `cd ~` | Go back to your home folder | `cd ~` |
| `open .` | Open the current folder in Finder (`.` means "here") | `open .` |
| `mkdir` | **M**a**k**e a new **dir**ectory (folder) | `mkdir test-folder` |
| `clear` | Clear the screen (nothing is deleted) | `clear` |

### Five habits that save time

1. **Paste with `Cmd + V`.** You don't need to retype commands from this guide.
2. **Press `Tab` to finish names.** Type `cd Dow` and press `Tab`; Terminal fills in `Downloads`.
3. **Press the up arrow** to bring back your last command.
4. **Press `Ctrl + C` to stop** something that's running or stuck.
5. **Read the last line** after a command. No message usually means it worked.

### Check yourself

Can you do these without looking? Go to your Downloads folder, list what's inside, then go back home.

<details>
<summary>Answer</summary>

```bash
cd ~/Downloads
ls
cd ~
```

</details>

## Part 2: Install Claude Code

### What you need

- macOS 13 (Ventura) or newer. Check under the Apple menu → **About This Mac**.
- A paid Claude plan (Pro or higher). The free plan doesn't include Claude Code.
- An internet connection.

### Install it

Paste this into Terminal and press `Return`:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

What this does, in plain words: `curl` downloads Anthropic's official install script from claude.ai, and `| bash` runs it. It shows no progress bar while downloading, so give it a minute.

**Prefer Homebrew?** If you already use [Homebrew](https://brew.sh) (a popular Mac app installer), you can run this instead:

```bash
brew install --cask claude-code
```

Homebrew installs don't update themselves; run `brew upgrade claude-code` now and then.

### Check it installed

Close Terminal, open a new window, and run:

```bash
claude --version
```

You should see a version number like `2.1.211 (Claude Code)`. For a fuller health check:

```bash
claude doctor
```

<!-- SCREENSHOT 0-2: claude --version printing a version number. Save as images/0-2-version.png -->

## Part 3: Your first session

### Sign in

1. Make a practice folder and move into it:

   ```bash
   mkdir ~/claude-practice
   cd ~/claude-practice
   ```

2. Start Claude Code:

   ```bash
   claude
   ```

3. The first time, it opens your browser so you can sign in with your Claude account. Approve it, then come back to Terminal.

<!-- SCREENSHOT 0-3: Claude Code's welcome screen in Terminal. Save as images/0-3-welcome.png -->

### Talk to it

Type a request in plain English and press `Return`:

```
Make a file called hello.txt that says "Hello from Claude Code"
```

Claude may ask permission before creating the file, or it may just make it. That depends on your **permission mode**, which [Chapter 1](../01-claude-code-permissions/README.md) explains. If you see an "Allow?" question (a **permission prompt**), approve it. Then leave Claude Code and check:

```
/exit
```

```bash
ls
cat hello.txt
```

`cat` prints a file's contents, so you should see your message.

### Commands inside Claude Code

These start with `/` and only work inside a Claude Code session:

| Command | What it does |
|---------|--------------|
| `/help` | Lists everything you can do |
| `/permissions` | Shows what Claude is allowed to do |
| `/hooks` | Shows your hooks (Chapter 2) |
| `/mcp` | Shows connected add-ons (MCP servers) |
| `/config` | Opens your settings, so you can change many of them without editing a file |
| `/doctor` | Checks your setup and offers to fix problems |
| `/powerup` | Short built-in lessons that show you what Claude Code can do |
| `/exit` | Leaves Claude Code |

## Common problems

| What you see | Why | Fix |
|--------------|-----|-----|
| `command not found: claude` right after installing | Terminal hasn't picked up the new install | Close Terminal completely, open a new window, try again |
| Still `command not found` in a new window | The install folder isn't on your PATH (the list of places Terminal looks for commands) | Follow Anthropic's [Fix your PATH](https://code.claude.com/docs/en/troubleshoot-install#command-not-found-claude-after-installation) steps |
| The sign-in page says your plan doesn't include Claude Code | You're on the free plan | Upgrade to Pro or higher |
| The install command shows an error | Network or permissions issue | Match the error on Anthropic's [troubleshooting page](https://code.claude.com/docs/en/troubleshoot-install#find-your-error) |

---

Next: [Chapter 1: Expanding Claude Code's permissions](../01-claude-code-permissions/README.md)

Sources: [Claude Code setup docs](https://code.claude.com/docs/en/setup), [commands](https://code.claude.com/docs/en/commands)
