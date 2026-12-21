<p align="center">
  <img src="docs/assets/cover.jpg" alt="Isometric workbench in graphite and amber: a terminal, modules snapping together and a finished product at the end of the line." width="1600" />
</p>

# Vibe Project

**You state the goal. The AI delivers it done, reviewed and tested.**

A skills marketplace for Claude, made for people who build with AI. Type `/vp-` and they all show up: each
skill is a complete way of working, with the steps in the right order and the guardrails that prevent rework.

<p align="center">
  <a href="README.md"><strong>Leia em português</strong></a>
  &nbsp; · &nbsp;
  <strong>Claude Code</strong> + <strong>claude.ai</strong> · <a href="LICENSE"><strong>MIT</strong></a> · free
</p>

---

## What's inside

| Skill | Commands | What it does |
|---|---|---|
| **vp-design-system** | `create` · `mirror` | Builds the project's design system as an HTML page (colors, fonts, logos, components, light and dark) or mirrors a reference site |
| **vp-brand-engine** | `/vp-brand-engine` | Turns your design system ZIP into a brand skill (`[brand]-brand`) the AI uses in every piece. Run vp-design-system first |
| **vp-ail** | `/vp-ail` · `check` · `update` | Business frameworks for offer, pricing, leads, copy, retention and positioning, as mission cards, without the books' text |
| **vp-traffic** | `analyze` · `run` · `weekly` · `signal` · `takeover` · `update` | Meta paid traffic from plan to daily run: diagnosis, logged runs with a budget ceiling, weekly funnel review, pixel audit and local business |
| **vp-checkup** | `/vp-checkup` | 15 questions and a 9-page PDF: how much value your agency returns for each dollar it charges |
| **vp-bootstrap** | `/vp-bootstrap <idea>` | Starts a Next.js project with Supabase, Tailwind and shadcn/ui, validated env, logger, RLS and the docs that guide the AI |
| **vp-execute** | `/vp-execute <goal>` | Goes from goal to tested delivery: short brainstorm, plan in `plan.md`, execution with subagents, 5 reviews and a final report |
| **vp-design-fix** | `/vp-design-fix <target>` | Reviews and fixes the design of what changed, stress-tests with extreme data and hands over screenshots at 1440, 390 and 360 |
| **vp-quality-gates** | `report` · `install` · `split` · `burn` | Measures code health and installs lint gates: 350-line file limit, no stray `console`, no direct database access from screens |
| **vp-security-audit** | `audit` · `plan` · `fix` · `verify` | Security audit with proof, severity and minimal fix; Supabase checks and a section for US health apps (HIPAA) |
| **vp-app-approval** | `meta` · `google` · `both` · `resume` | Takes your app through Meta App Review and Google OAuth verification: English copy, settings and video scripts |
| **vp-social-profile** | `/vp-social-profile` | Rules to build and maintain an Instagram and Facebook profile: bio, 3:4 grid with a mock before posting, captions, highlights and upkeep |
| **vp-usage** | `--days` · `--sessions` · `--months` | What your Claude Code tokens cost: per day, per session and per month, in dollars |
| **vp-call** | `daily` · `weekly` · `monthly` · `quarterly` | Meetings between whoever orchestrates a team of agents and the Heads: daily, weekly, monthly and quarterly |

**English commands, Portuguese too.** Every command is in English by default (`/vp-traffic analyze`). When a
skill has commands, it also ships the full set in Portuguese (`/vp-traffic analisar`), never mixed. Every skill
understands requests in either language and answers in yours. The detailed guides live in the
[Portuguese README](README.md).

**Where to start (order of use):** vp-ops-engine (exclusive), logo (guidance: have a transparent PNG logo),
vp-design-system, vp-brand-engine, vp-sales-engine (exclusive), vp-business-engine (exclusive), vp-ail,
vp-traffic, vp-checkup. For app builders: vp-bootstrap, vp-execute, vp-design-fix, vp-quality-gates,
vp-security-audit, vp-app-approval; for management, vp-usage and vp-call. Exclusive skills are not in this repo: they go to subscribers of
the [Agência de Valor](https://agenciadevalor.com) Arsenal.

---

## Install

### Claude Code (terminal or editor)

Inside a Claude Code conversation:

```text
/plugin marketplace add robsonvleite/vibe-project
/plugin install vibe-project@vibe-project
```

Or from the terminal:

```bash
claude plugin marketplace add robsonvleite/vibe-project
claude plugin install vibe-project@vibe-project
```

It installs for all your projects; add `--scope project` to install only in the open one. Then type `/vp-`
and the skills appear (the full name, `/vibe-project:vp-execute`, also works).

### claude.ai (browser and app)

1. Download the ZIPs from [Releases](https://github.com/robsonvleite/vibe-project/releases/latest), one per skill.
2. Open **Settings > Skills** and upload each ZIP.
3. Type `/vp-` and they show up.

They all work best in Claude Code, where the AI reads your project, runs commands and opens a test browser.

### Update

```bash
claude plugin marketplace update vibe-project
claude plugin update vibe-project@vibe-project
```

Then restart Claude Code. On claude.ai, download the new ZIP from Releases and upload it again.

---

## Examples

```text
/vp-execute add Stripe checkout to the pricing page
/vp-design-fix the new sale modal on mobile
/vp-quality-gates report
/vp-security-audit
/vp-bootstrap online booking for hair salons: clients pick a time, the salon confirms in the dashboard
/vp-design-system create
/vp-brand-engine
/vp-ail check <paste your offer>
/vp-checkup
/vp-app-approval meta
/vp-traffic signal audit the pixel: last 14 days of events and which event we can optimize for
/vp-usage --days 14
/vp-call daily
/vp-social-profile restructure our Instagram grid
```

Commit, push, deploy, mass sends and deleting data always wait for your ok.

---

## Inspiration

vp-quality-gates, vp-security-audit and vp-bootstrap started from the ideas in the
[Vibe Coding Toolkit](https://github.com/soumatheusgomes/vibe-coding-toolkit) by Matheus Gomes (MIT license),
rewritten from scratch as skills with our stack.

## License

[MIT](LICENSE). Use, adapt and share freely.

By **[@robsonvleite](https://instagram.com/robsonvleite)** (Robson V. Leite) ·
[YouTube](https://youtube.com/@robsonvleite) ·
[LinkedIn](https://linkedin.com/in/robsonvleite)
