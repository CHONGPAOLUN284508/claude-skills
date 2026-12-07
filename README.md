# claude-skills

My Claude Code plugins and skills, grouped by category in one private plugin marketplace, so any laptop installs the same set straight from GitHub.

## Install on a new laptop

The repo is private, so Git needs your GitHub login: Git for Windows opens a browser sign-in the first time, or run `gh auth login` then `gh auth setup-git`. Use the HTTPS URL: the short `owner/repo` form clones over SSH and fails without an SSH key.

```powershell
claude plugin marketplace add https://github.com/CHONGPAOLUN284508/claude-skills.git
claude plugin install design-styles@claude-skills
claude plugin install web-design@claude-skills
claude plugin install ui-ux-pro-max@claude-skills
claude plugin install emil@claude-skills
claude plugin install taste-skill@claude-skills
claude plugin install frontend-design@claude-skills
claude plugin install impeccable@claude-skills
claude plugin install hairline@claude-skills
claude plugin install design@claude-skills
claude plugin install figma@claude-skills
claude plugin install superpowers@claude-skills
claude plugin install knowledge-graph@claude-skills
claude plugin install egm@claude-skills
claude plugin install agent-skills@claude-skills
claude plugin install engineering@claude-skills
claude plugin install browser-testing@claude-skills
claude plugin install chrome-devtools-mcp@claude-skills
claude plugin install security@claude-skills
claude plugin install document-skills@claude-skills
claude plugin install productivity@claude-skills
claude plugin install desktop-commander@claude-skills
claude plugin install microsoft-docs@claude-skills
claude plugin install caveman@claude-skills
claude plugin install caveman-lite@claude-skills
claude plugin install humanizer@claude-skills
claude plugin install watermarks-remover@claude-skills --config hook_mode=check
claude plugin install skill-creator@claude-skills
claude plugin install cowork-plugin-management@claude-skills
```

Install `ponytail` from inside a Claude Code session instead: `/plugin install ponytail@claude-skills`. It asks for its settings; keep `ledger` on and leave the webhook blank so nothing is sent anywhere.

Update later with `claude plugin marketplace update claude-skills`. Skills are namespaced by plugin, e.g. `/design-styles:cafe`.

Some skills call a command-line tool that each laptop installs once. The versions are pinned to match the skill copies in this repo:

| Plugin | Tool | Install |
|---|---|---|
| knowledge-graph | `graphify` | `uv tool install graphifyy==0.9.125` |
| browser-testing | `playwright-cli` | `npm install -g @playwright/cli@0.1.25` |
| security | `skillspector` | `uv tool install --python 3.13 git+https://github.com/NVIDIA/SkillSpector.git@v2.13.7` |
| taste-skill | Node 22+, Chrome | `winget install OpenJS.NodeJS.LTS` |
| hairline | Node, Chrome (for its preview step) | `winget install OpenJS.NodeJS.LTS` |

`hairline`'s figures run on their own, as one HTML file with no dependencies. To use the 33 ready-made figures in a React or web project, add the library inside that project: `npm i @lucasmarkes/hairline`. Its preview step installs `playwright-core` once into a cache folder.

`impeccable` downloads its design-check engine from the project's GitHub releases on first use (checksum-verified). Its hooks run after each file edit and at the end of each turn.

CodeGraph is not a plugin: it's a CLI plus an MCP server, installed per laptop. Telemetry is on by default, so turn it off before wiring it into Claude Code:

```powershell
npm install -g @colbymchenry/codegraph
codegraph telemetry off
codegraph install --target claude --location global --yes
```

Then run `codegraph init` once in each project you want indexed.

Agent Reach is not a plugin either: it's a CLI that installs its own `agent-reach` skill into every AI tool it finds on the laptop (Claude Code, GitHub Copilot, Codex, ...). Install it from its GitHub release, never from PyPI: a different package there uses the same name.

```powershell
uv tool install https://github.com/Panniantong/Agent-Reach/releases/download/v1.6.1/agent-reach.zip
agent-reach setup
```

`setup` turns on the channels that need no login: GitHub (through your `gh` login), YouTube, Bilibili, V2EX and the web. Web reading and search go through Jina Reader and Exa. A channel that needs a login (Xiaohongshu, Twitter/X, ...) copies that one site's login from Chrome into Agent Reach's own browser when you add it, so use a secondary account there.

## Plugins by category

### design

| Plugin | Skills | From | License |
|---|---|---|---|
| `design-styles` | 67 skills | bergside/awesome-design-skills | MIT |
| `web-design` | web-design-guidelines | vercel-labs/agent-skills | MIT |
| `ui-ux-pro-max` | banner-design, brand, design, design-system, slides, ui-styling, ui-ux-pro-max | nextlevelbuilder/ui-ux-pro-max-skill | MIT |
| `emil` | 21 skills | emilkowalski/skills | MIT |
| `taste-skill` | design-taste-frontend | Leonxlnx/taste-skill | MIT |
| `frontend-design` | frontend-design | anthropics/claude-plugins-official | Apache-2.0 |
| `impeccable` | impeccable | pbakaus/impeccable | Apache-2.0 |
| `hairline` | hairline-adopt, hairline-create | lucasmarkes/hairline | MIT |
| `design` | accessibility-review, design-critique, design-handoff, design-system, research-synthesis, user-research, ux-copy | Claude account: anthropics/knowledge-work-plugins | Apache-2.0 |
| `figma` | 17 skills | Claude account: Figma | not stated |

