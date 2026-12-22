# Tracking views, visitors and clones

## What GitHub tracks for you

Open the repo on GitHub and click **Insights → Traffic**. You'll see:

| Stat | What it means |
|------|---------------|
| **Views** | How many times someone opened a page of the repo |
| **Unique visitors** | How many different people did that |
| **Clones** | How many times someone downloaded the repo with `git clone` |
| **Referring sites** | Where visitors came from (for example linkedin.com or reddit.com) |
| **Popular content** | Which pages of the repo get opened most |

Stars, forks and watchers show at the top of the repo's main page.

Two limits to know:

- **Only the last 14 days are kept.** After that, GitHub deletes the numbers.
- **"Download ZIP" isn't counted anywhere.** Clones are the closest thing GitHub gives you. If you later publish files as a **Release** (right side of the repo page), GitHub does count downloads of those files.

Only you (and anyone you give write access) can see the Traffic page.

## Keeping the history: the automatic daily save

This repo includes a small robot that fixes the 14-day limit. Every day at 12:17 AM US Central, GitHub Actions runs [`scripts/save_traffic.py`](scripts/save_traffic.py), which downloads your traffic numbers and adds them to the files in the `stats/` folder. Over time you get your full history, plus a `stats/SUMMARY.md` page with all-time totals and a chart of daily views.

| File in `stats/` | What's in it |
|------------------|--------------|
| `views.csv` | Views and unique visitors per day |
| `clones.csv` | Clones per day |
| `referrers.csv` | Top 10 sites sending visitors, saved each day |
| `popular_pages.csv` | Top 10 pages, saved each day |
| `repo.csv` | Stars, forks and watchers per day |
| `SUMMARY.md` | All-time totals and a 30-day views chart |

`.csv` files open in Excel, Numbers or Google Sheets, so you can make charts.

The schedule lives in [`.github/workflows/traffic.yml`](.github/workflows/traffic.yml).

## One-time setup (about 5 minutes)

The robot needs permission to read your traffic numbers. You give it that with a **personal access token**, a limited password for programs. **Never paste a token into a chat, an email or any file in this repo.** It only goes in the repo's Secrets, where nobody can read it back.

### Step 1: Create the token

**Shortcut:** [this link](https://github.com/settings/personal-access-tokens/new?name=ai-guide-traffic-stats&description=Lets+the+ai-guide+stats+workflow+read+traffic+numbers&target_name=Yeezyy747&expires_in=366&administration=read) opens GitHub's token form with the name, a 1-year expiry and **Administration: Read-only** already filled in. You only need to set **Repository access** to **Only select repositories → ai-guide**, check nothing else is turned on, and click **Generate token**. (If you copied this repo, the link is set up for the original author's account; use the manual steps below.)

**Manual steps:**

1. On GitHub, click your profile photo (top right) → **Settings**.
2. In the left menu, scroll to the bottom and click **Developer settings**.
3. Click **Personal access tokens → Fine-grained tokens → Generate new token**.
4. Fill in:
   - **Token name:** `traffic-stats`
   - **Expiration:** pick 1 year, and put a reminder in your calendar to make a new one before then
   - **Repository access:** choose **Only select repositories**, then pick `ai-guide`
   - **Permissions → Repository permissions → Administration:** set to **Read-only**. (GitHub adds **Metadata: Read-only** by itself. Leave everything else as **No access**.)
5. Click **Generate token**, then copy it. GitHub shows it only once.

<!-- SCREENSHOT A-1: the token form with Only select repositories and Administration: Read-only. Save as images/a-1-token.png -->

### Step 2: Save it in the repo's Secrets

1. Open the `ai-guide` repo → **Settings** (tab at the top) → **Secrets and variables → Actions**, and click **New repository secret**. (For the original repo, [this link](https://github.com/Yeezyy747/ai-guide/settings/secrets/actions/new) goes straight there.)
2. Fill in the form:
   - **Name:** `TRAFFIC_TOKEN` (exactly like that). **Secret:** paste the token.
3. Click **Add secret**.

### Step 3: Test it

1. Click the repo's **Actions** tab → **Save traffic stats** (left side) → **Run workflow** → **Run workflow**.
2. After about a minute, a green tick means it worked, and a `stats/` folder appears in the repo.
3. A red cross means something's wrong. Click it, then click the failed step to see the message:
   - **404:** the token can't see this repo. Edit the token (Developer settings → Fine-grained tokens → click its name → **Edit**), set **Repository access** to **Only select repositories**, add `ai-guide`, and click **Update**.
   - **403:** the token is missing **Administration: Read-only**. Edit it the same way and set that permission.
   - **401:** the token is wrong or expired. Make a new one and paste it into the secret again.

From then on it runs by itself every night.

### Good to know

- Before you add the token, the daily run just skips with a warning, so nothing breaks.
- It saves a small commit called "Update traffic stats" most days. That's the robot, not you.
- In a private repo, GitHub Actions uses free minutes from your account's monthly allowance; this job takes well under a minute a day. In a public repo it's free.
- In public repos, GitHub pauses scheduled workflows after 60 days without activity and emails you. Click **Enable workflow** on the Actions tab to turn it back on.
- To stop tracking: **Actions → Save traffic stats → ⋯ → Disable workflow**, and delete the token under **Developer settings**.
