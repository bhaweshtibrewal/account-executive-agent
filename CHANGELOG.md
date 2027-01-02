# Changelog

All notable changes to Account Executive are listed here. Versions follow semantic versioning.

## v0.6.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.2

- The page has a new title: "Account Executive: walk into every deal knowing your next move". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.1

- Fixed: with the bundled `trades.csv` and a deal of 1,500, `price_trade.py` offered a "smaller package" at 1,700 as the best offer. A package that costs as much as the list price or more is named as NOT THIS and never offered.
- New: a line says that the numbers in the bundled file were set for a deal of 2,400 when yours is another one.

## v0.6.0

- New: `price_trade.py` sorts offers by what is left for you, not by the highest price. `trades.csv` takes `worth_to_you`: a case study, cash up front or a second year now counts in money. An empty one is named and counts as zero. Files without the new columns work as before.
- New: a smaller package with its own price and the work it saves you stands beside the discounts, with a warning when it leaves too little.
- `references/price-and-objections.md` has the three small sums for what a trade is worth.

## v0.5.0

- New: the price talk. `references/price-and-objections.md` has eight objections, each with what it often means, the
  question to ask back, a reply under 60 words and the point to walk away.
- New: `scripts/price_trade.py` shows what a discount costs in extra deals, which offers stay above your floor and which
  small yeses break it together. Tests included.
- Changed: a founder who sells alone is the default. The agent now answers price questions from your own numbers. Before,
  it passed them to "the owner".
- `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `account-executive-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
