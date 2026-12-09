---
name: festive-cover-calendar
description: Build an Omnisient-branded festive season cover calendar for any team, using the HR Leave Plan spreadsheet on SharePoint as the source of truth. It charts each person's leave on a weekday grid, counts who is available each day, flags low-cover days, adds weekly "who's available" cards and, optionally, contact numbers. Use this whenever someone at Omnisient asks for a leave calendar, holiday cover plan, festive season cover doc, December/January leave schedule, "who's in over Christmas", or a team availability chart, even if they don't mention the Leave Plan or this skill by name.
---

# Festive season cover calendar

This skill turns a team's rows in the HR **Leave Plan.xlsx** into a one-page, Omnisient-branded calendar on a Claude Design canvas. It was first built for the Customer Success team. That doc is the reference for layout, wording and brand. The bundled script reproduces it exactly from a small config file, so you only gather data and confirm it with the person.

## What the finished doc contains

1. **Gradient header**: "Omnisient · {Team} leave schedule", the title "Festive season cover", the date range, a team-size stat and a "Lowest cover" stat.
2. **Weekday grid**: one column per weekday (Mon–Fri, grouped by week) and one row per person. People are grouped under small team headings and listed alphabetically within each group. Under each name, a one-line note summarises their leave.
3. **"Available" row**: daily headcount out of the team size. Days at or below the low-cover threshold are highlighted in yellow, and days that are a public holiday for everyone show "PH".
4. **Legend** for each cell state.
5. **Contact numbers** (only if the person has them): one card per group, with tap-to-call links in international format.
6. **"Who's available, week by week" cards**: for each week, who's in all week, who's in part of it (with which days), and that week's public holidays.

## Workflow

### 1. Read the Leave Plan first

Read the sheet before asking anything, so your questions can list real department names. Use the Microsoft 365 connector. Its tools are usually deferred, so load them with `tool_search` ("sharepoint read resource").

- Find the file with `sharepoint_search` (query "Leave Plan", fileType "xlsx"). The HR copy lives at `sites/HumanResources/.../Leave Plan 2026/Leave Plan.xlsx`. If the person pastes a SharePoint link, that link points to this same file. The connector can't open https links, so search for the file by name.
- Call `read_resource` on the returned `file:///` URI. The first call lists the worksheets. Hidden sheets are earlier years, so skip them. Read the visible season sheet (for example "DEC 26 - JAN 27") and the **Global Public Holidays** sheet, using `startPage`/`endPage` with the sheet numbers.
- If the connector isn't available, search the connector directory and offer it. If that fails, ask the person to attach an export of the sheet.

See `references/leave-plan-format.md` for the sheet's layout, leave codes and region mapping.

### 2. Ask the three setup questions

Ask these together in one message, before building anything:

1. **Which team?** Teams are captured by the sheet's **Department** column. List the departments you found. A person can pick one or several departments, which become the group headings. They can also name a cross-department team and list its members, the way Customer Success spans Data Science, Sales, Engineering and Centre of Excellence. In that case, ask what each group heading should be called.
2. **Which dates?** Offer the sheet's full range as the default (e.g. 1 Dec – 31 Jan), or let them give their own. The calendar snaps to the Monday of the first week and the Friday of the last week.
3. **Do you have cell numbers for everyone?** If yes, ask them to paste "Name: number" lines. South African numbers can be given in local format (083 …). Numbers from other countries need their country code, so ask for it if it's missing. If no, the contact numbers block is left out entirely.

Where the `ask_user_input` tool is available, use it for the date and cell-number questions, and ask for the department in words.

### 3. Extract and confirm leave

Pull each chosen person's region, department and day codes from the sheet. Then, **before building**, show the person a short summary per person: the name you'll display, their region, and their leave in plain dates ("Off 14 Dec – 3 Jan", "Working throughout"). Ask them to correct anything.

