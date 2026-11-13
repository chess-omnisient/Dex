---
name: comms-wrap-up-custom
description: Prepares the Sprint Product Release Comms Wrap-Up deck – the end-of-sprint session that reviews action items from last time, confirms what's rolling to the next sprint, assigns AM execution owners for client notifications, and locks final comms status for major/minor/patch releases. Pulls from the ClickUp Release Communications Board and the prior sprint's deck, then generates a sprint-named HTML file and PDF.
---

# Comms Wrap-Up

Prepares the **Sprint Comms Wrap-Up** deck – the companion session to `/comms-way-forward-custom`, run near the end of the sprint to close the loop: revisit last session's action items, confirm what rolls to the next sprint, lock in AM execution owners for client-facing notifications, and finalize comms status across major/minor/patch/hotfix releases.

Unlike the way-forward deck (fully derived from ClickUp), several slides here are meeting-driven – action item feedback, agenda, and AM Actions details come from the live session, not a task field. This skill gathers that from the user, pulls the release tables from ClickUp for the rest, and assembles the full deck.

## Usage

```
/comms-wrap-up-custom --sprint 7 --window "July 2026 Window – Sprint 7, release 6 August"
/comms-wrap-up-custom --sprint 7 --window "July 2026 Window – Sprint 7, release 6 August" --session-date "28 July 2026"
```

**Flags:**
- `--sprint <N>` – sprint number being wrapped up, required (e.g. `7`)
- `--window "<name>"` – release window name exactly as it appears in ClickUp, required
- `--session-date "<date>"` – date of the wrap-up session; defaults to today if omitted

---

## Step 1 – Resolve sprint metadata

Parse flags. Set:
- `SPRINT_NUM` = the number from `--sprint`
- `NEXT_SPRINT` = `SPRINT_NUM + 1`
- `SPRINT_LABEL` = "Sprint {N} 2026" – used in `slide-section-label` on data slides
- `WINDOW_NAME` = the full `--window` string, passed verbatim to ClickUp
- `SESSION_DATE` = `--session-date`, or today's date if omitted

If `--sprint` or `--window` is missing, report:

```
Usage: /comms-wrap-up-custom --sprint <N> --window "<ClickUp window name>"
Example: /comms-wrap-up-custom --sprint 7 --window "July 2026 Window – Sprint 7, release 6 August"
Both flags are required.
```

Abort.

---

## Step 2 – Pull last session's open items

**The board is the source of truth for what is still open, not the prior deck.** A deck records what
was *assigned* at the time; the board records what has happened since. Seeding the follow-up list from
the deck produces a slide full of items that were closed weeks ago.

**Step 2a – ask the board first.** Query list `901218643488` for the *previous* release window
(`WINDOW_NAME` minus one month – e.g. wrapping up the November window, ask for October), with
`include_closed: true` so you can tell open from closed:

```
clickup_filter_tasks(
  list_ids: ["901218643488"],
  custom_fields: [{field_id: "5ec0e701-fa08-4b95-bf24-8efa54a54c07",
                   operator: "=", value: "<previous window option id>"}],
  fields: ["status", "tags", "assignees", "date_closed", "date_updated"],
  include_closed: true
)
```

Tasks whose status is **not** `live`/closed are the real **Action Items Follow-Up** list. Expect a small
number – typically 1–3. Closed ones are *not* follow-ups; at most they become a "Closed out" note on
the Agenda slide.

**Step 2b – read the prior deck for wording only.** Find the most recent deck in
`sprint wrap up and way forward/` (prefer `sprint{N-1}-comms-wrap-up.html`, else
`product-release-comms-way-forward-sprint-{N-1}.html`) and use it to recover the *owner names and
phrasing* for the still-open items found in 2a, plus any explicitly rolled-forward items.

Do **not** import the deck's full "Action Items out of Sprint {N}" table as the follow-up list. That
table is the forward-looking set of actions assigned *for* the sprint being planned, not the set of
things still outstanding. Cross-check every row against 2a and drop any the board shows as closed.

If the board returns nothing for the previous window, say so and fall back to the deck, flagging that
the list is unverified:

