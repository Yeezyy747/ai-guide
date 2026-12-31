# Chapter 4: A build-and-test agent loop

**Time:** about 5 minutes to set up · **Level:** beginner · **Works on:** macOS

A **skill** is a saved set of instructions Claude can reuse. This one has Claude split a task among helpers, then has a fresh helper test the result, for up to 3 rounds.

**Last checked:** December 2026, against Anthropic's docs. Not re-tested step by step.

New to any word here? Check the [Glossary](../GLOSSARY.md).

## What you'll build, and why

When you ask for something big in one go, Claude can call it done without checking. This skill makes it work like a small team:

1. It writes down 1 to 5 pass/fail checks, so "working" means something specific.
2. It shows you a plan and waits for your yes.
3. **Subagents** (helper copies of Claude, each with its own fresh memory) build the parts.
4. A new helper that didn't build anything tests the result against the checks.
5. It fixes what failed and tests again, at most 3 times, then tells you what passed and what didn't.

## What Claude Code now does by itself

Three built-in commands cover part of this. You type them inside Claude Code:

| Command | What it does | What this skill adds |
|---------|--------------|----------------------|
| `/goal` | You say what "finished" means, and Claude keeps going until it's met. After each reply a second, smaller AI reads the conversation and decides | That second AI only reads what Claude said. It runs nothing itself. This skill has a fresh helper try the result |
| `/verify` | Runs your app to check that a change works | It checks once. This skill also fixes and tests again, up to 3 times |
| `/batch` | Splits one very big change into 5 to 30 helpers, after you approve the plan | It's built for large code projects. This skill suits small tasks |

**Which one?** Start with `/goal` when you can say in one sentence how you'd know it's done. Use this skill when you want to see the checks and the plan before anything is built.

A `/goal` you could try:

```
/goal tip.html works as a tip calculator, and you have shown me three worked examples with the right answers, or stop after 5 turns
```

Always give it a limit, like "stop after 5 turns", so it can't run on and use up your plan. `/goal clear` stops it.

## Before you start

- Claude Code installed and signed in ([Chapter 0](../00-getting-started/README.md)).

## Set it up

1. Read the skill first: [SKILL.md](SKILL.md). It's short.
2. In Terminal (not inside Claude Code), download it straight into your skills folder:

```bash
mkdir -p ~/.claude/skills/agent-build-test-loop
curl -fsSL https://raw.githubusercontent.com/Yeezyy747/ai-guide/main/04-agent-loop/SKILL.md -o ~/.claude/skills/agent-build-test-loop/SKILL.md
```

3. Claude Code usually notices a new skill by itself. If it's open and the skill doesn't appear, type `/reload-skills`, or `/exit` and start `claude` again.

Or install it as a plugin instead (use one method, not both):

```bash
claude plugin marketplace add Yeezyy747/ai-guide
claude plugin install build-and-test@aa-ai-guide
```

Helpers use more of your plan's usage limit than a normal chat.

## Try it on a practice task

```bash
mkdir -p ~/claude-practice && cd ~/claude-practice && claude
```

Then type this inside Claude Code:

```
/agent-build-test-loop Make a one-page tip calculator in a file called tip.html: I type a bill and a tip percent, and it shows the tip and the total.
```

Typing `/` and the skill's name runs it straight away. You can also just write `run the agent loop on ...` and Claude should pick the skill by itself. With the plugin, the name is `/build-and-test:agent-build-test-loop`.

## Check it worked

- Type `/` inside Claude Code and start typing `agent`. The skill should appear in the menu.
- When you run it, Claude should list its checks and a plan, then **stop and wait for your yes** before building. If it starts building straight away, the skill didn't load.
- At the end you get a report of what passed and failed. Open the result to see it yourself: `open tip.html`.

## Common problems

| What you see | Why | Fix |
|--------------|-----|-----|
| The skill isn't in the `/` menu | Claude Code hasn't noticed it yet, or the file is in the wrong place | Run `ls ~/.claude/skills/agent-build-test-loop`; you should see `SKILL.md`. Then type `/reload-skills` inside Claude Code |
| `curl: (22) ... 404` | The download address was mistyped | Copy the command again from the grey box |
| It uses up your limit quickly | Each helper is a separate copy of Claude | Use it for bigger tasks, and plain requests for small ones |

## Undo

`rm -r ~/.claude/skills/agent-build-test-loop` removes the downloaded skill. For the plugin, run `claude plugin uninstall build-and-test@aa-ai-guide`.

## Example

We used it to test Chapter 2's Chrome extension on a mock page. All 5 checks passed, and the tester still found bugs (a chime right after answering a prompt, hidden buttons counting as prompts). They were fixed and the checks re-run.

Sources: [goal](https://code.claude.com/docs/en/goal), [skills](https://code.claude.com/docs/en/skills), [commands](https://code.claude.com/docs/en/commands)
