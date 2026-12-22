---
name: agent-build-test-loop
description: Use when asked to run the agent loop. Split a big task among helpers, then build and test until it works.
---

# Agent build-and-test loop

1. If the goal or what "working" means is unclear, ask once. Write down 1-5 pass/fail checks.
2. Show a short plan and wait for a yes.
3. Split: at most 3 helpers (subagents), only for parts that do not depend on each other.
4. Build and combine.
5. Test: a fresh helper tries the result against the checks, without fixing anything.
6. Fix what failed and test again. Stop after 3 rounds, or if the same failure repeats.
7. Report what passed, what failed and what you need to do.

Always ask before sending, posting, buying, deleting, signing in, accepting terms or changing settings.