```
No tasks found on the board for the previous window ("{PREV_WINDOW}").
Falling back to the prior deck for action items – these are unverified against the board.
```

Continue rather than aborting; Step 3 will confirm them interactively.

---

## Step 3 – Collect Action Items Follow-Up

Present the carried-over items (or, if none were found, ask the user to list them) and collect, for each one:
- **Feedback** – what happened since last session (1–3 sentences, names/owners inline in **bold**)
- **Status** – one of `In progress`, `To do`, `Done`, `On hold`, or `TBC – decision today`

Ask in one batch:

```
Action Items Follow-Up – Sprint {N}

For each item below, give me the feedback/update and current status
(in progress / to do / done / on hold / TBC):

  1. {owner} – {item name}
  2. {owner} – {item name}
  ...
```

Wait for the user's response before continuing.

---

## Step 4 – Confirm items rolling to Sprint {N+1}

Ask which items – from the Action Items Follow-Up list, or new items surfaced this sprint – are rolling forward, and for each, collect:
- **Feature / User Story** name + Platform/Data Product tag + client tag(s) if any
- **Type** – `Major` / `Minor` / `Patch` / `Hotfix`
- **Status** – usually `To do`
- **Decision** – the comms decision reached this session (e.g. "no client comms needed", "release notes only", "Intercom article required")

```
Which items are rolling into Sprint {N+1}, and what was decided on each
(comms scope, owner, whether client-facing)?
```

If the user says "closed out" for any item instead (fully resolved, no longer carried), collect it separately for the Agenda slide's "Closed out" note instead of the rollover table.

---

## Step 5 – AM Actions slides

Ask whether any items need a dedicated **AM Actions** slide – these are for client-facing notifications that need a named owner, explicit recipient list, and either an email template or messaging guidelines. Typical triggers: an automatic platform update that affects client integrations, or a client-approval-gated notification to third parties (e.g. banks).

```
Any items this sprint need a dedicated AM Actions slide (owner + recipients +
email template/messaging, beyond the standard release tables)?
```

For each one, collect:
- **Title** and one-line description of what's happening
- **Metadata strip** (3 cards): e.g. Release Date / Notification Deadline / Impacted Clients, or Drafted By / Target / Recipients – whichever trio fits
- Either:
  - **Owner cards** – one per AM: name, client, what they own, recipient To/Cc lists, plus an example email template, **or**
  - **Core messaging + stakeholder directory** – bullet list of approved talking points, plus a stakeholder box grouped by client tag with named contacts and a shared CC line
- Any **watchlist** note (amber `.note-box`) or **status** note (default `.note-box`) to close the slide

Skip this step silently if the user says none are needed.

---

## Step 6 – Pull release tables from ClickUp

Use `clickup_filter_tasks` on list **`901218643488`** (Release Communications Board), filtered by Release Window = `WINDOW_NAME`, same as `/comms-way-forward-custom`.

**Release Window is a dropdown, not free text.** Filter on the option id, not the window name string:

| Field | Field id |
|---|---|
| Release Window | `5ec0e701-fa08-4b95-bf24-8efa54a54c07` |
| Release Type | `5433b55a-54c6-4882-968a-8798b0db8414` |

Resolve the option id for `WINDOW_NAME` with `clickup_get_custom_fields(list_id: "901218643488")`
before filtering. The window options are plain months ("November 2026"), so a `--window` string like
"November 2026 Window - Sprint 11, release 26 November" must be matched to its month option.

**Custom fields are omitted unless you ask for them.** `clickup_filter_tasks` does not return custom
field values at all, and `clickup_get_task` returns `custom_fields_count: N` instead of the values
unless you pass `include: ["custom_fields"]`. An absent Release Type in a response means *you did not
request it*, never that the board is unset. If a type looks missing, re-read the task with
`include: ["custom_fields"]` before reporting a gap to the user.

Group by Release Type. Every type gets a home in the deck:

| Release Type | Where it goes |
|---|---|
| Major | Major Releases table |
| Minor | Minor Releases tables, split platform-wide vs client-specific |
| Patch / Hotfix | Patch & Hotfix Releases table |
| **Internal** | **Internal Releases slide** (see below) – never dropped, never in a client-facing table |
| Standard | Omit, unless the user says otherwise |

