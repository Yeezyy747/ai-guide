"""Repo health check, run on every change by .github/workflows/checks.yml.

Checks that:
- every .json file is valid JSON, and so is every ```json example in the guide
- the hooks printed in Chapter 2 match the file readers download
- the Chrome extension's manifest is Manifest V3 and every file it uses exists
- every relative link in the Markdown files points to a file that exists,
  and every #section part points to a real heading
- the plugin copies of the hooks and the skill match the chapter originals
- no leftover placeholders are in the guide
- no API keys, tokens or private keys are in any file

Run: python3 scripts/check_repo.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", "node_modules"}
errors = []


def files(pattern):
    return [p for p in ROOT.rglob(pattern) if not SKIP & set(p.parts)]


# 1. JSON files
for p in files("*.json"):
    try:
        json.loads(p.read_text())
    except ValueError as e:
        errors.append(f"{p.relative_to(ROOT)}: invalid JSON ({e})")

# JSON examples in the guide. Some are only a part of a settings file, so
# those are checked with { } put around them.
def examples(md):
    for block in re.findall(r"^ *```json *\n(.*?)^ *```", md.read_text(), flags=re.S | re.M):
        for text in (block, "{" + block + "}"):
            try:
                yield json.loads(text)
                break
            except ValueError as e:
                error = e
        else:
            errors.append(f"{md.relative_to(ROOT)}: invalid JSON example ({error})")


printed = {md: list(examples(md)) for md in files("*.md")}
hooks = json.loads((ROOT / "02-reply-sound" / "claude-code-hooks.json").read_text())
if hooks not in printed[ROOT / "02-reply-sound" / "README.md"]:
    errors.append("02-reply-sound/README.md: the printed hooks differ from claude-code-hooks.json")

# 2. Extension manifest
ext = ROOT / "02-reply-sound" / "chrome-extension"
m = json.loads((ext / "manifest.json").read_text())
if m.get("manifest_version") != 3:
    errors.append("manifest.json: manifest_version must be 3")
used = [m["background"]["service_worker"]]
used += [f for cs in m.get("content_scripts", []) for f in cs.get("js", [])]
used += list(m.get("icons", {}).values())
for js in ext.glob("*.js"):
    used += re.findall(r"['\"]([\w-]+\.(?:html|png|js))['\"]", js.read_text())
for f in sorted(set(used)):
    if not (ext / f).exists():
        errors.append(f"chrome-extension: {f} is used but missing")

# 3. Relative links in Markdown, including #section links
LINK = re.compile(r"\]\(([^)\s]+)\)")


def anchors(md):
    """The #names GitHub gives the headings of a Markdown file."""
    text = re.sub(r"^ *```.*?^ *```", "", md.read_text(), flags=re.S | re.M)
    found, seen = set(), {}
    for title in re.findall(r"^#{1,6} +(.+?) *$", text, flags=re.M):
        title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        found.add(f"{slug}-{n}" if n else slug)
    return found


for md in files("*.md"):
    for target in LINK.findall(md.read_text()):
        if re.match(r"^(https?:|mailto:)", target) or target.startswith("../../issues"):
            continue
        name, _, section = target.partition("#")
        path = (md.parent / name).resolve() if name else md
        if not path.exists():
            errors.append(f"{md.relative_to(ROOT)}: broken link to {target}")
            continue
        if section:
            page = path / "README.md" if path.is_dir() else path
            if page.suffix == ".md" and section not in anchors(page):
                errors.append(f"{md.relative_to(ROOT)}: no section for link {target}")

# Plugin copies must match the originals
for original, copy in [
    ("02-reply-sound/claude-code-hooks.json", "plugins/reply-sound/hooks/hooks.json"),
    ("04-agent-loop/SKILL.md", "plugins/build-and-test/skills/agent-build-test-loop/SKILL.md"),
]:
    if (ROOT / original).read_bytes() != (ROOT / copy).read_bytes():
        errors.append(f"{copy}: differs from {original}")

# 4. Leftover placeholders
for md in files("*.md"):
    if "PASTE_FROM_REAL_FILE" in md.read_text():
        errors.append(f"{md.relative_to(ROOT)}: placeholder left in")

# 5. Secrets
SECRET = re.compile(
    r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-ant-[A-Za-z0-9_-]{10,}"
    r"|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|xox[baprs]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{30,}"
)
for p in files("*"):
    if p.is_file() and p.suffix not in {".png", ".jpg", ".ico"}:
        try:
            if SECRET.search(p.read_text(errors="ignore")):
                errors.append(f"{p.relative_to(ROOT)}: looks like it contains a key or token")
        except OSError:
            pass

for e in errors:
    print("FAIL", e)
print(f"{len(errors)} problem(s) found" if errors else "All checks passed")
sys.exit(1 if errors else 0)
