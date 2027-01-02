# Changelog

All notable changes to Lifecycle Messaging Manager Agent are listed here. Versions follow semantic versioning.

## v0.5.5

- Fixed: a saved answer from `.crew/` won over an option that you typed in its short form. Typing the start of an option now counts the same as typing it in full.

## v0.5.4

Look at messages you prepared with your own cadence file: a placeholder or a step could be wrong in them.

- Fixed: `today.py` left a placeholder such as {first name} or {{name}} in a finished message. It is now filled from that column. What cannot be filled makes the row NEEDS A LOOK.
- Fixed: `today.py` took the steps of your own cadence in the order of the file. It now goes by the step number.
- Fixed: `today.py` stopped with a crash on a file with old Mac line ends and when the folder for `--save` is not there.
- Fixed: `drip_check.py` said "0 problems" when a comma without quotes had moved the cells of a row. The row is now named.
- Fixed: `drip_check.py` did not compare the gaps when the drip name was written in two ways or left empty after the first step.
- Fixed: `drip_check.py` now reads files with semicolons, as `today.py` does.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Lifecycle Messaging Manager: a follow-up for everyone who went quiet". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

Look at messages you prepared with `today.py` v0.5.0 when your list has commas inside a cell.

- Fixed: a comma without quotes, for example "chairs, no" in `thing`, moved every later cell by one. Somebody who had said stop could get a finished message. A row with more or fewer cells than the header is now NEEDS A LOOK, and nobody with that id is written to in this run.
- Fixed: "one message a day" counted only inside one run. When `last_sent` says that a message went out today, the other cases of that person wait for tomorrow.
- Fixed: `A1` and `a1` are the same id, also for a stop.
- Fixed: a cell with a line break could add a line such as `Bcc:` to a message, and a message that began like a spreadsheet formula was saved as one.
- A row that lost a cell in one place and gained one in another looks complete. The script cannot see that.

## v0.5.0

- New: `references/cadences.csv` and `cadences.md`: six default cadences with 17 finished messages, days, channels and what ends them. Before, the agent asked you for the days.
- New: `scripts/today.py` turns a spreadsheet of people into today's list with each finished message. Who answered, said stop or never agreed gets nothing. A word it does not know counts as stop. It never sends. Tests and an invented list included.
- New: which steps count as marketing on WhatsApp by Meta's own examples, and what Stripe and Shopify send already. Read on 31 December 2026.
- Changed: one person is the default. `SKILL.md` is shorter.
- Removed: `references/status-map-template.md`.

## v0.4.1

- Fixed: a message on WhatsApp or SMS was never checked for length. Both are now, and any other channel name is reported instead of passed.
- Fixed: a row with an empty message passed. It is reported now.
- Fixed: "Day 1", a missing cell or a file saved by Excel as "CSV UTF-8" crashed the script. "Day 1" is read as 1, and a day that is no number is reported.
- Fixed: the same link in the message and in the `cta` column counted as two calls to action. A link that starts with www counts now.
- Fixed: a promise such as "never hear from us" was missed when it wrapped over a line.
- Fixed: a file with no rows gave "0 message(s), 0 problem(s)" and exit 0. It is an error now (exit 2), and so is a missing column.
- `SKILL.md` and the README now say what the script does not see.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- `references/whatsapp-and-sms.md`: the WhatsApp and SMS rules this job needs, from the official sources with the date they were read. The workflow links it.
- The skill description uses more of the words people say for this job, so an agent finds it for an everyday request.
- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `lifecycle-messaging-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
