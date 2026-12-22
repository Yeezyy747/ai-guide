# Chapter 4: A build-and-test agent loop

A **skill** is a saved set of instructions Claude can reuse. This one has Claude split a task among helpers, then has a fresh helper test the result, for up to 3 rounds.

## Set it up

1. Download [SKILL.md](SKILL.md).
2. In Claude Code:

```bash
mkdir -p ~/.claude/skills/agent-build-test-loop
cp ~/Downloads/SKILL.md ~/.claude/skills/agent-build-test-loop/
```

3. Restart Claude Code and type: `run the agent loop on <your task>`

Helpers use more of your plan's usage limit than a normal chat.

## Example

We used it to test Chapter 2's Chrome extension on a mock page. All 5 checks passed, and the tester still found bugs (a chime right after answering a prompt, hidden buttons counting as prompts). They were fixed and the checks re-run.
