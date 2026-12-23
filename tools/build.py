#!/usr/bin/env python3
"""Write this repository's two marketplace files, and versions.json, from the plugins' own manifests.

  .claude-plugin/marketplace.json    read by Claude Code, the Claude app and GitHub Copilot CLI
  .agents/plugins/marketplace.json   read by OpenAI Codex
  versions.json                      each plugin's version, so that a release changes this repository too

Usage, with the plugin repositories checked out next to this one:
  python3 tools/build.py             write the files
  python3 tools/build.py --check     change nothing; exit 1 if a file or the README is out of date

To add a plugin: add its repository name to PLUGINS, run the script, and add a row to the README's table (its install
name, its server, its link for the Claude app and what it does).

After every release of a plugin: run the script and push. Every entry points at the plugin's repository, and most agents
read the new version there, but the Claude app keeps its copy of a plugin until this repository has a new commit.

Never rename this repository: the Claude app and Factory Droid show its name as the marketplace's name.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPOS = ROOT.parent
PLUGINS = [
    "trackbuddy-parcel-tracker",
    "local-business-leads",
    "social-media-ad-research",
    "ecommerce-product-research",
    "ai-visibility-geo-audit",
    "real-estate-research",
    "business-verification",
    "job-market-research",
    "travel-fare-finder",
    "vehicle-equipment-market",
    "resale-classifieds",
]
NAME = "fuelmyagent"  # the part after @ in an install id: never change it, or installed plugins stop updating in Codex
CLAUDE_APP = "https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin="
OWNER = {"name": "FuelMyAgent", "email": "info@fuelmyagent.com", "url": "https://fuelmyagent.com"}


def load(repo, rel):
    return json.loads((REPOS / repo / rel).read_text(encoding="utf-8"))


def neutral(text):
    """The plugins' short descriptions name Claude; this catalog also serves other agents."""
    return text.replace(", inside Claude", "").replace(" inside Claude", "")


def build():
    claude, codex, versions = [], [], {}
    for repo in PLUGINS:
        plugin = load(repo, ".claude-plugin/plugin.json")
        entry = load(repo, ".claude-plugin/marketplace.json")["plugins"][0]
        codex_entry = load(repo, ".agents/plugins/marketplace.json")["plugins"][0]
        assert plugin["name"] == entry["name"] == codex_entry["name"] == repo, repo
        versions[repo] = plugin["version"]
        url = f"https://github.com/FuelMyAgent/{repo}.git"
        claude.append({
            "name": repo,
            "displayName": plugin["displayName"],
            "description": neutral(entry["description"]),
            "source": {"source": "url", "url": url},
            "category": entry["category"],
            "tags": entry["tags"],
            "homepage": f"https://fuelmyagent.com/plugins/{repo}",
            "repository": f"https://github.com/FuelMyAgent/{repo}",
            "license": plugin["license"],
            "author": OWNER,
        })
        codex.append({
            "name": repo,
            "source": {"source": "url", "url": url, "ref": "main"},
            "policy": codex_entry["policy"],
            "category": codex_entry["category"],
        })
    return {
        ".claude-plugin/marketplace.json": {
            "name": NAME,
            "description": "All FuelMyAgent plugins: free, open-source plugins that give your AI agent live web data.",
            "owner": OWNER,
            "plugins": claude,
        },
        ".agents/plugins/marketplace.json": {
            "name": NAME,
            "interface": {"displayName": "FuelMyAgent"},
            "plugins": codex,
        },
        "versions.json": versions,
    }


def main():
    check = "--check" in sys.argv[1:]
    problems = []
    for rel, data in build().items():
        path, text = ROOT / rel, json.dumps(data, indent=2, ensure_ascii=False) + "\n"
        if path.exists() and path.read_text(encoding="utf-8") == text:
            continue
        if check:
            problems.append(f"{rel} is out of date: run python3 tools/build.py")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            print(f"wrote {rel}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for repo in PLUGINS:
        row = f"| `{repo}` | `{next(iter(load(repo, '.mcp.json')['mcpServers']))}` | [Add]({CLAUDE_APP}{repo}) |"
        if row not in readme:
            problems.append(f"README.md needs a row with {row}")
    if problems:
        sys.exit("\n".join(problems))
    print(f"{len(PLUGINS)} plugins, files and README in step")


if __name__ == "__main__":
    main()
