"""Generate marketplace.json, the split plugins' plugin.json, and README.md from one categorized
list, so the three never drift apart.

Usage: py scripts/build_marketplace.py [plugin-to-refresh ...]

Vendored third-party plugins keep the entry already in marketplace.json, so a rerun never mixes a
newer upstream entry with an older copied folder. A plugin that is new, or named on the command
line after its folder was replaced, takes its entry from the upstream marketplace on this machine
(~/.claude/plugins/marketplaces/<upstream>); only `source` and `category` change.
"""
import json
import os
import re
import sys

repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
refresh = set(sys.argv[1:])
upstream_dir = os.path.join(os.path.expanduser("~"), ".claude", "plugins", "marketplaces")
marketplace_path = os.path.join(repo, ".claude-plugin", "marketplace.json")
with open(marketplace_path, encoding="utf-8") as f:
    existing = {p["name"]: p for p in json.load(f)["plugins"]}

# category -> [(plugin, upstream, description for own plugins, origin, license)]
# upstream: a marketplace folder under ~/.claude/plugins/marketplaces (reuse its entry),
#           None (my own split plugin: generate plugin.json), or SELF (vendored with its own plugin.json)
SELF = "self"
ACCOUNT = "Claude account"
CATALOG = {
    "design": [
        ("design-styles", None, "67 visual design-style skills (cafe, brutalism, glassmorphism, retro, ...)", "bergside/awesome-design-skills", "MIT"),
        ("web-design", None, "Review UI code against Vercel's Web Interface Guidelines", "vercel-labs/agent-skills", "MIT"),
        ("ui-ux-pro-max", "ui-ux-pro-max-skill", None, "nextlevelbuilder/ui-ux-pro-max-skill", "MIT"),
        ("emil", "emilkowalski", None, "emilkowalski/skills", "MIT"),
        ("taste-skill", "taste-skill", None, "Leonxlnx/taste-skill", "MIT"),
        ("frontend-design", "claude-plugins-official", None, "anthropics/claude-plugins-official", "Apache-2.0"),
        ("impeccable", "impeccable", None, "pbakaus/impeccable", "Apache-2.0"),
        ("hairline", None, "Isometric line figures that answer the pointer: hairline-create draws a new one as a single HTML file, hairline-adopt rebuilds an SVG as one", "lucasmarkes/hairline", "MIT"),
        ("design", SELF, None, f"{ACCOUNT}: anthropics/knowledge-work-plugins", "Apache-2.0"),
        ("figma", SELF, None, f"{ACCOUNT}: Figma", "not stated"),
    ],
    "engineering": [
        ("superpowers", "superpowers-marketplace", None, "obra/superpowers", "MIT"),
        ("knowledge-graph", None, "graphify: turn a codebase or folder into a queryable knowledge graph (needs the graphify CLI)", "Graphify-Labs/graphify", "Apache-2.0"),
        ("egm", "egm", None, "google/elephant-goldfish-model", "Apache-2.0"),
        ("ponytail", SELF, None, f"{ACCOUNT}: Dietrich Gebert", "MIT"),
        ("agent-skills", SELF, None, f"{ACCOUNT}: addyosmani/agent-skills", "MIT"),
        ("engineering", SELF, None, f"{ACCOUNT}: anthropics/knowledge-work-plugins", "Apache-2.0"),
    ],
    "testing": [
        ("browser-testing", None, "playwright-cli: browser automation and Playwright tests (needs the playwright-cli CLI)", "microsoft/playwright-cli", "Apache-2.0"),
        ("chrome-devtools-mcp", SELF, None, f"{ACCOUNT}: ChromeDevTools/chrome-devtools-mcp", "Apache-2.0"),
    ],
    "security": [
        ("security", None, "skill-inspector: review agent skills before installing them (needs the skillspector CLI)", "NVIDIA/SkillSpector", "Apache-2.0"),
    ],
    "documents": [
        ("document-skills", "anthropic-agent-skills", None, "anthropics/skills", "Apache-2.0"),
    ],
    "productivity": [
        ("productivity", SELF, None, f"{ACCOUNT}: anthropics/knowledge-work-plugins", "Apache-2.0"),
        ("desktop-commander", SELF, None, f"{ACCOUNT}: Desktop Commander", "not stated"),
    ],
    "microsoft": [
        ("microsoft-docs", SELF, None, f"{ACCOUNT}: MicrosoftDocs/mcp", "CC-BY-4.0"),
    ],
    "writing-style": [
        ("caveman", "caveman", None, "JuliusBrussee/caveman", "Apache-2.0 / MIT"),
        ("caveman-lite", SELF, None, f"{ACCOUNT}: akramsystems/caveman (renamed from caveman)", "MIT"),
        ("humanizer", "humanizer", None, "blader/humanizer", "MIT"),
        ("watermarks-remover", SELF, None, f"{ACCOUNT}: watermarks-remover contributors", "MIT"),
    ],
    "plugin-tools": [
        ("skill-creator", SELF, None, f"{ACCOUNT}: anthropics/claude-plugins-official", "Apache-2.0"),
        ("cowork-plugin-management", SELF, None, f"{ACCOUNT}: anthropics/knowledge-work-plugins", "Apache-2.0"),
    ],
}


