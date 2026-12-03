# claude-skills

My Claude Code plugins and skills, copied into one private plugin marketplace so any laptop can install the same set straight from GitHub.

## Install on a new laptop

Sign in to GitHub once (the repo is private): `gh auth login`, or let Git Credential Manager prompt on first use. Then:

```powershell
claude plugin marketplace add <your-github-username>/claude-skills
claude plugin install my-skills@claude-skills
claude plugin install superpowers@claude-skills
claude plugin install document-skills@claude-skills
claude plugin install caveman@claude-skills
claude plugin install ui-ux-pro-max@claude-skills
claude plugin install emil@claude-skills
claude plugin install taste-skill@claude-skills
```

Inside a Claude Code session the same works as `/plugin marketplace add ...` and `/plugin install ...`.
Update later with `claude plugin marketplace update claude-skills`.

Skills in `my-skills` are namespaced, e.g. `/my-skills:cafe`.

## What's inside

| Plugin | Contents | Copied from | License |
|---|---|---|---|
| `my-skills` | 67 design styles, web-design-guidelines, playwright-cli, skill-inspector | bergside/awesome-design-skills, vercel-labs/agent-skills, microsoft/playwright-cli, NVIDIA/SkillSpector | per source repo |
| `superpowers` | 7.0.1 | obra/superpowers | MIT |
| `document-skills` | xlsx, docx, pptx, pdf | anthropics/skills | Apache-2.0 |
| `caveman` | 4.0.1 | JuliusBrussee/caveman | Apache-2.0 / MIT |
| `ui-ux-pro-max` | 2.15.0 | nextlevelbuilder/ui-ux-pro-max-skill | MIT |
| `emil` | f2a50de | emilkowalski/skills | MIT |
| `taste-skill` | 2.5.1 | Leonxlnx/taste-skill | MIT |

These are frozen copies: they don't follow upstream updates until the folder under `plugins/` is replaced with a newer copy.

## Not in this repo

- Plugins that come with the Claude account (ponytail, engineering, design, figma, ...): they appear after signing in to the desktop app.
- Command-line tools some skills call: `skillspector` (skill-inspector), `playwright-cli` (playwright-cli), Node 22+ and Chrome (taste-skill). Install those per laptop.