Build only the tables that have rows. A window with no Major and no Patch gets no Major or Patch slide;
do not emit an empty table.

### Internal releases (never silently dropped)

`Release Type = Internal` means no client-facing comms ship from that item. It does **not** mean the
item is irrelevant to the session: internal items usually carry a named internal comms task and are
exactly what the wrap-up needs to assign. Dropping them hides work the session exists to confirm.

Give them their own **Internal Releases** slide, placed after the client-facing tables, with a column
for the internal comms action. Resolve that action from the task's subtasks: a child named like
"Internal comms", "Internal facing comms", "Internal comms to {region}" is the owner action for that
row. Fetch it with `include: ["subtasks"]`. If an internal item has no such subtask, show the action
cell as "None yet" and list it under Decisions Outstanding rather than inventing one.

Keeping internal items in a Minor or Major table with only a badge is not acceptable – that is how
someone emails a client about a feature flag that is switched off.

**Watch for conflicting signals.** An item may be `Release Type = Internal` while its Release Comms
Description is written client-facing (common when a feature ships behind a flag that is off). Release
Type wins for placement. Say plainly why it is internal this window, and keep the client-facing text
for the window where the flag is enabled rather than deleting it.

A tag named `internal` is **not** the same as `Release Type = Internal`. The Release Type dropdown is
the flag; the tag is incidental. Group on Release Type.

Enrich each task exactly as in `/comms-way-forward-custom` Step 3 (Platform/Data Product tag from assignee, client tag from name pattern, platform-wide vs client-specific split for Minor). In addition, resolve:

### Status (new for the wrap-up deck)

Read the task's ClickUp status field and map to a badge:

| ClickUp status | Badge class | Label |
|---|---|---|
| Complete / Done | `background:#d1fae5 !important; color:#065f46 !important;` | Done |
| In Progress / Doing | `background:#e0f2fe !important; color:#0369a1 !important;` | In progress |
| To Do / Open | `background:#f1f5f9 !important; color:#475569 !important;` | To do |
| Blocked / On Hold | `background:#fde8e8 !important; color:#b91c1c !important;` | On hold |
| Anything pending a same-session decision | `background:#fff8e1 !important; color:#92400e !important;` | TBC – decision today |
| Task tagged **`might roll`** | `background:#fff8e1 !important; color:#92400e !important;` | Might roll |

### The `might roll` tag (amber)

A board tag of `might roll` means the item may not ship in this window and the session decides. Treat
it as a first-class signal, not a note:

- Render the row **amber** in whichever release table it belongs to, using the badge style above.
  The row stays in its normal Release Type table; amber marks it, it does not move it.
- Also add it to the **Items Rolling to Sprint {N+1}** table, flagged as not yet confirmed, so the
  rollover slide shows everything that might move rather than only what is settled.
- List it under **Decisions Outstanding** in the Step 7 preview.

Read tags from the `tags` array on each task. Tag names are lowercase on this board (`might roll`,
`internal`, `shoprite`, `transunion`, `mena`); match case-insensitively.

### Comms subtasks are the comms plan

Every release task carries its comms artefacts as **subtasks**, and they are the most reliable record
of what was actually decided. Always fetch them with `include: ["subtasks"]` and read the Proposed
Comms cell off them rather than inferring it from the description.

Subtask names seen on this board, and what each means for the comms cell:

| Subtask name | Means |
|---|---|
| `Intercom` | An Intercom article is written or updated |
| `Update Article` / `Article` | An existing help article needs revising |
| `Release Notes` | Goes into the standard release notes |
| `Shoprite Release notes` | Goes into the client-facing Shoprite release notes |
| `Newsletter Section` | Gets a product newsletter section |
| `Client specific comms to {client}` | A direct client notification, often an AM Actions candidate |
| `Internal comms` / `Internal facing comms` / `Internal comms to {region}` | Internal only (see Internal releases) |

List every comms subtask on the row, so a reader sees the full set of artefacts for that item. A task
with no comms subtask at all renders as `class="tbd-cell"` and goes under Decisions Outstanding.

