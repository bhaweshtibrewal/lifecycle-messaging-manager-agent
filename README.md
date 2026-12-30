<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Lifecycle Messaging Manager Agent: Writes the status-led and re-engagement messages that move a person from drop-off to done. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Lifecycle Messaging Manager Agent: AI lifecycle messaging writer

<h3>Stop reminders that sound like threats, come too fast or promise to stop for ever.</h3>

Works in Claude Code, ChatGPT, Gemini, Codex, Cursor and GitHub Copilot.

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.4.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/lifecycle-messaging-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of drip_check.py: a reminder drip is stopped for a threat, crowded steps and a false opt-out promise, then a rewrite passes." width="100%"></picture></p>

</div>

**Lifecycle Messaging Manager Agent** is a free, open-source AI agent skill. It writes the status-led and re-engagement messages that move a person from drop-off to done. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A reply stops the follow-ups</h3>

<img align="right" src="assets/row-1.svg" alt="A reply stops the follow-ups: quoted from the worked example" width="470">

Each cadence ends the moment the person answers, and each message has a local-language twin.

<br clear="all">

<h3>One link per message</h3>

<img align="right" src="assets/row-2.svg" alt="One link per message: quoted from the worked example" width="470">

The check counts calls to action, so a message with two links is sent back for one fix.

<br clear="all">

<h3>Quiet customers get a slow series</h3>

<img align="right" src="assets/row-3.svg" alt="Quiet customers get a slow series: quoted from the worked example" width="470">

Customers who bought once and went quiet hear from you at set gaps, never daily.

<br clear="all">

**What it won't do:** deciding who enters which programme or testing templates (use the [Demand Generation Manager Agent](https://github.com/bhaweshtibrewal/demand-generation-manager-agent)) or a note to one named account (use the [Customer Success Manager Agent](https://github.com/bhaweshtibrewal/customer-success-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

- Maps each status in a journey to at most one message, channel and action.
- Writes one cadence per journey stage (viewed, started, submitted, cancelled, quoted but not paid) that stops on a reply or "not interested".
- Sends exactly one email and its chat twin to people who said "maybe later" and then went quiet.
- Builds the existing-customer segment matrix: a short series per segment plus one periodic message, no pitch for repeat customers.
- Sizes copy per channel: chat short enough to clear the fold with quick replies and no footer, email with one button and the legal footer.
- Writes a local-language variant of every message as well as English.
- Separates required notices from optional re-engagement so nothing repeats.
- Writes honest opt-out replies that promise only what is true.
- Ships `scripts/drip_check.py` to check gaps, calls to action, length, rejection words and opt-out wording.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/lifecycle-messaging-manager-agent
cd lifecycle-messaging-manager-agent/examples
python3 ../skills/lifecycle-messaging-manager-agent/scripts/drip_check.py drip.csv
python3 ../skills/lifecycle-messaging-manager-agent/scripts/drip_check.py drip-fixed.csv
```

</details>

## What the script does not see

`drip_check.py`: It does not see opt-in records, quiet hours, template approval or a link written without http or www.
The rejection and opt-out checks know English words only.

## Quick install

```bash
npx skills add bhaweshtibrewal/lifecycle-messaging-manager-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add lifecycle-messaging-manager -- npx -y bhaweshtibrewal-crew --only lifecycle-messaging-manager-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/lifecycle-messaging-manager-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It reads your journey stages, opt-in records and existing messages, then asks which channels have proven opt-in. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/lifecycle-messaging-manager-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- Writing follow-ups for people who stopped midway through a journey.
- Writing a cadence for quotes that were never paid.
- Writing series for customers who bought once and went quiet.
- Mapping statuses to messages.
- Writing the same follow-ups in English and a local language.
- Softening reminders that feel pushy or writing opt-out replies.

## Example prompts

```text
Many applicants stop at the document upload step. Map our statuses to messages, plan a chat drip with three angles
plus an email fallback. Check it before we send anything.

Write one cadence for people who got a quote and never paid. Gaps of 1, 4 and 9 days. English and a local-language
variant. Stop on any reply.

Build the existing-customer segment matrix for a shop with new, one-time and repeat buyers. No pitch for repeat buyers.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Lifecycle Messaging Manager Agent is one folder in the open Agent Skills format (`skills/lifecycle-messaging-manager-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install lifecycle-messaging-manager-agent@bhaweshtibrewal` or copy `skills/lifecycle-messaging-manager-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/lifecycle-messaging-manager-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/lifecycle-messaging-manager-agent
mkdir -p ~/.agents/skills && cp -R lifecycle-messaging-manager-agent/skills/lifecycle-messaging-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Lifecycle Messaging Manager Agent?

Lifecycle Messaging Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It writes the status-led and re-engagement messages that move a person from drop-off to done.

### Is Lifecycle Messaging Manager Agent a Claude skill?

Yes. Lifecycle Messaging Manager Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Lifecycle Messaging Manager Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Lifecycle Messaging Manager Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/lifecycle-messaging-manager-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Lifecycle Messaging Manager Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Lifecycle Messaging Manager Agent installed?

Run `npx skills add bhaweshtibrewal/lifecycle-messaging-manager-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Lifecycle Messaging Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install lifecycle-messaging-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/lifecycle-messaging-manager-agent
/plugin install lifecycle-messaging-manager-agent@lifecycle-messaging-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/lifecycle-messaging-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/lifecycle-messaging-manager-agent
cp -R lifecycle-messaging-manager-agent/skills/lifecycle-messaging-manager-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/lifecycle-messaging-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/lifecycle-messaging-manager-agent/SKILL.md  the workflow (Agent Skills format)
AGENTS.md                         the same workflow for other agents
skills/lifecycle-messaging-manager-agent/references/   status map, drip angles, opt-out patterns
skills/lifecycle-messaging-manager-agent/scripts/drip_check.py   drip plan check
tests/                            plain-assert tests (python3 tests/run_all.py)
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/lifecycle-messaging-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Lifecycle Messaging Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
