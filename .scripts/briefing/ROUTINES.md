# Scheduled routine configurations

Two cloud routines, ready to create. I could not create them myself: the
auto-mode permission classifier denied `RemoteTrigger` create in this session.

Create them by running `/schedule` in an interactive session and pasting the
bodies below, or by approving the `RemoteTrigger` calls when asked.

## Before either goes live: prove Microsoft 365 works

Both routines read Outlook, Teams and the M365 calendar. That connector is
attached to the working Support Dashboard routine, but no run has ever called
it, so it is unproven. Run the probe first (config C below) and read its reply.
If Outlook or Teams come back empty or error, both routines will produce
confident, empty reports.

Shared values:

- environment_id: `env_011111111111111111111117`
- Microsoft_365: `8cecbdba-5b1b-460d-9628-d7da0b1a785a` / `https://microsoft365.mcp.claude.com/mcp`
- ClickUp: `13d6e56c-9128-4f8b-930a-7330c3b49c44` / `https://mcp.clickup.com/mcp`
- Intercom: `5680b777-9eae-47e7-84fb-f54e53ed0eb5` / `https://mcp.intercom.com/mcp`
- Priority feed artifact: https://claude.ai/artifact/4DAmnf1bBqwiqZmYcsoQ2E

Times are SAST (UTC+2). Cron is UTC, set a few minutes early because the
scheduler adds its own delay.

---

## A. Friday 2pm week review

- Cron: `53 11 * * 5` (13:53 UTC+2 Friday, lands about 14:00)
- Connectors: Microsoft_365, ClickUp, Intercom
- Model: claude-sonnet-5-5

Prompt:

> Produce Chess's Friday week-in-review for the week ending today. Work
> unattended: make reasonable choices, never ask questions, and deliver the
> result with SendUserMessage.
>
> Cover three things, in this order.
>
> 1. WHAT SHIPPED. Use ClickUp to find work completed or closed in the last 7
> days. Group by what it means for the business, not by board. Name the people
> who did it.
>
> 2. MAJOR DECISIONS. Read Outlook mail and Teams messages from the last 7 days
> and pull out decisions that were actually made: a direction set, a date
> agreed, a trade-off accepted, an approval given. Quote the sentence that
> settled it and say who decided and where. Skip chatter and status pings. Also
> include decisions recorded in ClickUp comments.
>
> 3. NEXT WEEK. List what is already committed: ClickUp tasks due or in
> progress, and meetings in next week's calendar. Flag anything that looks at
> risk and say why.
>
> RULES. Base every statement on something you actually read, and attribute it.
> If a source returns nothing or errors, say so plainly in a short "could not
> check" line rather than treating it as an empty week. Never invent a decision
> or a shipped item. Keep it tight: a senior reader should get the picture in
> two minutes. Use en dashes, never em dashes.

---

## B. 7am morning briefing

- Cron: `51 4 * * 1-5` (06:51 UTC+2 weekdays, lands about 07:00)
- Connectors: Microsoft_365, ClickUp
- Model: claude-sonnet-5-5

Prompt:

> Produce Chess's morning briefing for today. Work unattended: make reasonable
> choices, never ask questions, and deliver the result with SendUserMessage.
>
> 1. TODAY'S MEETINGS. Read today's calendar from Microsoft 365. For each
> meeting give the time, title and attendees. Then add the context that makes
> it useful: search Outlook mail and Teams for recent threads with those
> attendees or on that subject, and summarize what was last said, what was
> promised, and anything still open. Put the context under each meeting.
>
> 2. TOP 3 TASKS. Read the priority feed at
> https://claude.ai/artifact/4DAmnf1bBqwiqZmYcsoQ2E with the Artifact tool
> (action "read"). It lists Chess's open P0 and P1 tasks, highest priority
> first, exported from his vault. Take the first 3 and present them as today's
> focus. Check the "exported" timestamp on that page: if it is not from the
> last 48 hours, say the list may be stale and give the timestamp.
>
> RULES. State today's date at the top. Use absolute dates and day names, never
> "tomorrow". Verify each calendar event's date matches today and drop any that
> do not. If a source returns nothing or errors, say which one and what you
> could not check; never present an empty calendar as a free day. Base every
> piece of context on something you read. Keep it scannable. Use en dashes,
> never em dashes.

---

## C. Capability probe (run this first, once)

- run_once_at: a few minutes in the future, RFC3339 UTC
- Connectors: Microsoft_365, ClickUp

Prompt:

> CAPABILITY PROBE ONLY. Do no real work and write no report. Find out which
> tools actually return data, then say so plainly.
>
> First: list every tool available to you whose name contains Microsoft,
> Outlook, Teams, mail, or calendar. Include that list verbatim.
>
> Then attempt each check and record the exact outcome (data returned / empty /
> tool missing / auth error):
> 1. CALENDAR: events for today and tomorrow. Count, plus up to 3 titles and times.
> 2. MAIL: inbox messages from the last 2 days. Count, plus up to 3 subjects.
> 3. MAIL SEARCH: search mail for "Shoprite". Does it work? Count.
> 4. TEAMS CHATS: recent chats. Count and senders.
> 5. TEAMS CHANNELS: teams and channels visible. Counts.
> 6. CLICKUP: list workspaces and name them.
>
> RULES: name the exact tools you called, quote any error text, never invent a
> result, and say plainly if a tool is missing. Finish with a table:
> capability | works? | tool used | notes. Send it with SendUserMessage.

---

## Keeping the priority feed fresh

`.scripts/briefing/export_priorities.py` reads `03-Tasks/Tasks.md` and writes
`System/.dex/priorities.json`. Priority comes from the `## P0`/`## P1` headings;
blocked `[b]` tasks are excluded.

Publishing that JSON to the artifact needs the Artifact tool, which a shell
script cannot call. So the snapshot does not refresh itself. Until that is
solved, ask Claude to "refresh my priority feed" when the task list changes.
The briefing checks the timestamp and will tell you when the list is stale, so a
missed refresh shows up rather than passing silently.
