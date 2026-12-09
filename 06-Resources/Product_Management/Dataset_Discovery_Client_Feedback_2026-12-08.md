# Dataset Discovery Widget - Client Feedback

**Date received:** 2026-12-08
**Source:** Client feedback (written)
**Client:** [CLIENT NAME TO BE CONFIRMED]
**Feature:** SQL dataset discovery widget
**Status:** Captured, not yet triaged

---

## Summary

Client has adopted the new dataset discovery widget and is using it. Four issues raised (one a defect, three usability), and one piece of positive feedback on project linkage. The client also made a clear statement about where the feature delivers the most value: the Own Data Prep environment.

---

## Items

### 1. No refresh button on the datasets panel

**Type:** Regression / missing functionality
**Severity:** [TO BE TRIAGED]

The old view had a refresh button. To get a refreshed view of the datasets, the client now has to reload the entire webpage rather than refreshing just the datasets panel.

> "It has taken a bit of getting used to, one piece of functionality I miss from the old view, is the refresh button. Currently, to get a refreshed view of the datasets, I have to reload the whole webpage, not just refresh the datasets panel like I used to."

---

### 2. Row density - fewer datasets visible at once

**Type:** Usability
**Severity:** [TO BE TRIAGED]

Each dataset name takes up more vertical space than in the old view, so fewer dataset names fit on screen at one time.

> "Each dataset name also takes up a lot more space than it used to, so the number of dataset names you can see at one time is a lot less, which can be frustrating."

---

### 3. Field names sorted alphabetically, not in dataset order

**Type:** Usability
**Severity:** [TO BE TRIAGED]

When the client expands the field list for a dataset, fields appear in alphabetical order rather than the order they appear in the dataset itself.

> "Also, when you drop down the list of field names in the dataset, it is shown in alphabetical order, not the order they appear in in the dataset, which can be confusing as well."

---

### 4. Sorting does not work

**Type:** Defect
**Severity:** [TO BE TRIAGED]

The client applied a sort on **Last Updated** (descending, per the arrow in the column header) and the rows did not sort. Evidence below.

> "I did notice that sorting the view doesn't seem to work, as you can see this is supposed to be sorted by last updated date, but it's not:"

![Dataset discovery widget sorted by Last Updated, rows not in date order](images/dataset_discovery_sort_bug_2026-12-08.png)

**What the screenshot shows:** the Last Updated column is the active sort (highlighted, descending arrow), but the dates run 31 Mar 2026, 31 Mar 2026, 31 Jul 2026, 31 Jul 2026, 31 Jul 2026, 31 Jul 2025, 31 Jul 2025, 31 Jul 2024, 31 Aug 2026, 31 Aug 2026. That is neither ascending nor descending by date.

**Observation for investigation (not client-stated):** the sequence is consistent with a string sort on the date text rather than a date sort - Mar, Jul, Jul, Jul, Jul, Jul, Jul, Aug, Aug is alphabetical by month abbreviation, and within each month block the years are ignored. Worth checking as the first hypothesis.

---

### 5. Positive: project linkage button

**Type:** Positive feedback

The per-dataset project linkage control was called out as a good addition.

> "So the little project linkage button is a great addition."

---

## Client's view on where the value sits

The client stated explicitly that the functionality is most useful in the Own Data Prep environment, and gave three reasons that amount to the original jobs they wanted it for:

1. Differentiating manually uploaded datasets that are stale from productionalised feeds that get updated.
2. Seeing which datasets in their Own Data Prep environment have been shared with a client.
3. Seeing which datasets have been used in a project.

> "I think that the functionality is more useful in the own data prep environment, since one of the biggest reasons we wanted this type of functionality was to differentiate between manually uploaded datasets that are stale, vs productionalised feeds that get updated, and also to get a view of which of the dataset in our own data prep environment have been shared with a client, and which have been used in a project."

This is useful framing for prioritisation: items 1 and 4 (refresh, sorting) both bear directly on the stale-vs-fresh job, since that job depends on reading accurate, current Last Updated values.

---

## Open questions

- Which client sent this, and through which channel? [TO BE CONFIRMED]
- Which environment and version were they on when the sorting failure was observed? [TO BE CONFIRMED]
- Does sorting fail on all columns or only Last Updated? Not stated by the client, not tested.
- Should items 1-4 be raised as ClickUp tickets, and on which board? [TO BE DECIDED]

---

## Full feedback as received

> It has taken a bit of getting used to, one piece of functionality I miss from the old view, is the refresh button. Currently, to get a refreshed view of the datasets, I have to reload the whole webpage, not just refresh the datasets panel like I used to.
>
> Each dataset name also takes up a lot more space than it used to, so the number of dataset names you can see at one time is a lot less, which can be frustrating.
>
> Also, when you drop down the list of field names in the dataset, it is shown in alphabetical order, not the order they appear in in the dataset, which can be confusing as well.
>
> I think that the functionality is more useful in the own data prep environment, since one of the biggest reasons we wanted this type of functionality was to differentiate between manually uploaded datasets that are stale, vs productionalised feeds that get updated, and also to get a view of which of the dataset in our own data prep environment have been shared with a client, and which have been used in a project. So the little project linkage button is a great addition.
>
> I did notice that sorting the view doesn't seem to work, as you can see this is supposed to be sorted by last updated date, but it's not:
