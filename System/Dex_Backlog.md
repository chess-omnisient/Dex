# Dex System Improvement Backlog

*Last ranked: 2026-01-28 (Initial setup)*

Welcome to your Dex system improvement backlog! This file tracks ideas for making Dex better.

## How It Works

1. **Capture ideas** anytime using the `capture_idea` MCP tool
2. **Review regularly** with `/dex-backlog` to see AI-ranked priorities
3. **Workshop ideas** by running `/dex-improve [idea title]`
4. **Mark implemented** when you build an idea

Ideas are automatically ranked on 5 dimensions:
- **Impact** (35%) - How much would this improve your daily workflow?
- **Alignment** (20%) - Does it fit how you actually use the system?
- **Token Efficiency** (20%) - Does it reduce how much Dex needs to read? (Faster responses, lower costs)
- **Memory & Learning** (15%) - Does the system get smarter over time from this?
- **Proactivity** (10%) - Does this help Dex anticipate your needs?

**What "Dex Feasibility" Means:**
Ideas must work with what Dex can actually do - reading/writing files, running commands, and using MCP tools. Ideas that require tracking your edits in real-time or hooking into the app's internals won't work, so they get scored 0.

*Don't worry about how hard something is to build - with AI coding, that's the easy part. Focus on ideas that would genuinely help your workflow!*

---

## Quick Start

**Your backlog comes pre-populated with a couple of ideas to show you how this works.** These aren't just examples - they're real, valid improvements that could genuinely help your workflow.

Want to try one? Just say:
- "Hey Claude, can you implement idea 001 please?"
- "I like idea 002, let's build it"
- "Run `/dex-improve` for idea 001"

The ideas below demonstrate the level of detail you'll see when you capture your own. Notice how each explains the problem, the solution, how it works in Dex, and the real-world benefit.

---

## Priority Queue

<!-- Auto-ranked by /dex-backlog command -->

### 🔥 High Priority (Score: 85+)

- **[idea-001]** Save meeting summaries so I don't re-read entire notes every time

  **The Problem:** 
  Right now, when you're preparing for a follow-up meeting, Dex has to re-read your entire meeting notes from scratch. If you had 3 meetings with Sarah last quarter, that's reading thousands of words just to remember "What did we decide last time?"
  
  **The Solution:**
  Create a separate folder (`06-Resources/Meeting_Cache/`) that stores short, structured summaries of each meeting:
  - Who attended
  - Key decisions made
  - Action items assigned
  - Important topics discussed
  
  **How It Works in Dex:**
  ✅ Totally doable! When you run `/process-meetings` or create a meeting note, Dex:
  1. Reads the new meeting note (one file)
  2. Extracts the key information above
  3. Saves a short summary file in the cache folder
  4. Next time you need meeting context, reads the small summary instead of the full notes
  
  **The Benefit:**
  Instead of reading 2,000 words of meeting notes, Dex reads 200 words of summaries. That's 90% less to process, which means faster responses and you stay under usage limits.
  
  **Real Example:**
  - Before: "Prepare for my 1:1 with Sarah" → Reads 3 full meeting notes (3,000 words)
  - After: "Prepare for my 1:1 with Sarah" → Reads cached summaries (300 words), only reads full notes if you ask for specific details
  
  - **Score:** 92 (Impact: 95, Alignment: 85, Token: 95, Memory: 90, Proactive: 85)
  - **Category:** knowledge
  - **Captured:** 2026-01-28

### ⚡ Medium Priority (Score: 60-84)

- **[idea-002]** Quick-reference directory of people so Dex doesn't read every person page

  **The Problem:**
  You have person pages for everyone you work with (managers, colleagues, customers). When you ask "Who's my contact at Acme Corp?" Dex currently has to open and read every person page file to find the answer. If you have 30 person pages, that's a lot of unnecessary reading.
  
  **The Solution:**
  Create one lightweight "directory" file (`System/People_Index.json`) that lists basic info about everyone:
  ```
  Sarah Johnson → Internal, Engineering Manager, last met 2026-01-25
  Mike Chen → External, Acme Corp, Product Lead, last met 2026-01-20
  ```
  
  **How It Works in Dex:**
  ✅ Totally doable! Here's how:
  1. When you create or update a person page, Dex quickly scans it
  2. Extracts just the basics: name, company, role, last interaction
  3. Adds or updates that one entry in the directory file
  4. When you ask "Who do I know at Acme Corp?", Dex checks the directory first (one small file)
  5. Only opens full person pages when you need detailed context
  
  **The Benefit:**
  Simple lookups become instant. Instead of reading 30 full person pages (15,000 words), Dex reads one directory file (500 words). That's 97% less to process for common questions.
  
  **Real Example:**
  - Before: "Who did I meet with last week?" → Opens and reads all 30 person pages
  - After: "Who did I meet with last week?" → Reads directory, finds 3 names, only opens those 3 person pages if you need details
  
  - **Score:** 78 (Impact: 75, Alignment: 80, Token: 90, Memory: 70, Proactive: 65)
  - **Category:** system
  - **Captured:** 2026-01-28

