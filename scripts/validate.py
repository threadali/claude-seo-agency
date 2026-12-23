"""Check that this repo installs and reads cleanly. Standard library only.

Run from anywhere:  python scripts/validate.py
Exit code 0 means every check passed.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

REPO_OF = {
    "answerable-aeo": "claude-aeo",
    "page-one-seo": "claude-seo-skills",
    "seo-agency-autopilot": "claude-seo-agency",
    "click-magnet-ads": "claude-ads-skills",
    "converted-cro": "claude-cro",
    "human-touch-copywriting": "claude-copywriting",
    "feed-worthy-social": "claude-social-media",
    "scroll-stopper-video": "claude-video-skills",
    "inbox-ready-email": "claude-email-marketing",
    "press-worthy-pr": "claude-digital-pr",
    "pipeline-full-sales": "claude-sales-skills",
    "measured-analytics": "claude-ga4-analytics",
    "pixel-perfect-design": "claude-design-skills",
    "ship-it-webdev": "claude-web-dev",
    "fast-lane-performance": "claude-page-speed",
    "locked-down-security": "claude-website-security",
    "360-marketing": "claude-marketing-skills",
}

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors = []
# The hub and the other sets this README must link to.
SIBLINGS = [
    "360-marketing", "page-one-seo", "answerable-aeo", "click-magnet-ads", "converted-cro",
    "human-touch-copywriting", "inbox-ready-email", "feed-worthy-social", "scroll-stopper-video",
    "press-worthy-pr", "measured-analytics", "pipeline-full-sales", "ship-it-webdev",
    "pixel-perfect-design", "fast-lane-performance", "locked-down-security",
]


def fail(msg):
    errors.append(msg)


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(path):
    """Return the frontmatter as a dict of top-level keys, plus the body."""
    text = read(path)
    if not text.startswith("---\n"):
        fail(f"{path.relative_to(ROOT).as_posix()}: no frontmatter")
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        fail(f"{path.relative_to(ROOT).as_posix()}: frontmatter is not closed")
        return {}, text
    meta = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip()
    return meta, text[end + 4:]


def check_manifests():
    plugin = json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))
    market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    for key in ("name", "description", "version", "license"):
        if not plugin.get(key):
            fail(f"plugin.json: missing {key}")
    for key in ("name", "owner", "plugins"):
        if not market.get(key):
            fail(f"marketplace.json: missing {key}")
    seen = set()
    for entry in market.get("plugins", []):
        name = entry.get("name", "")
        if not NAME_RE.match(name):
            fail(f"marketplace.json: bad plugin name {name!r}")
        if name in seen:
            fail(f"marketplace.json: {name} listed twice")
        seen.add(name)
        src = entry.get("source")
        if isinstance(src, str):
            if not src.startswith("./"):
                fail(f"marketplace.json: {name} source must start with ./")
        elif isinstance(src, dict):
            if src.get("source") != "github" or not re.match(r"^[\w.-]+/[\w.-]+$", src.get("repo", "")):
                fail(f"marketplace.json: {name} has a bad github source")
        else:
            fail(f"marketplace.json: {name} has no source")
        if not entry.get("description"):
            fail(f"marketplace.json: {name} has no description")
    if plugin.get("name") not in seen:
        fail("marketplace.json: the plugin in plugin.json is not listed")
    return sorted(seen)


def check_skills():
    names = []
    for folder in sorted((ROOT / "skills").iterdir()):
        if not folder.is_dir():
            continue
        skill = folder / "SKILL.md"
        if not skill.exists():
            fail(f"skills/{folder.name}: no SKILL.md")
            continue
        meta, body = frontmatter(skill)
        if meta.get("name") != folder.name:
            fail(f"skills/{folder.name}: name {meta.get('name')!r} does not match the folder")
        if not NAME_RE.match(folder.name) or len(folder.name) > 64:
            fail(f"skills/{folder.name}: name must be lowercase words joined by hyphens, 64 characters at most")
        desc = meta.get("description", "")
        if len(desc) < 80:
            fail(f"skills/{folder.name}: description is missing or too short")
        if len(desc) > 1024:
            fail(f"skills/{folder.name}: description is over 1024 characters")
        if "Use when" not in desc:
            fail(f"skills/{folder.name}: description does not say when to use the skill")
        if re.search(r"[:;\u2014\u2013]| - ", desc):
            fail(f"skills/{folder.name}: description has punctuation to reword")
        for ref in set(re.findall(r"\b((?:references|scripts|assets)/[\w./-]+\.\w+)", body)):
            if not (folder / ref).exists():
                fail(f"skills/{folder.name}: missing file {ref}")
        for sub in ("references", "scripts", "assets"):
            if (folder / sub).exists():
                for extra in sorted((folder / sub).iterdir()):
                    if extra.is_file() and f"{sub}/{extra.name}" not in body:
                        fail(f"skills/{folder.name}: {sub}/{extra.name} is never mentioned in SKILL.md")
        for script in sorted(folder.glob("scripts/*.py")):
            try:
                compile(read(script), str(script), "exec")
            except SyntaxError as err:
                fail(f"skills/{folder.name}: {script.name} does not compile ({err.msg}, line {err.lineno})")
        evals = folder / "evals" / "evals.json"
        if evals.exists():
            data = json.loads(read(evals))
            if data.get("skill_name") != folder.name or not data.get("evals"):
                fail(f"skills/{folder.name}: evals.json does not name this skill or has no cases")
        else:
            fail(f"skills/{folder.name}: no evals/evals.json")
        triggers = folder / "evals" / "triggers.json"
        if triggers.exists():
            data = json.loads(read(triggers))
            if data.get("skill_name") != folder.name:
                fail(f"skills/{folder.name}: triggers.json does not name this skill")
            if len(data.get("should_trigger", [])) < 5 or len(data.get("should_not_trigger", [])) < 3:
                fail(f"skills/{folder.name}: triggers.json needs five phrases that should load it and three that should not")
        else:
            fail(f"skills/{folder.name}: no evals/triggers.json")
        names.append(folder.name)
    return names


def check_skill_mentions(skills, agents):
    """Every skill or agent named in backticks inside a skill or agent file must exist in this repo."""
    known = set(skills) | set(agents) | {"seo-reporting", "client-brief.md"}
    files = sorted((ROOT / "skills").rglob("SKILL.md")) + sorted((ROOT / "agents").glob("*.md"))
    for path in files:
        _, body = frontmatter(path)
        for name in re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", body):
            if name not in known:
                fail(f"{path.relative_to(ROOT).as_posix()}: names `{name}`, which is not a skill or agent here")


def check_agents():
    names = []
    folder = ROOT / "agents"
    if not folder.exists():
        return names
    for path in sorted(folder.glob("*.md")):
        meta, _ = frontmatter(path)
        if meta.get("name") != path.stem:
            fail(f"agents/{path.name}: name does not match the file name")
        if len(meta.get("description", "")) < 80:
            fail(f"agents/{path.name}: description is missing or too short")
        names.append(path.stem)
    return names


def markdown_files():
    out = [ROOT / "README.md"]
    for sub in ("skills", "agents", "docs"):
        if (ROOT / sub).exists():
            out += sorted((ROOT / sub).rglob("*.md"))
    return out


def check_links():
    for path in markdown_files():
        for target in re.findall(r"\]\(([^)]+)\)", read(path)):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            if not (path.parent / target.split("#")[0]).exists():
                fail(f"{path.relative_to(ROOT).as_posix()}: broken link {target}")


def prose_lines(text):
    """Yield lines of plain prose: no code, tables, frontmatter, links or headings markup."""
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        text = text[end + 4:] if end != -1 else text
    in_code = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.lstrip().startswith("|") or line.lstrip().startswith("<"):
            continue
        line = re.sub(r"`[^`]*`", "", line)
        line = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", line)
        line = re.sub(r"https?://\S+", "", line)
        yield line


def check_copy():
    """Public copy uses no colons, semicolons or dashes as punctuation."""
    for path in markdown_files():
        if "examples" in path.parts:
            continue  # example output is shown as produced
        for n, line in enumerate(prose_lines(read(path)), 1):
            if re.search(r"[:;\u2014\u2013]| - ", line):
                fail(f"{path.relative_to(ROOT).as_posix()}: punctuation to reword in: {line.strip()[:70]}")


def check_private():
    patterns = [
        (r"[A-Za-z]:[\\/]Users[\\/]", "local path"),
        (r"[\w.+-]+@[\w-]+\.[a-z]{2,}", "email address"),
        (r"\b(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16})\b", "key"),
    ]
    try:
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    except Exception:
        tracked = []
    for rel in tracked:
        if rel == "STATUS.md" or rel.startswith(("OWNER-", "tmp/", ".env")) and rel != ".env.example":
            fail(f"{rel}: owner only or private file is tracked")
        path = ROOT / rel
        if path.suffix in (".png", ".jpg", ".gif") or not path.exists():
            continue
        text = read(path)
        for pattern, label in patterns:
            if rel == "scripts/validate.py":
                continue
            m = re.search(pattern, text)
            if m and "git@github.com" not in m.group(0):
                fail(f"{rel}: {label} found ({m.group(0)[:30]})")


def check_readme(plugins, skills, agents):
    readme = read(ROOT / "README.md")
    for name in plugins:
        if f"{name}@{name}" not in readme:
            fail(f"README.md: no install command for {name}")
    for slug in SIBLINGS:
        if f"threadali/{REPO_OF[slug]}" not in readme:
            fail(f"README.md: no link to the {slug} repo")
    for name in skills + agents:
        if f"`{name}`" not in readme:
            fail(f"README.md: {name} is not in the README")
    for count, word in ((len(skills), "skills"), (len(agents), "agents")):
        if f"{count} {word}" not in readme:
            fail(f"README.md: does not say {count} {word}")
        for other in re.findall(rf"\b(\d+) {word}\b", readme):
            if int(other) != count:
                fail(f"README.md: says {other} {word}, the repo has {count}")


def main():
    plugins = check_manifests()
    skills = check_skills()
    agents = check_agents()
    check_skill_mentions(skills, agents)
    check_links()
    check_copy()
    check_private()
    check_readme(plugins, skills, agents)
    for name in ("plugin.json", "marketplace.json"):
        text = read(ROOT / ".claude-plugin" / name)
        for count, word in ((len(skills), "skills"), (len(agents), "agents")):
            for other in re.findall(rf"\b(\d+) {word}\b", text):
                if int(other) != count:
                    fail(f"{name}: says {other} {word}, the repo has {count}")
    print(f"plugins in marketplace {len(plugins)}, skills {len(skills)}, agents {len(agents)}")
    if errors:
        print(f"FAILED with {len(errors)} problem(s)")
        for e in errors:
            print(" -", e)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
