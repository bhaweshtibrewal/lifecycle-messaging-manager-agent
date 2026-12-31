<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Lifecycle Messaging Manager Agent: Know who to write to today and get each message finished. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Lifecycle Messaging Manager: a follow-up for everyone who went quiet

AI lifecycle messaging writer: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Know who to write to today and get each message finished.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/lifecycle-messaging-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of today.py on an invented list: four people get a message today, two need a look and one who answered gets none." width="100%"></picture></p>

</div>

**Lifecycle Messaging Manager Agent** is a free, open-source AI agent skill. It writes to people who stopped halfway, did not pay, tried or bought once: the days, the finished texts and the rule when to stop. It never sends. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A finished message, not a template</h3>

<img align="right" src="assets/row-1.svg" alt="A finished message, not a template: quoted from the worked example" width="470">

Days, channel and text are ready for six cases, from a quote without an answer to a basket left behind.

<br clear="all">

<h3>An unclear no counts as stop</h3>

<img align="right" src="assets/row-2.svg" alt="An unclear no counts as stop: quoted from the worked example" width="470">

A word it does not know is shown to you and nothing is written to that person.

<br clear="all">

<h3>Your present reminders, checked</h3>

<img align="right" src="assets/row-3.svg" alt="Your present reminders, checked: a captured run" width="470">

It finds steps that come too fast, a threat and a promise you cannot keep.

<br clear="all">

**What it won't do:** who enters which programme (use the [Demand Generation Manager Agent](https://github.com/bhaweshtibrewal/demand-generation-manager-agent)), cold outreach (use the [Outbound Automation Engineer Agent](https://github.com/bhaweshtibrewal/outbound-automation-engineer-agent)) or a note to one named account (use the [Customer Success Manager Agent](https://github.com/bhaweshtibrewal/customer-success-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**You always mean to follow up.** Put the people in a spreadsheet and get today's list with every message finished:

```text
$ python3 today.py people.csv --date 2027-01-14 --save send.csv
SEND TODAY: 4
  q2  quote: step 1 by email
  q4  quote: step 3 by email
NEEDS A LOOK: 2
  c2  stopped: 'please not' in stop is neither yes nor no: nothing is written
DO NOT WRITE: 1
  q3  quote: answered: write back yourself
```

Shortened, from the invented list in `examples/people.csv`. Six cases are ready: stopped halfway, quote without an answer, failed
payment, trial ending, bought once and basket left. 17 messages with days, channel and what ends them. The days are rules of thumb,
so measure your own. Who said stop, answered or never agreed gets nothing. It never sends and it cannot see your inbox.

1. **Six cadences.** Days, channel and finished text for each step. You change the words, not start from nothing.
2. **Today's list.** One row per person, one message a day at most, a payment before a tip.
3. **Who gets nothing.** Answered, finished, said stop or no consent. An unknown word counts as stop and is shown to you.
4. **Marketing or service.** Meta's own examples for WhatsApp, with the link. Read on 31 December 2026.
5. **What is sent already.** What Stripe and Shopify can do for you, so nobody gets it twice.
6. **The check.** Gaps, one request per message, length and words that hurt.
7. **The way out.** An opt-out reply that promises only what is true.

It writes messages, a list for today and checks. It never sends.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/lifecycle-messaging-manager-agent
cd lifecycle-messaging-manager-agent/examples
python3 ../skills/lifecycle-messaging-manager-agent/scripts/today.py people.csv --date 2027-01-14
python3 ../skills/lifecycle-messaging-manager-agent/scripts/drip_check.py drip.csv
```

</details>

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

You get a first result from what you paste or point at, before any question. Then the skill reads `.crew/profile.md` (shared
by every crew member) and `.crew/lifecycle-messaging-manager-agent.md` if they exist, asks at most 3 short questions with defaults and offers to
save the answers: which of the six cases it is, where the list of people is and which channels they agreed to. Skip any question, or say "reconfigure" later. No secrets are
stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/lifecycle-messaging-manager-agent/SKILL.md` plus 7 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown, one table of messages and two Python scripts (standard library, no network). No binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or quotes. An empty placeholder means the message does not go out.
- Consent for that channel, or no message. An email consent is not one for WhatsApp.
- An answer, a purchase or a stop ends it the same day. Unknown marks count as stop.
- A cart, a half-finished form and a renewal are marketing, also when they sound like service. Never word them as service to save money.
- One request per message, in the last lines. Never tell someone they were refused when they only stopped.
- No false countdown, no "last chance" that is not one. Promise "I will not write again" only if it is true.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Three people got a quote and never answered. What do I write, and when?"
- "People stop at the document upload step. Write the follow-ups."
- "A customer's card failed. Write the messages."
- "Who in this list should hear from me today?"
- "Our reminders feel pushy. Rewrite them."
- "Write the messages for customers who bought once and went quiet."
- "Write the opt-out reply."

## Example prompts

```text
I am a gardener and three quotes got no answer. Give me the messages with days, in my tone: short and friendly.
Here is people.csv. Who gets a message today? Show me the ones you are not sure about.
Many applicants stop at the document upload. Write a chat and email cadence and check it before I use it.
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

Lifecycle Messaging Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It writes to people who stopped halfway, did not pay, tried or bought once: the days, the finished texts and the rule when to stop. It never sends.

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
skills/lifecycle-messaging-manager-agent/SKILL.md          the workflow (Agent Skills format)
skills/lifecycle-messaging-manager-agent/references/       tables, templates and the worked example
skills/lifecycle-messaging-manager-agent/scripts/          the scripts the skill runs
examples/                         files to try the scripts on
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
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

<details>
<summary><b>More</b></summary>

## What the script does not see

`today.py`: It does not see replies in your inbox, the time of day where people live or whether WhatsApp approved a template.
`drip_check.py`: It does not see opt-in records, quiet hours, template approval or a link written without http or www.
The rejection and opt-out checks know English words only.

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/lifecycle-messaging-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Lifecycle%20Messaging%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/lifecycle-messaging-manager-agent/edit/main/skills/lifecycle-messaging-manager-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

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