A client-named subtask such as `Shoprite Release notes` means that client's release notes are a
deliverable for the item. Note these in the preview, since they feed the separate
`/shoprite-release-notes-custom` deliverable and are easy to miss when reading descriptions only.

### Proposed comms (refined)

Unlike the way-forward deck's binary Confirmed/TBC, use the actual comms text decided this sprint if it's known (from the task description, completed subtasks, or what the user stated in Steps 3–5). Still render confirmed text with `class="confirmed-cell"` and anything undecided with `class="tbd-cell"`.

If zero tasks are returned, report and ask whether to proceed with only the meeting-driven slides (Agenda, Action Items, Rollover, AM Actions):

```
No ClickUp tasks found for window: "{WINDOW_NAME}"
Continue with just the session slides (Agenda, Action Items, Rollover, AM Actions) and skip
the Major/Minor/Patch tables? (yes/no)
```

---

## Step 7 – Preview and confirm

Show a structured summary before generating anything:

```
─────────────────────────────────────────────
Sprint {N} Comms Wrap-Up | {WINDOW_NAME}
─────────────────────────────────────────────

ACTION ITEMS FOLLOW-UP ({count})   [open items on the {PREV_WINDOW} board]
  • {owner} – {item} [{tags}] – {status}
  ...

INTERNAL RELEASES ({count})   [internal only, no client comms]
  • {item} [{tags}] → {internal comms subtask, or "None yet"}
  ...

MIGHT ROLL ({count})   [amber, decision this session]
  • {item} [{type}]
  ...

ROLLING TO SPRINT {N+1} ({count})
  • {item} [{type}] – {decision}
  ...

AM ACTIONS SLIDES ({count})
  • {title}
  ...

RELEASE TABLES (only the types present this window)
  MAJOR ({count}) · MINOR – CLIENT-WIDE ({count}) · MINOR – CLIENT-SPECIFIC ({count}) · PATCH/HOTFIX ({count})

DECISIONS STILL OUTSTANDING ({count})
  • {item}
  ...
─────────────────────────────────────────────
Proceed? Press Enter to generate the deck, or reply with corrections.
```

Wait for confirmation or corrections; apply corrections before continuing.

---

## Step 8 – Read CSS from template

Find the most recently modified file matching `sprint wrap up and way forward/*.html`. Extract its full `<head>` block (from `<!DOCTYPE html>` through `</head>`) and copy it verbatim into the new file – this preserves the Poppins font, brand palette, and every CSS class (`tier-table*`, `minor-grid`, `session-card`, `note-box`, `metadata-strip`, `steps-list`, `status-table*`, `client-tag`/`tag-*`, `tier-badge`/`badge-*`) without redefining any of it.

If no template file is found, report and abort:
```
No existing deck found in "sprint wrap up and way forward/" to source CSS from.
Place a deck file there and re-run.
```

---

## Step 9 – Generate the deck

Assemble slides in this order. Reuse `.slide-logo-wrap` (with the Omnisient logo, `height:22px` unless noted) on every non-cover slide.

### Slide 1 – Cover

```html
<div class="slide slide-cover">
  <div>
    <div class="cover-logo-wrap">
      <img src="omnisient-logo.svg" alt="Omnisient" class="slide-logo" style="filter: brightness(0) invert(1);" />
    </div>
    <div class="cover-label">Internal</div>
    <div class="cover-title">Sprint {N} Product Release<br>Comms Wrap-Up</div>
  </div>
  <div class="cover-footer">
    <span>{SESSION_DATE}</span>
  </div>
</div>
```

### Slide 2 – Agenda

```html
<div class="slide">
  <div class="slide-logo-wrap">...</div>
  <div class="slide-section-label">Session overview</div>
  <div class="slide-heading">Sprint {N} Comms Wrap-Up</div>
  <div style="display:flex; flex-direction:column; gap:10px; flex:1; min-height:0;">
    <div style="font-size:10px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase; color:#0d1b4b;">Session Agenda</div>
    <div style="background:#f0f4fb; border-radius:6px; padding:20px 26px; flex:1;">
      <ol class="steps-list" style="gap:16px;">
        <!-- one <li><span class="step-num">n</span><span>{agenda item}</span></li> per agenda point (4-6 typical) -->
      </ol>
    </div>
    <!-- only if the user named closed-out items in Step 4 -->
    <div class="note-box done" style="margin-top:0; padding:9px 14px;">
      <strong style="font-size:11px;">Closed out</strong><br>
      <span style="font-size:11px;">{closed-out item summary}</span>
    </div>
  </div>
</div>
```