Confirmation matters here. The sheet's legend says leave is "added in yellow", and the connector only returns cell **values**, not fill colours. A row that looks blank may really be coloured in. For Customer Success, almost every row came back blank even though most people were on leave, and the real dates came from the team lead. Flag every blank row explicitly ("No leave found in the sheet for Hendrie. Is he working throughout?"). Treat the person's answers as the source of truth wherever they differ from the sheet.

Display names:
- A nickname in brackets wins: "Cornelius (Neels)" becomes "Neels" and "Anthony (Tony)" becomes "Tony".
- Drop supplier tags like "(NeoSoft)" or "(Sun*)".
- Otherwise use the first name, unless two people share it.
- Use whatever names the person asks for.

Phrasing when people give dates in words:
- "Off until 11 Dec" means 11 Dec is the last day off.
- "Back 4 Jan" means the last day off is 3 Jan.
- "14th–4th Jan" includes 4 Jan, unless they say "back".
- If it's unclear which month they mean, ask.

### 4. Build the config and run the script

Write a JSON config (format in the script's docstring) and run:

```bash
python3 /path/to/skill/scripts/build_calendar.py config.json /mnt/user-data/outputs/<team-slug>-leave/project
```

- Give each person their `region` from the sheet. Give `holidays` for every region on the team, using weekday dates in range from the Global Public Holidays sheet. Each person's holidays follow their own region.
- `leave` takes single dates or `"from..to"` ranges (inclusive). Leave that started before the calendar can begin at any earlier date.
- Set `note` only when the person phrased it a particular way ("Off 27 Nov, back 29 Dec"). Otherwise the script writes one.
- `show_contacts` is `true` only if they have numbers. Anyone without a number shows "Number to be added".
- `low_cover_threshold` defaults to 40% of the team, rounded down. Use their number if they give one.

The script prints the team size, lowest-cover day, every low-cover day with who's in, and per-week counts. Read this through for anything that looks wrong before publishing.

### 5. Publish on a Claude Design canvas

- List artifact types (`Artifact`, action "list", scope "types") and pick the **Design** type.
- Read the type (action "read" with its `type_url`) so you have its file-layout instructions.
- Publish `Main.dc.html` and `canvas.json` from the output folder with that `type_url`, putting the two files where those instructions say. Title it "{Team} Leave Calendar – Festive Season {year}".

After publishing, tell the person:
- the low-cover days and who's in on them, and the lowest point
- any assumptions you made about dates
- who still needs a phone number

### 6. Changes afterwards

- Keep the config file. For date or roster changes, edit the config, rerun the script, and publish `Main.dc.html` again with the artifact's `url`.
- If the height changes a lot, publish `canvas.json` too.
- For one-off text tweaks (a number, a label), use the `Artifact` "edit" action with exact old/new strings, and mirror the change in the config so later rebuilds keep it.

## Brand rules baked into the script (keep them if you edit it)

These come from the Omnisient design system v2.0:

- **Type:** Poppins 400/500/600 only, with Arial as the fallback. Never use 700, italics or all caps. Copy is sentence case, with no emoji and no exclamation marks.
- **Colour:**
  - Navy #2F2E8C for headings and accents, Brand Blue #1678D1 for leave and links, and ink #1D242D for body text.
  - Neutrals: #F4F4F5 page background, #EFEFF0 for working days, and #DBDCDD for 0.5px hairline borders.
  - Status colours: Yellow #FFB603 / #FFF8E6 for low cover, Green #75BB34 / #F1F8EB for support duty, and navy tint #BFBEDB for public holidays.
  - Gradients appear only on the header banner (#2f2e8c → #1678d1 → #28a8e8).
- **Shape and depth:** radii are 3px for cells and badges, 10px for cards and panels, and 16px for the header banner. The card shadow is `0 2px 8px rgba(12,70,110,.05)`.
- **Logo:** don't recreate the logo. Add it only if someone supplies the file.

## Files in this skill

- `scripts/build_calendar.py`: builds the canvas files from a config. Its docstring is the config reference.
- `references/leave-plan-format.md`: sheet layout, leave codes and region mapping. Read it in step 1.
- `assets/example-config.json`: the Customer Success config (without phone numbers), showing mixed regions, grouped teams and custom notes.