def skill_name(folder):
    """The name Claude Code shows: SKILL.md's frontmatter `name`, else the folder name."""
    with open(os.path.join(folder, "SKILL.md"), encoding="utf-8") as f:
        text = f.read()
    front = text.split("---", 2)[1] if text.startswith("---") else ""
    m = re.search(r"^name:\s*[\"']?([^\"'\r\n]+)", front, re.M)
    return m.group(1).strip() if m else os.path.basename(folder)


def skills_in(path):
    return sorted(skill_name(r) for r, _, files in os.walk(path) if "SKILL.md" in files)


def declared_paths(manifest):
    """Paths a manifest or entry says exist: skills, commands, agents (a string or a list)."""
    for key in ("skills", "commands", "agents"):
        value = manifest.get(key)
        for v in [value] if isinstance(value, str) else (value or []):
            if isinstance(v, str):
                yield key, v


plugins, readme_rows = [], []
for category, items in CATALOG.items():
    for name, upstream, description, origin, licence in items:
        rel = f"./plugins/{category}/{name}"
        root = os.path.join(repo, "plugins", category, name)
        assert os.path.isdir(root), f"missing {root}"
        manifest_path = os.path.join(root, ".claude-plugin", "plugin.json")
        if upstream == SELF:
            with open(manifest_path, encoding="utf-8") as f:
                own = json.load(f)
            assert own["name"] == name, f"{root}: plugin.json name {own['name']!r} != {name!r}"
            entry = {"name": name, "description": own.get("description", "")}
        elif upstream and name in existing and name not in refresh:
            entry = dict(existing[name])  # frozen with the copied folder
        elif upstream:
            with open(os.path.join(upstream_dir, upstream, ".claude-plugin", "marketplace.json"), encoding="utf-8") as f:
                entry = dict(next(p for p in json.load(f)["plugins"] if p["name"] == name))
        else:
            os.makedirs(os.path.join(root, ".claude-plugin"), exist_ok=True)
            manifest = {"name": name, "description": description, "version": "1.0.0", "author": {"name": "Albert Chong"}}
            with open(manifest_path, "w", encoding="utf-8", newline="\n") as f:
                json.dump(manifest, f, indent=2)
                f.write("\n")
            entry = {"name": name, "description": description}
        entry.update(source=rel, category=category)
        plugins.append(entry)
        own_manifest = {}
        if os.path.exists(manifest_path):
            with open(manifest_path, encoding="utf-8") as f:
                own_manifest = json.load(f)
        # every path the entry or plugin.json declares must exist in the copied folder
        for where, m in (("marketplace entry", entry), ("plugin.json", own_manifest)):
            for key, p in declared_paths(m):
                assert os.path.exists(os.path.normpath(os.path.join(root, p))), f"{name}: {where} {key} {p!r} is missing"
        # count what the plugin actually exposes: the entry's skills list, else plugin.json's, else ./skills
        declared = entry.get("skills")
        if declared is None:
            declared = own_manifest.get("skills")
        declared = [declared] if isinstance(declared, str) else (declared or ["./skills"])
        skill_names = sorted({s for d in declared for s in skills_in(os.path.normpath(os.path.join(root, d)))})
        shown = ", ".join(skill_names) if len(skill_names) <= 8 else f"{len(skill_names)} skills"
        readme_rows.append((category, name, shown, origin, licence))

assert len({p["name"] for p in plugins}) == len(plugins), "duplicate plugin names"
unknown = refresh - {p["name"] for p in plugins}
assert not unknown, f"not in CATALOG: {sorted(unknown)}"

with open(marketplace_path, "w", encoding="utf-8", newline="\n") as f:
    json.dump({
        "name": "claude-skills",
        "owner": {"name": "Albert Chong"},
        "metadata": {"description": "Albert's Claude Code plugins and skills, grouped by category"},
        "plugins": plugins,
    }, f, indent=2)
    f.write("\n")

# README: install commands and one table per category
lines = [
    "# claude-skills",
    "",
    "My Claude Code plugins and skills, grouped by category in one private plugin marketplace, so any laptop installs the same set straight from GitHub.",
    "",
    "## Install on a new laptop",
    "",
    "The repo is private, so Git needs your GitHub login: Git for Windows opens a browser sign-in the first time, or run `gh auth login` then `gh auth setup-git`. Use the HTTPS URL: the short `owner/repo` form clones over SSH and fails without an SSH key.",
    "",
    "```powershell",
    "claude plugin marketplace add https://github.com/CHONGPAOLUN284508/claude-skills.git",
]
# plugins that ask for settings at install time (the CLI needs them as --config flags)
INSTALL_FLAGS = {"watermarks-remover": " --config hook_mode=check"}
INTERACTIVE_ONLY = {"ponytail"}  # its optional webhook settings can't be passed blank on the CLI
lines += [f"claude plugin install {p['name']}@claude-skills{INSTALL_FLAGS.get(p['name'], '')}"
          for p in plugins if p["name"] not in INTERACTIVE_ONLY]
