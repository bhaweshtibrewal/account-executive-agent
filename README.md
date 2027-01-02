<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Account Executive Agent: See what a discount really costs you and what to ask for in return. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Account Executive: walk into every deal knowing your next move

AI agent skill for any AI assistant or agent.

<h3>See what a discount really costs you and what to ask for in return.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/account-executive-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of price_trade.py: the discount a buyer asks for, what it costs in profit and the counter-offers that leave the most for you." width="100%"></picture></p>

</div>

**Account Executive Agent** is a free, open-source AI agent skill. It writes call briefs, exact call notes, same-day follow-ups, one-page trial proposals and sourced answers to buyer questions for a person to use. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A follow-up in the buyer's own words</h3>

<img align="right" src="assets/row-1.svg" alt="A follow-up in the buyer's own words: quoted from the worked example" width="470">

It takes the sentence the buyer said and builds the mail around it, with one next step.

<br clear="all">

<h3>It holds the proposal until it is time</h3>

<img align="right" src="assets/row-2.svg" alt="It holds the proposal until it is time: quoted from the worked example" width="470">

A good total is not enough. Until the person who decides is on board, it asks for that call instead.

<br clear="all">

<h3>A page for each person who has a say</h3>

<img align="right" src="assets/row-3.svg" alt="A page for each person who has a say: quoted from the worked example" width="470">

Finance, operations, procurement and the daily user each get the part that matters to them.

<br clear="all">

<h3>Win back accounts that never started</h3>

<img align="right" src="assets/row-4.svg" alt="Win back accounts that never started: quoted from the worked example" width="470">

It plans the touches, names the next step in each one and stops when someone replies.

<br clear="all">

**What it won't do:** first cold emails (use the [Sales Development Representative Agent](https://github.com/bhaweshtibrewal/sales-development-representative-agent)) or technical demos (use the [Sales Engineer Agent](https://github.com/bhaweshtibrewal/sales-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**A buyer asks for a discount. What does it cost you, and what do you ask for in return?** Give it four numbers:

```text
$ python3 scripts/price_trade.py --list 2400 --floor 1900 --cost 400 --ask 1700 --trades scripts/trades.csv
THE ASK   1,700 against a list price of 2,400: 29.2% off.
THE COST  Profit falls from 2,000 to 1,300 a deal. You need 16 deals at this price to earn what 10 earn at list.
ANSWER    Below your floor. Do not agree to it. The floor stays between you and this screen.
```

Run it inside `skills/account-executive-agent/`. Then it sorts your offers by what is left for you, with
the worth of a case study or a second year counted in money and a smaller package beside them. In the sample a case study at
2,280 leaves more than the list price with nothing. It warns about small yeses that break the floor together and drafts the reply. Eight common objections have a ready answer, from "too expensive" to "I have to ask my boss".

The Account Executive agent prepares every step of a deal so a person can run it well.

1. **Call brief.** One page the day before, after a pre-call research checklist: what we know, what to ask, what to
   show and what not to say.
2. **Qualification scorecard.** A default S1 to S6 scorecard that rises only on the buyer's own words.
3. **Call notes.** The buyer's exact words, with your own reading marked.
4. **Follow-up.** A short same-day draft with one next step and a date.
5. **Trial proposal.** One page with success criteria in the buyer's words, a mutual action plan and an honest list
   of what is not promised.
6. **Deal stages.** Replied to won, lost or parked, each with the evidence needed to move.
7. **Price and objections.** Eight replies, plus a script that turns a discount into its real cost and its trades.
8. **Answer table.** Sourced answers to common buyer questions, each with the condition that keeps it true.
9. **Outcome and lost notes.** Both sides' verdicts after a trial, or the reasons in their words when a deal stops.
10. **Buying-role pieces.** One page or less for each person in the buying company, every fact sourced.
11. **Buyer-evidence list.** Counts by organisation type from the CRM, recomputable, with no customer identifiable.
12. **Reactivation play.** A named rep, email then chat, for accounts that were set up but never started.

A fully worked invented deal ships in `references/worked-example.md`. It writes Markdown files in your project. A
person leads each call and sends each message.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/account-executive-agent
cd account-executive-agent/skills/account-executive-agent
python3 scripts/price_trade.py --list 2400 --floor 1900 --cost 400 --ask 1700 --trades scripts/trades.csv | head -10
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/account-executive-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only account-executive-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/account-executive-agent.md`, gives you a first result from what you pasted and then asks at most 3 short questions with
defaults: your list price, your floor and what a deal costs you. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/account-executive-agent/SKILL.md` plus 7 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers, customers or quotes.
- You draft. A person speaks on calls and sends every message.
- Quote only the list price or a price that `scripts/price_trade.py` printed above the floor. The floor never goes in a draft.
- A lower price always buys something back. No trade, no discount.
- Do not commit to features, ship dates, certifications or untested integrations.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Brief me for tomorrow's call with this prospect."
- "Here are my call notes. Draft the follow-up."
- "They say it is too expensive and want 30 percent off. What do I answer?"
- "Write a one-page trial proposal for this account, with a mutual action plan."
- "They asked whether we train models on their data. What do we answer?"
- "Which stage is this deal in, and what evidence moves it?"
- "We lost this deal. Write the lost note."
- "Write one short page for each person in the buying committee."
- "These accounts were approved months ago and never started. Plan the reactivation."

## Example prompts

```text
Brief me for tomorrow's call with a mid-size logistics firm. Their research row is in crm/acct-014.md.

Here are my call notes: <paste>. Draft the follow-up and update the scorecard.

Write a one-page trial proposal for this account with a mutual action plan. We have no public pricing yet.

My list price is 2,400 a year, I would sign at 1,900 and it costs me 400 to serve. They asked for 1,700. Draft my reply.

This deal went quiet after the trial. Write the lost note and tell me what would reopen it.

Build a buyer-evidence list from this anonymised CRM pull: counts by organisation type with no names. Show the query.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Account Executive Agent is one folder in the open Agent Skills format (`skills/account-executive-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/account-executive-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install account-executive-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/account-executive-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only account-executive-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/account-executive-agent
mkdir -p ~/.agents/skills && cp -R account-executive-agent/skills/account-executive-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Account Executive Agent?

Account Executive Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It writes call briefs, exact call notes, same-day follow-ups, one-page trial proposals and sourced answers to buyer questions for a person to use.

### Does Account Executive Agent work with my AI assistant?

Yes. Account Executive Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Account Executive Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Account Executive Agent installed?

Run `npx skills add bhaweshtibrewal/account-executive-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Account Executive Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install account-executive-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/account-executive-agent
/plugin install account-executive-agent@account-executive-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/account-executive-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/account-executive-agent
cp -R account-executive-agent/skills/account-executive-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/account-executive-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/account-executive-agent/SKILL.md          the workflow (Agent Skills format)
skills/account-executive-agent/references/       playbooks, templates and checklists
AGENTS.md                         the same workflow for other agents
skills/account-executive-agent/scripts/   the script the skill runs, with sample data beside it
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
pip install skills-ref && agentskills validate skills/account-executive-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/account-executive-agent/issues/new?template=agent-got-it-wrong.yml&agent=Account%20Executive%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/account-executive-agent/edit/main/skills/account-executive-agent/SKILL.md), change it and press the green button. GitHub makes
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

Account Executive Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
