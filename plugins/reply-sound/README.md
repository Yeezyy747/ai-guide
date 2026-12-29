# reply-sound

Plays a sound and shows a banner when Claude Code finishes a reply or needs your permission. Mac only, because it uses `afplay` and `osascript`.

It runs two shell commands, listed in [hooks/hooks.json](hooks/hooks.json). It sends nothing anywhere and changes no settings or permissions.

To install it, type this inside Claude Code:

```
/plugin install reply-sound --marketplace Yeezyy747/ai-guide
```

The full guide is [Chapter 2](../../02-reply-sound/README.md).
