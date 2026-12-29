# Chapter 4: A build-and-test agent loop

A **skill** is a saved set of instructions Claude can reuse. This one has Claude split a task among helpers, then has a fresh helper test the result, for up to 3 rounds.

**Last checked:** December 2026, against Anthropic's docs. Not re-tested step by step.

## Set it up

1. Read the skill first: [SKILL.md](SKILL.md). It's short.
2. In Terminal (not inside Claude Code), download it straight into your skills folder:

```bash
mkdir -p ~/.claude/skills/agent-build-test-loop
curl -fsSL https://raw.githubusercontent.com/Yeezyy747/ai-guide/main/04-agent-loop/SKILL.md -o ~/.claude/skills/agent-build-test-loop/SKILL.md
```

3. Restart Claude Code and type: `run the agent loop on <your task>`

Or install it as a plugin instead (use one method, not both):

```bash
claude plugin marketplace add Yeezyy747/ai-guide
claude plugin install build-and-test@aa-ai-guide
```

To remove it: `rm -r ~/.claude/skills/agent-build-test-loop`, or `claude plugin uninstall build-and-test@aa-ai-guide`.

Helpers use more of your plan's usage limit than a normal chat.

## Example

We used it to test Chapter 2's Chrome extension on a mock page. All 5 checks passed, and the tester still found bugs (a chime right after answering a prompt, hidden buttons counting as prompts). They were fixed and the checks re-run.