### Slide 3 – Action Items Follow-Up

```html
<div class="slide">
  <div class="slide-logo-wrap">...</div>
  <div class="slide-section-label">Session overview</div>
  <div class="slide-heading-sm">Sprint {N} Action Items – Follow-Up</div>
  <table class="status-table status-table-compact" style="margin-top:0; table-layout:fixed;">
    <thead>
      <tr>
        <th style="padding:0 8px; text-align:left; font-size:9px; font-weight:600; letter-spacing:0.5px; text-transform:uppercase; color:#3a6fd8; border-bottom:1px solid #e4e8f2; width:20%;">Item</th>
        <th style="padding:0 8px; text-align:left; font-size:9px; font-weight:600; letter-spacing:0.5px; text-transform:uppercase; color:#3a6fd8; border-bottom:1px solid #e4e8f2; width:66%;">Feedback</th>
        <th style="padding:0 8px; text-align:left; font-size:9px; font-weight:600; letter-spacing:0.5px; text-transform:uppercase; color:#3a6fd8; border-bottom:1px solid #e4e8f2; width:14%;">Status</th>
      </tr>
    </thead>
    <tbody>
      <!-- one row per Step 3 item: <td><strong>{owner}</strong> – {item}</td><td>{feedback}</td><td style="{status badge style from Step 6 table}">{status label}</td> -->
    </tbody>
  </table>
</div>
```

If the follow-up list runs past ~10 rows, split across two slides with the same heading (append " (cont.)" to the second) rather than shrinking the font past `font-size:9px`.

### Slide 4 – Items Rolling to Sprint {N+1}

```html
<div class="slide">
  <div class="slide-logo-wrap">...</div>
  <div class="slide-section-label">Rolling forward</div>
  <div class="slide-heading" style="margin-bottom:10px; padding-bottom:8px;">Items Rolling to Sprint {N+1}</div>
  <table class="tier-table tier-table-roomy">
    <thead>
      <tr>
        <th style="width:24%">Feature / User Story</th>
        <th style="width:8%">Type</th>
        <th style="width:14%">Status</th>
        <th style="width:54%">Decision</th>
      </tr>
    </thead>
    <tbody>
      <!-- one row per Step 4 item; Type = tier-badge (badge-major/minor/patch/hotfix); Status = tier-badge badge-todo (or matching status) -->
    </tbody>
  </table>
</div>
```

### AM Actions slides (0 or more, from Step 5)

Two layouts, both `padding:28px 40px` on `.slide` and both using a `metadata-strip`-style row of 3 inline cards (`background:#f0f4fb` normal, `background:#fef2f2; border:1px solid #fecaca` for the urgent one) directly under the heading, then a `display:grid; grid-template-columns:53% 45%; gap:12px` two-column body.

