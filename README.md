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
claude plugin install superpowers@claude-skills
claude plugin install knowledge-graph@claude-skills
claude plugin install browser-testing@claude-skills
claude plugin install security@claude-skills
claude plugin install document-skills@claude-skills
claude plugin install caveman@claude-skills
```

Update later with `claude plugin marketplace update claude-skills`. Skills are namespaced by plugin, e.g. `/design-styles:cafe`.

Some skills call a command-line tool that each laptop installs once:

| Plugin | Tool | Install |
|---|---|---|
| knowledge-graph | `graphify` | `uv tool install graphifyy` |
| browser-testing | `playwright-cli` | `npm install -g @playwright/cli@latest` |
| security | `skillspector` | `uv tool install --python 3.13 git+https://github.com/NVIDIA/SkillSpector.git` |
| taste-skill | Node 22+, Chrome | `winget install OpenJS.NodeJS.LTS` |

## Plugins by category

### design

| Plugin | Skills | From | License |
|---|---|---|---|
| `design-styles` | 67 skills | bergside/awesome-design-skills | MIT |
| `web-design` | web-design-guidelines | vercel-labs/agent-skills | MIT |
| `ui-ux-pro-max` | banner-design, brand, design, design-system, slides, ui-styling, ui-ux-pro-max | nextlevelbuilder/ui-ux-pro-max-skill | MIT |
| `emil` | 21 skills | emilkowalski/skills | MIT |
| `taste-skill` | taste-skill | Leonxlnx/taste-skill | MIT |

### engineering

| Plugin | Skills | From | License |
|---|---|---|---|
| `superpowers` | 15 skills | obra/superpowers | MIT |
| `knowledge-graph` | graphify | Graphify-Labs/graphify | Apache-2.0 |

### testing

| Plugin | Skills | From | License |
|---|---|---|---|
| `browser-testing` | playwright-cli | microsoft/playwright-cli | Apache-2.0 |

### security

| Plugin | Skills | From | License |
|---|---|---|---|
| `security` | skill-inspector | NVIDIA/SkillSpector | Apache-2.0 |

### documents

| Plugin | Skills | From | License |
|---|---|---|---|
| `document-skills` | docx, pdf, pptx, xlsx | anthropics/skills | Apache-2.0 |

### writing-style

| Plugin | Skills | From | License |
|---|---|---|---|
| `caveman` | 22 skills | JuliusBrussee/caveman | Apache-2.0 / MIT |

These are frozen copies: a plugin only changes here when its folder under `plugins/` is replaced with a newer copy.

## Not in this repo

Plugins that come with the Claude account (ponytail, engineering, design, figma, ...) load in the desktop app after signing in.