### 💡 Low Priority (Score: <60)

*Example ideas provided above to show the level of detail and clarity expected.*




- **[idea-005]** work-mcp create_weekly_priority writes to wrong path
  - **Score:** 0 (not yet ranked - run `/dex-backlog` to calculate)
  - **Category:** system
  - **Captured:** 2026-08-03
  - **Description:** mcp__work-mcp__create_weekly_priority does not write to 02-Week_Priorities/Week_Priorities.md. Instead it creates/appends to a new top-level "Inbox/Week Priorities.md" file (note: no numeric prefix, distinct from the real 00-Inbox/ folder) — likely a hardcoded or misresolved relative path in the tool's vault-path handling. Each call also appended a full new block rather than merging into a "Top 3 This Week" list, and blocks landed in reverse call order. Discovered 2026-08-03 when three priorities created in one session all landed in the stray file instead of the real Week Priorities doc; had to manually move content over and delete the stray Inbox/ folder. Fix: correct the target path to 02-Week_Priorities/Week_Priorities.md and make repeated calls in the same week merge into the existing Top 3 list instead of duplicating blocks.

- **[idea-004]** work-mcp create_task throws is_qmd_available NameError
  - **Score:** 0 (not yet ranked - run `/dex-backlog` to calculate)
  - **Category:** system
  - **Captured:** 2026-08-03
  - **Description:** mcp__work-mcp__create_task fails every call with "name 'is_qmd_available' is not defined" — an unguarded reference to a QMD-availability check that isn't defined/imported in that code path. No task gets written when this happens; the error has been recurring since at least 2026-05-18 (also seen 2026-06-17, 2026-06-25, and again 2026-08-03) without a fix landing. Fix: define/import is_qmd_available (or guard the QMD-enhancement branch) in the create_task handler in work-mcp so task creation succeeds regardless of QMD status.

- **[idea-003]** Dataset Status Contract — Composite Status Aggregation
  - **Score:** 0 (not yet ranked - run `/dex-backlog` to calculate)
  - **Category:** ux
  - **Captured:** 2026-05-22
  - **Description:** Parent dataset status should derive from worst-child state across all upload sub-records. `ready` only shown when all children are ready. `processing` when any child is in flight. Degraded/action-required when any child fails — surfaced as inline badge ("3 of 4 uploads ready · 1 failed") with direct path to failed record and retry. Paired with documented status write contract per flow (DataCollections vs DataCollectionDetails) to prevent new lifecycle flows from silently breaking status. Two confirmed triggers: upload to existing dataset (aggregation gap) and cust_id/dedupe change (write-path bug, Sprint 6). PRD drafted at .claude/skills/prd-generator/output/platform/prd-dataset-status-contract-2026-05-21.md

**When you capture your own ideas, explain:**
- What problem you're trying to solve (be specific!)
- What you imagine the solution looking like
- Why it would help your workflow
- Any specific examples or use cases you have in mind

*The AI will handle the technical details and feasibility assessment - you focus on describing the problem clearly!*
- **[idea-006]** Work MCP sync stamps use em dashes, violating house style
  - **Score:** 0 (not yet ranked - run `/dex-backlog` to calculate)
  - **Category:** system
  - **Captured:** 2026-11-18
  - **Description:** create_task and the person-page sync write the line "*Synced from 03-Tasks/Tasks.md — YYYY-MM-DD HH:MM*" using an em dash (—). The process-meetings skill and the user's global writing rules both ban em dashes in everything written to the vault, so every synced meeting note and person page ends up carrying a style violation that Dex itself introduced and that cannot be fixed by hand (the next sync overwrites it). Fix: emit an en dash with spaces (" – ") in the sync stamp, and make the sync matcher tolerate both characters so existing stamped files keep matching.


---

## Archive (Implemented)

*Implemented ideas will appear here with completion dates.*

---

*Run `/dex-backlog` to re-rank ideas based on current system state.* 