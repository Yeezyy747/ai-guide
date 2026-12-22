"""Save this repo's GitHub traffic stats to the stats/ folder.

GitHub only keeps views and clones for 14 days. Run daily (the workflow in
.github/workflows/traffic.yml does this) and the CSV files here keep the full
history. Needs a token with the "Administration: Read-only" repository
permission in the TRAFFIC_TOKEN environment variable.
"""
import csv
import datetime
import json
import os
import urllib.request

REPO = os.environ.get("REPO", "")
TOKEN = os.environ.get("TRAFFIC_TOKEN", "")
OUT = os.environ.get("STATS_DIR", "stats")


def get(path):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}{path}",
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def read_csv(name):
    path = os.path.join(OUT, name)
    if not os.path.exists(path):
        return []
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def write_csv(name, fields, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def merge_daily(name, items):
    """Keep old days, replace the last 14 with GitHub's newest numbers."""
    rows = {r["date"]: r for r in read_csv(name)}
    for it in items:
        day = it["timestamp"][:10]
        rows[day] = {"date": day, "count": it["count"], "uniques": it["uniques"]}
    ordered = [rows[d] for d in sorted(rows)]
    write_csv(name, ["date", "count", "uniques"], ordered)
    return ordered


def main():
    if not REPO or not TOKEN:
        # Skip quietly until the token is set up, so the daily run doesn't fail.
        print("::warning::TRAFFIC_TOKEN secret isn't set yet. See ANALYTICS.md. Skipping.")
        return
    os.makedirs(OUT, exist_ok=True)
    today = datetime.date.today().isoformat()

    views = merge_daily("views.csv", get("/traffic/views?per=day")["views"])
    clones = merge_daily("clones.csv", get("/traffic/clones?per=day")["clones"])

    # Top referrers and pages are a 14-day snapshot, so keep one block per day.
    for name, path, fields in [
        ("referrers.csv", "/traffic/popular/referrers", ["referrer", "count", "uniques"]),
        ("popular_pages.csv", "/traffic/popular/paths", ["path", "title", "count", "uniques"]),
    ]:
        rows = [r for r in read_csv(name) if r["snapshot_date"] != today]
        rows += [{"snapshot_date": today, **{k: it[k] for k in fields}} for it in get(path)]
        write_csv(name, ["snapshot_date"] + fields, rows)

    info = get("")
    repo_rows = [r for r in read_csv("repo.csv") if r["date"] != today]
    repo_rows.append({
        "date": today,
        "stars": info["stargazers_count"],
        "forks": info["forks_count"],
        "watchers": info["subscribers_count"],
    })
    write_csv("repo.csv", ["date", "stars", "forks", "watchers"], repo_rows)

    total = lambda rows, k: sum(int(r[k]) for r in rows)
    with open(os.path.join(OUT, "SUMMARY.md"), "w") as f:
        f.write(f"# Traffic summary (updated {today})\n\n")
        f.write("| Stat | All time (since tracking began) |\n|---|---|\n")
        f.write(f"| Views | {total(views, 'count')} |\n")
        f.write(f"| Daily unique visitors, added up | {total(views, 'uniques')} |\n")
        f.write(f"| Clones | {total(clones, 'count')} |\n")
        f.write(f"| Stars | {info['stargazers_count']} |\n")
        f.write(f"| Forks | {info['forks_count']} |\n")
        f.write(f"| Watchers | {info['subscribers_count']} |\n\n")
        recent = views[-30:]
        if len(recent) >= 2:
            labels = ", ".join(f'"{r["date"][5:]}"' for r in recent)
            f.write("## Views per day (last 30 days)\n\n```mermaid\nxychart-beta\n")
            f.write(f"    x-axis [{labels}]\n    y-axis \"Views\"\n")
            f.write(f"    bar [{', '.join(str(r['count']) for r in recent)}]\n```\n\n")
        f.write("Details: views.csv, clones.csv, referrers.csv, popular_pages.csv, repo.csv\n")
    print("Saved stats for", today)


if __name__ == "__main__":
    import urllib.error
    try:
        main()
    except urllib.error.HTTPError as e:
        hints = {
            401: "The token is wrong or expired. Make a new one and update the TRAFFIC_TOKEN secret.",
            403: "The token can see the repo but lacks 'Administration: Read-only'. Edit the token's permissions.",
            404: "The token can't see this repo. Edit the token: Repository access > Only select repositories > add this repo.",
        }
        print(f"::error::GitHub said {e.code} for {e.url}. {hints.get(e.code, 'See ANALYTICS.md.')}")
        raise SystemExit(1)
