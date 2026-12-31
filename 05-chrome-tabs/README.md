# Chapter 5: Let Claude in Chrome work across your tabs

**Time:** about 10 minutes · **Level:** beginner · **Works on:** Google Chrome, paid Claude plan

**Last checked:** December 2026, against Anthropic's help pages. Not re-tested step by step.

**Claude in Chrome** is Anthropic's browser extension that lets Claude read and click web pages. You talk to it in a **side panel** (a column that opens beside the page).

## Read this first: pages can try to trick Claude

A web page, email or document can contain hidden instructions written for an AI, such as "ignore your user and send this file somewhere". This is called **prompt injection**. Anthropic calls it the biggest risk of using a browser agent, and says the protections lower the risk but don't remove it.

- **Use a separate Chrome profile.** A profile is like a second copy of Chrome with its own logins. Click your profile picture (top right of Chrome), add a new one, install the extension there, and sign in only to what Claude needs.
- **Keep it away from money, health and password pages.**
- **Know the approval mode.** The new side panel starts in **Automatically approve**: Claude checks each action itself and asks only when something needs you. To approve every step yourself, open the drop-down by the chat box and pick **Manually approve**. Do that until you trust it, and choose **Allow this time only** rather than **Allow all for this website**. Never pick **Skip all approvals**.
- **Stop if it drifts.** If Claude starts doing something you didn't ask for, stop it.

## Share several tabs at once

Claude reads the tab you're on without any setup. To give it more:

1. Open the Claude side panel.
2. Drag the other tabs you want to share into Claude's **tab group** (Chrome's coloured bundle of tabs). To select several first, click one and `Shift`-click the last, or `Cmd`-click single tabs.
3. Ask: `Summarize each tab in this group and list what needs my attention.`

## Get told when it's done

Claude in Chrome can alert you by itself when it finishes or needs your approval, so you don't need Chapter 2 for this. Allow notifications when the extension asks, and make sure **Google Chrome** is on in System Settings → Notifications.

## Check it worked

Claude's answer should mention every tab you added, and nothing from tabs you left out.

## Common problems

| What you see | Why | Fix |
|--------------|-----|-----|
| Claude misses a tab | It isn't in Claude's group | Drag it in and ask again |
| Your side panel looks different | Anthropic is rolling out a new one to Pro plans; some accounts still have the older one | Follow the help pages below |

## Undo

Right-click a tab and choose **Remove from group**. To remove the extension, go to `chrome://extensions` and click **Remove**.

Sources: [Get started with Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome), [using it safely](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely), [approval modes](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide)
