# Chapter 6: One instructions file and one skill for every AI

**Time:** about 10 minutes · **Level:** beginner · **Works on:** macOS

**Last checked:** December 2026, against the Claude Code and Codex docs. The steps were run on Linux, not a Mac. There, Codex 0.180.0 loaded the instructions file and listed the skill. **Asking Codex or Claude Code to use the skill has not been tested.**

New to any word here? Check the [Glossary](../GLOSSARY.md).

## What you'll build, and why

Claude Code is one AI coding tool. OpenAI's **Codex** is another. If you use more than one, you don't want to write your instructions twice. This chapter gives both the same two things:

- **One instructions file** (`AGENTS.md`): the notes an AI reads before it starts, like "explain things simply" or "run the tests before you finish".
- **One skill** (a saved set of steps the AI can reuse, kept in a file called `SKILL.md`).

| | Claude Code | Codex |
|---|---|---|
| Instructions file | `CLAUDE.md`, or `AGENTS.md` when there's no `CLAUDE.md` | `AGENTS.md` |
| Project skills folder | `.claude/skills/` | `.agents/skills/` |

**Is this built in now?** Partly. Claude Code reads `AGENTS.md` by itself, so Step 1 is often all you need for instructions. It doesn't look in `.agents/`, so sharing a skill still takes the link in Step 4. If you're moving to Claude Code for good, `/import codex` copies your Codex setup over instead. That's a one-time copy, so later changes don't carry across.

## Before you start

- A project folder. For practice: `mkdir ~/one-setup-practice && cd ~/one-setup-practice`

## Step 1: Write the shared instructions

```bash
printf '%s\n' '# Instructions for AI tools' '- Explain technical words the first time you use them.' '- Ask before deleting anything.' > AGENTS.md
```

This makes a file called `AGENTS.md` with three lines. Change them to whatever you like.

## Step 2: Mind the trap

Claude Code (version 2.1.277 or newer) reads `AGENTS.md` **only if** there's no `CLAUDE.md` or `CLAUDE.local.md` in that folder or the folders above it. (Your personal `~/.claude/CLAUDE.md` doesn't count.) If you have both, add this line to your `CLAUDE.md` so it reads both:

```
@AGENTS.md
```

No `CLAUDE.md`? Skip this step. To see which files Claude Code loaded, type `/memory` inside it.

## Step 3: Make one skill

```bash
mkdir -p .agents/skills/explain-simply
printf '%s\n' '---' 'name: explain-simply' 'description: Use when asked to explain something simply.' '---' '' 'Explain it in short sentences. Define every technical word. End with one question to check understanding.' > .agents/skills/explain-simply/SKILL.md
```

The part between the `---` lines is the skill's label. Codex needs both `name` and `description`.

## Step 4: Let Claude Code see it too

```bash
mkdir -p .claude/skills
ln -s ../../.agents/skills/explain-simply .claude/skills/explain-simply
```

`ln -s` makes a **symlink**: a signpost that points at the real folder. There's still only one copy of the skill, so you only edit it once.

## Check it worked

```bash
cat .claude/skills/explain-simply/SKILL.md
```

You should see your skill. Then start `claude` (or `codex`) in this folder and ask: `Explain simply what a symlink is.`

## Common problems

| What you see | Why | Fix |
|--------------|-----|-----|
| `No such file or directory` from `cat` | The link points to the wrong place | Delete `.claude/skills/explain-simply` with `rm` and run Step 4 again from the project folder |
| Claude ignores `AGENTS.md` | A `CLAUDE.md` or `CLAUDE.local.md` exists here or higher up | Add the `@AGENTS.md` line |
| The skill doesn't show up in Claude Code | It hasn't noticed the new folder yet | Type `/reload-skills`, or exit and start again |
| Codex doesn't use the skill on its own | Newer Codex versions list skills by name only | Type `$` in Codex and pick the skill, or give it a name that says what it does |

## Undo

```bash
cd ~ && rm -r ~/one-setup-practice
```

This deletes the practice folder and everything in it, so only run it on the practice folder.

Other AI tools may use `AGENTS.md` too. I haven't checked them, so read their docs.

Sources: [Claude Code memory](https://code.claude.com/docs/en/memory), [Claude Code skills](https://code.claude.com/docs/en/skills), [Codex skills](https://learn.chatgpt.com/docs/build-skills)
