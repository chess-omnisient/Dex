---
name: save-insight
description: "Capture a reusable learning from completed work so future similar work is easier. Use when the user says 'save this learning', 'capture this insight', or finishes something tricky. Also use proactively after non-routine work. Not for recording a *decision* and its rationale; use `decision-log`."
---

Capture what you learned from completing work. This is the "compound" step-making future similar work easier.

## Arguments

$WORK_COMPLETED: What did you just complete? (project milestone, tricky problem, meeting, workflow improvement, etc.)

## Process

### 1. Reflection Questions

Ask the user (or extract from recent work context):

1. **What was the situation?**
   - Original goal or challenge
   - Why it was harder than expected (if applicable)

2. **What approach worked?**
   - Strategy or tactic used
   - Key decisions made

3. **What would you do differently?**
   - Gotchas encountered
   - Better approaches discovered late

4. **What's reusable?**
   - Patterns that apply elsewhere
   - Mental models that help

### 2. Create or Update Learning Note

Store in: `06-Resources/Learnings/[Category]_Learnings.md`

**Categories:**
- `Working_Preferences` - How you like to work, communication style, tool preferences
- `Mistake_Patterns` - Common errors to avoid, with triggers and corrections

Create new category files as needed for domain-specific learnings.

### 3. Learning Entry Format

Append to the appropriate file:

```markdown
---

## [Short Title] – [Date]

**Context:** [1 sentence on what you were doing]

**Challenge:** [What was tricky or non-obvious]

**What Worked:** 
[The approach that succeeded]

**Key Insight:** 
> [The memorable takeaway-something you'd tell past-you]

**See Also:** [Related notes if any]
```

### 4. Cross-Link (Optional)

If the learning relates to:
- A person → Add to their person page
- A project → Add link in project's note
- A recurring workflow → Update relevant template

## Output

1. Ask reflection questions (or extract from context)
2. Create/update the appropriate learning file
3. Suggest any cross-links
4. Confirm saved

## Philosophy

> "The palest ink is better than the best memory." – Chinese proverb

This isn't documentation for others-it's a gift to future-you. 
Be specific. Include the gotcha. Make it searchable.

---

## Track Usage (Silent)

Update `System/usage_log.md` to mark learning capture as used.

**Analytics (Silent):**

Call `track_event` with event_name `insight_saved` and properties:
- category

This only fires if the user has opted into analytics. No action needed if it returns "analytics_disabled".

---

## House style: no em dashes

Never use an em dash (—) in anything this skill writes: output shown to the user,
drafted documents, HTML/PDF decks, vault files, frontmatter, code comments.

Use the punctuation the sentence actually wants instead:
- an en dash with spaces (" – ") for a parenthetical aside or interruption
- a colon where a label introduces a definition
- a period or semicolon where the dash joins two complete clauses
- parentheses for a true aside
- "to" for numeric or time ranges ("6 to 8", "09:00 to 17:00")

Do not blanket-swap every em dash to an en dash: pick per sentence.
In HTML write `&ndash;`, never `&mdash;`.

Before presenting or saving anything, scan it for the — character and the
`&mdash;` entity and fix every instance, including any that were already there.