**Layout A – Owner + email template** (use when there's a concrete outbound notification with To/Cc lists):

```html
<div class="slide" style="padding:28px 40px;">
  <div class="slide-logo-wrap" style="...height:20px..."></div>
  <div class="slide-section-label" style="margin-bottom:4px;">AM Actions</div>
  <div class="slide-heading" style="font-size:18px; margin-bottom:6px; padding-bottom:8px;">{title}</div>
  <div style="display:flex; gap:10px; margin-bottom:7px;"><!-- 3 metadata cards --></div>
  <p style="font-size:10.5px; color:#3a3a55; line-height:1.45; margin-bottom:7px;">{one-line context}</p>
  <div style="display:grid; grid-template-columns:53% 45%; gap:12px; height:340px;">
    <div style="display:flex; flex-direction:column; gap:5px; overflow:hidden;">
      <div style="font-size:9px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase; color:#b91c1c;">Owners to execute</div>
      <!-- one owner card per AM, background:#f0f4fb; border-radius:5px; padding:7px 10px; with name/client header, what they own, To/Cc grid -->
      <!-- optional amber watchlist note-box -->
    </div>
    <div style="display:flex; flex-direction:column; overflow:hidden;">
      <div style="font-size:9px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase; color:#0d1b4b; margin-bottom:4px;">Example email template</div>
      <div style="background:#f8faff; border:1px solid #dde4f0; border-radius:6px; padding:10px 12px; flex:1; font-size:10px; color:#2c2c44; line-height:1.55; overflow:hidden;">
        <!-- Subject line, divider, Hi, body paragraphs, sign-off -->
      </div>
    </div>
  </div>
</div>
```

**Layout B – Messaging + stakeholder directory** (use when approval is needed before a fixed distribution list, e.g. bank/partner notifications):

```html
<div style="display:grid; grid-template-columns:53% 45%; gap:12px; height:250px;">
  <div style="display:flex; flex-direction:column; gap:5px; overflow:hidden;">
    <div style="font-size:9px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase; color:#b91c1c;">Core messaging</div>
    <div style="background:#f0f4fb; border-radius:5px; padding:8px 10px; flex:1; overflow:hidden;">
      <!-- key messaging header + <ul> of → bullet points -->
    </div>
  </div>
  <div style="display:flex; flex-direction:column; overflow:hidden;">
    <div style="font-size:9px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase; color:#0d1b4b; margin-bottom:4px;">Key stakeholders</div>
    <div style="background:#f8faff; border:1px solid #dde4f0; border-radius:6px; padding:10px 12px; flex:1; font-size:10.5px; color:#2c2c44; line-height:1.7; overflow:hidden;">
      <!-- one block per client-tag pill with contacts, then a border-top CC line -->
    </div>
  </div>
</div>
<div class="note-box" style="margin-top:8px; padding:7px 12px;"><strong style="font-size:10.5px;">Status:</strong> <span style="font-size:10.5px;">{status note}</span></div>
```

### Major Releases

```html
<div class="slide">
  <div class="slide-logo-wrap">...</div>
  <div class="slide-section-label">{SPRINT_LABEL}</div>
  <div class="slide-heading">Major Releases</div>
  <table class="tier-table">
    <thead>
      <tr>
        <th style="width:22%">Feature / User Story</th>
        <th style="width:36%">Description</th>
        <th style="width:30%">Proposed Comms</th>
        <th style="width:12%">Status</th>
      </tr>
    </thead>
    <tbody><!-- one row per major task --></tbody>
  </table>
</div>
```

### Minor Releases – Client-Wide

```html
<div class="slide" style="padding-left:24px; padding-right:24px;">
  <div class="slide-logo-wrap">...</div>
  <div class="slide-section-label">{SPRINT_LABEL}</div>
  <div class="slide-heading-sm">Minor Releases – Client-Wide</div>
  <table class="tier-table tier-table-cozy">
    <thead>
      <tr>
        <th style="width:23%">Feature / User Story</th>
        <th style="width:35%">Description</th>
        <th style="width:28%">Proposed Comms</th>
        <th style="width:14%">Status</th>
      </tr>
    </thead>
    <tbody><!-- one row per platform-wide minor task, tag-platform pill --></tbody>
  </table>
</div>
```

### Minor Releases – Client-Specific

```html
<div class="slide">
  <div class="slide-logo-wrap">...</div>
  <div class="slide-section-label">{SPRINT_LABEL}</div>
  <div class="slide-heading-sm">Minor Releases – Client-Specific</div>
  <table class="tier-table tier-table-cozy tight">
    <thead>
      <tr>
        <th style="width:22%">Feature / User Story</th>
        <th style="width:33%">Description</th>
        <th style="width:31%">Proposed Comms</th>
        <th style="width:14%">Status</th>
      </tr>
    </thead>
    <tbody><!-- one row per client-specific minor task, Platform/Data Product pill + client tag pill(s) --></tbody>
  </table>
</div>
```

### Patch & Hotfix Releases

```html
<div class="slide">
  <div class="slide-logo-wrap">...</div>
  <div class="slide-section-label">{SPRINT_LABEL}</div>
  <div class="slide-heading">Patch &amp; Hotfix Releases</div>
  <table class="tier-table tier-table-sm">
    <thead>
      <tr>
        <th style="width:25%">Feature / User Story</th>
        <th style="width:8%">Type</th>
        <th style="width:33%">Description</th>
        <th style="width:20%">Proposed Comms</th>
        <th style="width:14%">Status</th>
      </tr>
    </thead>
    <tbody><!-- one row per patch/hotfix task; Type = tier-badge badge-patch/badge-hotfix --></tbody>
  </table>
</div>
```

### Internal Releases

Only when the window has `Release Type = Internal` items. Place it after the client-facing release
tables and before Items Rolling to Sprint {N+1}.

```html
<div class="slide">
  <div class="slide-logo-wrap">...</div>
  <div class="slide-section-label">{SPRINT_LABEL}</div>
  <div class="slide-heading">Internal Releases</div>
  <div class="note-box" style="margin-top:0; margin-bottom:10px; padding:8px 14px;">
    <strong style="font-size:11px;">Internal only</strong><br>
    <span style="font-size:11px;">No client-facing comms ship from these items this window.</span>
  </div>
  <table class="tier-table tier-table-cozy">
    <thead>
      <tr>
        <th style="width:26%">Feature / User Story</th>
        <th style="width:44%">What it is</th>
        <th style="width:30%">Internal comms action</th>
      </tr>
    </thead>
    <tbody>
      <!-- one row per Internal task.
           col 1: name + Platform/Data Product pill + any client tag pill
           col 2: plain summary from the Development Summary / Release Comms Description
           col 3: the internal comms subtask name (e.g. "Internal comms to MENA"),
                  or "None yet" rendered with class="tbd-cell" -->
    </tbody>
  </table>
</div>
```

Where an item is internal because a feature flag is off, say so in column 2 in one clause, so the
session knows the client-facing text exists and is simply not live yet.

### Tag and badge reference

```html
<span class="client-tag tag-platform">Platform</span>
<span class="client-tag tag-dataproduct">Data Product</span>
<span class="client-tag tag-shoprite">Shoprite</span>
<span class="client-tag tag-transunion">TransUnion</span>
<span class="client-tag tag-fnb">FNB</span>
<span class="client-tag tag-airvantage">Airvantage</span>
<span class="client-tag tag-mtn">MTN</span>
<span class="client-tag tag-sbsa">SBSA</span>
<span class="client-tag tag-nedbank">Nedbank</span>
<span class="client-tag tag-maf">MAF</span>
<span class="client-tag tag-altronhealth">AltronHealthTech</span>

<span class="tier-badge badge-major">Major</span>
<span class="tier-badge badge-minor">Minor</span>
<span class="tier-badge badge-patch">Patch</span>
<span class="tier-badge badge-hotfix">Hotfix</span>
<span class="tier-badge badge-todo">To do</span>
```

### Print CSS

Confirm the extracted `<head>` already contains the `@media print` block (`@page { size: 960px 540px; margin: 0; }` plus `.slide` break rules). If the template lacks it, add it – see `/comms-way-forward-custom` for the exact block.

---

## Step 10 – Write HTML and export PDF

Write to `sprint wrap up and way forward/sprint{N}-comms-wrap-up.html`.

If that file already exists, ask:
```
"sprint wrap up and way forward/sprint{N}-comms-wrap-up.html" already exists. Overwrite? (yes/no)
```
Wait for response; abort if "no".

After writing, run the Edge headless PDF export automatically (no prompt needed), mirroring `/comms-way-forward-custom`:

```
msedge.exe --headless --print-to-pdf="C:/Users/AimeeMalan/OneDrive - omnisient.com/Documents/GitHub/Aimee's Omnisient repo/sprint wrap up and way forward/sprint{N}-comms-wrap-up.pdf" --print-to-pdf-no-header --no-margins --disable-gpu "file:///C:/Users/AimeeMalan/OneDrive%20-%20omnisient.com/Documents/GitHub/Aimee's%20Omnisient%20repo/sprint%20wrap%20up%20and%20way%20forward/sprint{N}-comms-wrap-up.html"
```

Confirm both outputs:

```
HTML saved: sprint wrap up and way forward/sprint{N}-comms-wrap-up.html
PDF saved:  sprint wrap up and way forward/sprint{N}-comms-wrap-up.pdf
{slide count} slides | {action items} action items · {rollover} rolling to Sprint {N+1} · {am actions} AM Actions
· {major} major · {minor} minor · {patch+hotfix} patch/hotfix
```

---

## Error handling

| Condition | Response |
|---|---|
| Missing `--sprint` or `--window` | Show usage, abort |
| No prior deck found to seed action items | Warn, continue by collecting items directly from the user |
| Previous window returns no tasks | Warn, fall back to the prior deck, flag the list as unverified |
| A Release Type looks unset | Re-read the task with `include: ["custom_fields"]` before reporting a gap – it is almost always a missing `include`, not a board gap |
| Internal items found | Build the Internal Releases slide. Never drop them and never place them in a client-facing table |
| An internal item has no internal comms subtask | Show "None yet" and list it under Decisions Outstanding |
| No ClickUp tasks found for window | Ask whether to proceed with session-only slides, or abort |
| No template HTML in `sprint wrap up and way forward/` | Report and abort – CSS must come from an existing deck |
| Output HTML already exists | Ask before overwriting |
| Edge headless PDF command fails | Report the error; HTML is still saved, PDF can be re-run manually |
| ClickUp MCP unavailable | "ClickUp MCP is not connected. Connect it in Claude Code settings and re-run." Abort. |

---

## Key references

- **Release Communications Board list ID:** `901218643488`
- **Olivia Landsberg (Platform):** member ID `87874670`
- **Tristan Venter (Data Product):** member ID `99769856`
- **Release Type values:** Major / Minor / Patch / Hotfix / Standard / Internal
  (field id `5433b55a-54c6-4882-968a-8798b0db8414`). Internal gets its own slide; only Standard is omitted.
- **Release Window field:** dropdown (field id `5ec0e701-fa08-4b95-bf24-8efa54a54c07`), options are
  plain months ("November 2026"). Filter on the option id, resolved via `clickup_get_custom_fields`.
- **Custom fields are never returned unless requested:** `clickup_filter_tasks` omits them entirely;
  `clickup_get_task` needs `include: ["custom_fields"]`. Absent does not mean unset.
- **Board tags seen in use:** `might roll` (amber, may not ship), `internal`, `shoprite`,
  `transunion`, `mena`. A tag is not a Release Type.
- **Template/CSS source:** most recently modified file in `sprint wrap up and way forward/*.html`
- **Prior-session source:** `sprint wrap up and way forward/sprint{N-1}-comms-wrap-up.html`, falling back to `product-release-comms-way-forward-sprint-{N-1}.html`
- **Output location:** `sprint wrap up and way forward/sprint{N}-comms-wrap-up.html` and `.pdf`
- **Sibling skill:** `/comms-way-forward-custom` generates the forward-looking planning deck this one wraps up; they share the board, CSS system, and tag/badge conventions

**Note:** Prefer `claude_ai_ClickUp` tools if both ClickUp MCP integrations are connected (`clickup-mcp` lacks `clickup_filter_tasks`); fall back to whichever is available if tool names differ slightly.

---

## House style: no em dashes

Never use an em dash (U+2014, the long dash) in anything this skill writes: output shown to the user,
drafted documents, HTML/PDF decks, vault files, frontmatter, code comments.

Use the punctuation the sentence actually wants instead:
- an en dash with spaces (U+2013, the short dash) for a parenthetical aside or interruption
- a colon where a label introduces a definition
- a period or semicolon where the dash joins two complete clauses
- parentheses for a true aside
- "to" for numeric or time ranges ("6 to 8", "09:00 to 17:00")

Do not blanket-swap every em dash to an en dash: pick per sentence.
In HTML write the en dash entity (`&ndash;`), never the em dash entity.

Before presenting or saving anything, scan it for the U+2014 character and the
em dash entity and fix every instance, including any that were already there.