### engineering

| Plugin | Skills | From | License |
|---|---|---|---|
| `superpowers` | 15 skills | obra/superpowers | MIT |
| `knowledge-graph` | graphify | Graphify-Labs/graphify | Apache-2.0 |
| `egm` | egm-bootstrap, egm-brainstorm, egm-draft, egm-drift-report, egm-lite, egm-resolve, egm-review, egm-review-loop | google/elephant-goldfish-model | Apache-2.0 |
| `ponytail` | ponytail, ponytail-audit, ponytail-debt, ponytail-gain, ponytail-help, ponytail-review | Claude account: Dietrich Gebert | MIT |
| `agent-skills` | 26 skills | Claude account: addyosmani/agent-skills | MIT |
| `engineering` | 10 skills | Claude account: anthropics/knowledge-work-plugins | Apache-2.0 |

### testing

| Plugin | Skills | From | License |
|---|---|---|---|
| `browser-testing` | playwright-cli | microsoft/playwright-cli | Apache-2.0 |
| `chrome-devtools-mcp` | a11y-debugging, chrome-devtools, chrome-devtools-cli, cookie-debugging, debug-optimize-lcp, inspect-in-devtools, memory-leak-debugging, troubleshooting | Claude account: ChromeDevTools/chrome-devtools-mcp | Apache-2.0 |

### security

| Plugin | Skills | From | License |
|---|---|---|---|
| `security` | skill-inspector | NVIDIA/SkillSpector | Apache-2.0 |

### documents

| Plugin | Skills | From | License |
|---|---|---|---|
| `document-skills` | docx, pdf, pptx, xlsx | anthropics/skills | Apache-2.0 |

### productivity

| Plugin | Skills | From | License |
|---|---|---|---|
| `productivity` | memory-management, start, task-management, update | Claude account: anthropics/knowledge-work-plugins | Apache-2.0 |
| `desktop-commander` | ai-tools-setup, computer-health-check, desktop-commander-overview, knowledge-base, obsidian-vault, terminal | Claude account: Desktop Commander | not stated |

### microsoft

| Plugin | Skills | From | License |
|---|---|---|---|
| `microsoft-docs` | microsoft-code-reference, microsoft-docs, microsoft-skill-creator | Claude account: MicrosoftDocs/mcp | CC-BY-4.0 |

### writing-style

| Plugin | Skills | From | License |
|---|---|---|---|
| `caveman` | 22 skills | JuliusBrussee/caveman | Apache-2.0 / MIT |
| `caveman-lite` | caveman | Claude account: akramsystems/caveman (renamed from caveman) | MIT |
| `humanizer` | humanizer | blader/humanizer | MIT |
| `watermarks-remover` | clean-user-facing-text, remove-ai-marks | Claude account: watermarks-remover contributors | MIT |

### plugin-tools

| Plugin | Skills | From | License |
|---|---|---|---|
| `skill-creator` | skill-creator | Claude account: anthropics/claude-plugins-official | Apache-2.0 |
| `cowork-plugin-management` | cowork-plugin-customizer, create-cowork-plugin | Claude account: anthropics/knowledge-work-plugins | Apache-2.0 |

These are frozen copies: a plugin only changes here when its folder under `plugins/` is replaced with a newer copy.

Plugins marked "Claude account" are copies of the ones the desktop app loads for my account; installing them here makes them work in the terminal and VS Code too. On a machine where the desktop app already loads them, install them from here only if you want them outside the app: in the app they would load twice. Several of them (engineering, design, productivity, figma, microsoft-docs, chrome-devtools-mcp, desktop-commander) add MCP servers; the connector ones (Slack, Asana, Notion, ...) ask you to sign in before they work.

## Maintaining this repo

`marketplace.json` and this README are generated from the `CATALOG` list in `scripts/build_marketplace.py`. Don't edit them by hand.

- Add a plugin: copy its folder to `plugins/<category>/<name>`, add a line to `CATALOG`, then run `py scripts/build_marketplace.py`.
- Refresh a vendored plugin: replace its folder, then run `py scripts/build_marketplace.py <name>` so it also takes the newer upstream catalog entry. Its upstream marketplace must be added on this machine.
- Run `claude plugin validate .` before committing.

`.gitignore` keeps chrome-devtools-mcp's source and tests out of the repo: its server runs from npm (`npx chrome-devtools-mcp@<version>`). `.gitattributes` keeps impeccable's Windows launcher at CRLF line endings.

## Not in this repo

`anthropic-skills`: the desktop app's own built-in skills (browser, computer use, artifacts), which only work inside the app.