lines += [
    "```",
    "",
    "Install `ponytail` from inside a Claude Code session instead: `/plugin install ponytail@claude-skills`. It asks for its settings; keep `ledger` on and leave the webhook blank so nothing is sent anywhere.",
    "",
    "Update later with `claude plugin marketplace update claude-skills`. Skills are namespaced by plugin, e.g. `/design-styles:cafe`.",
    "",
    "Some skills call a command-line tool that each laptop installs once. The versions are pinned to match the skill copies in this repo:",
    "",
    "| Plugin | Tool | Install |",
    "|---|---|---|",
    "| knowledge-graph | `graphify` | `uv tool install graphifyy==0.9.125` |",
    "| browser-testing | `playwright-cli` | `npm install -g @playwright/cli@0.1.25` |",
    "| security | `skillspector` | `uv tool install --python 3.13 git+https://github.com/NVIDIA/SkillSpector.git@v2.13.7` |",
    "| taste-skill | Node 22+, Chrome | `winget install OpenJS.NodeJS.LTS` |",
    "| hairline | Node, Chrome (for its preview step) | `winget install OpenJS.NodeJS.LTS` |",
    "",
    "`hairline`'s figures run on their own, as one HTML file with no dependencies. To use the 33 ready-made figures in a React or web project, add the library inside that project: `npm i @lucasmarkes/hairline`. Its preview step installs `playwright-core` once into a cache folder.",
    "",
    "`impeccable` downloads its design-check engine from the project's GitHub releases on first use (checksum-verified). Its hooks run after each file edit and at the end of each turn.",
    "",
    "CodeGraph is not a plugin: it's a CLI plus an MCP server, installed per laptop. Telemetry is on by default, so turn it off before wiring it into Claude Code:",
    "",
    "```powershell",
    "npm install -g @colbymchenry/codegraph",
    "codegraph telemetry off",
    "codegraph install --target claude --location global --yes",
    "```",
    "",
    "Then run `codegraph init` once in each project you want indexed.",
    "",
    "Agent Reach is not a plugin either: it's a CLI that installs its own `agent-reach` skill into every AI tool it finds on the laptop (Claude Code, GitHub Copilot, Codex, ...). Install it from its GitHub release, never from PyPI: a different package there uses the same name.",
    "",
    "```powershell",
    "uv tool install https://github.com/Panniantong/Agent-Reach/releases/download/v1.6.1/agent-reach.zip",
    "agent-reach setup",
    "```",
    "",
    "`setup` turns on the channels that need no login: GitHub (through your `gh` login), YouTube, Bilibili, V2EX and the web. Web reading and search go through Jina Reader and Exa. A channel that needs a login (Xiaohongshu, Twitter/X, ...) copies that one site's login from Chrome into Agent Reach's own browser when you add it, so use a secondary account there.",
    "",
    "## Plugins by category",
]
for category in CATALOG:
    lines += ["", f"### {category}", "", "| Plugin | Skills | From | License |", "|---|---|---|---|"]
    lines += [f"| `{n}` | {s} | {o} | {l} |" for c, n, s, o, l in readme_rows if c == category]
lines += [
    "",
    "These are frozen copies: a plugin only changes here when its folder under `plugins/` is replaced with a newer copy.",
    "",
    "Plugins marked \"Claude account\" are copies of the ones the desktop app loads for my account; installing them here makes them work in the terminal and VS Code too. On a machine where the desktop app already loads them, install them from here only if you want them outside the app: in the app they would load twice. Several of them (engineering, design, productivity, figma, microsoft-docs, chrome-devtools-mcp, desktop-commander) add MCP servers; the connector ones (Slack, Asana, Notion, ...) ask you to sign in before they work.",
    "",
    "## Maintaining this repo",
    "",
    "`marketplace.json` and this README are generated from the `CATALOG` list in `scripts/build_marketplace.py`. Don't edit them by hand.",
    "",
    "- Add a plugin: copy its folder to `plugins/<category>/<name>`, add a line to `CATALOG`, then run `py scripts/build_marketplace.py`.",
    "- Refresh a vendored plugin: replace its folder, then run `py scripts/build_marketplace.py <name>` so it also takes the newer upstream catalog entry. Its upstream marketplace must be added on this machine.",
    "- Run `claude plugin validate .` before committing.",
    "",
    "`.gitignore` keeps chrome-devtools-mcp's source and tests out of the repo: its server runs from npm (`npx chrome-devtools-mcp@<version>`). `.gitattributes` keeps impeccable's Windows launcher at CRLF line endings.",
    "",
    "## Not in this repo",
    "",
    "`anthropic-skills`: the desktop app's own built-in skills (browser, computer use, artifacts), which only work inside the app.",
    "",
]
with open(os.path.join(repo, "README.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lines))

print(f"{len(plugins)} plugins in {len(CATALOG)} categories:")
for c, n, s, _, _ in readme_rows:
    print(f"  {c:14} {n:24} {s[:60]}")
