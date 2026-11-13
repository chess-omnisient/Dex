> **Status:** Published 12 Nov 2026 – https://help.omnisient.com/en/articles/18360386-attribution-report-requirements
> **Source:** Data_requirements_Attribution_20261029.html (ClickUp attachment)
> **Unverified:** the "What to expect" section describes AM validation feedback. Not in the source document – inferred. Confirm with Data Science.

# Attribution Report Requirements

*Meta description: The two tables, fields and formats to supply before an attribution project can start.*

This guide covers the data you need to supply before an attribution project starts: the two tables, the fields each one must carry, and the questions to agree with your account manager up front. Once your data meets these requirements, the attribution report can be built without rework.

---

## Before you start

- **Permissions required:** Access to your own sales and campaign source systems, and permission to supply that data to Omnisient under your existing data sharing agreement.
- **Prerequisites:** An agreed attribution project with your Omnisient account manager.
- **Date format:** Give every date on both tables as `YYYY-MM-DD`, for example `2026-04-21`.

> 💡 **You need to supply two tables.** Supply them separately, each carrying your own customer identifier and unique ID or other unique PII, and Omnisient matches them securely on the Omnisient Platform.

> 💡 **Attribution reports need an ID number, or additional unique PII, on both tables**, so that Omnisient can run a best match between them.

---

## What the attribution report does

The attribution report shows which marketing campaigns led to sales. It matches customers who were contacted by a campaign against customers who later bought or applied, credits each sale to the campaign that most likely drove it, and compares this against sales that happened with no campaign contact.

That comparison is the reason the data requirements below are strict. The report can only credit a sale to a campaign if it can see both sides: who was reached, and what happened next.

You supply two tables:

- **Campaign data** – who was contacted, by which campaign, and when.
- **Sales data** – who bought or applied, when, and the outcome.

---

## Steps

### 1. Prepare your sales data

Supply all applications for the period, one row per application, showing its current status. This is a snapshot of where each application stands now, not a history of every status change it passed through.

Include declined and not-taken-up applications, not only booked sales. The report needs the full picture to measure conversion accurately.

**Required fields.** No blanks in any of these:

| **Field** | **Description** | **Example** |
|---|---|---|
| Sale / application date | When the sale or application happened, or reached its current status. | `2026-04-21` |
| Application status | The outcome of the application. Must be one of the three values below. | `Declined`, `NTU`, `Booked` |
| Customer identifier | Your own unique reference for the customer. Used to match customers between the two tables. Must be the same identifier on both. | Your internal customer or other unique identifier |

**Application status values.** Every application must carry one of these three:

| **Status** | **Meaning** |
|---|---|
| Declined | Applications that were declined. |
| NTU (not taken up) | Applications approved, but not taken up. |
| Booked | Applications approved and taken up. |

**Optional fields.** Include these where available:

| **Field** | **What it adds** | **Example** |
|---|---|---|
| Product | Results broken down by product. | `Gold Credit Card` |
| Sales value | Value figures, such as credit limit or premium. | `50,000` |

> ⚠️ **The sale date must be the real date of the sale, not the date the data was extracted.** If every row carries the same extract date, all sales land on a single day and the attribution results are wrong. This is the single most common problem with supplied sales data.

### 2. Prepare your campaign data

Supply one row per customer per campaign. A customer contacted by two campaigns appears twice.

**Required fields.** No blanks in any of these:

| **Field** | **Description** | **Example** |
|---|---|---|
| Campaign ID | The name or code of the campaign. | `CC_ACQ_Q1_2026` |
| Campaign start date | The date the campaign started. | `2026-02-02` |
| Customer identifier | The same reference used on the sales table. | Your internal customer or other unique identifier |

**Optional fields.** Each one adds a specific breakdown to the finished report:

| **Field** | **What it adds** | **Example** |
|---|---|---|
| Contact date | The date each customer was actually contacted. More accurate than the campaign start date. | `2026-02-25` |
| Campaign end date | When each campaign stopped. | `2026-03-13` |
| Product | The product the campaign promoted. Shows whether customers bought it or something else. | `Credit Card` |
| Channel | How the customer was contacted. Shows which channel performed best. | `Email`, `SMS`, `App push` |
| Control group | Flags customers deliberately not contacted, so the report can measure true uplift. | `1` = held out, `0` = contacted |
| Segments | Customer details for breaking down results. | Age band, income band, province |

> **Note:** Segments are taken from the campaign data only, because that is the full list of people reached. Customer details on the sales data are not used for segments.

### 3. Confirm three things with your account manager

Agree these before supplying data. Each one changes how the finished report reads:

| **Question** | **Why it matters** | **Example answer** |
|---|---|---|
| How do your own status codes map to Declined, NTU and Booked? | The report expects these three statuses. Any other code must be mapped to one of them before the data is supplied. | `Rejected` → Declined, `Approved – not activated` → NTU, `Activated` → Booked |
| How long after contact should a sale still count? | Sets the attribution window. The default is all dates, with no limit. | All dates, or 30, 60 or 90 days |
| What should the report call a credited customer? | Sets your own wording on the dashboard. | "Applications", "Policies sold" |

---

## What to expect

Once both tables are supplied and validated, Omnisient matches them and the attribution project can proceed. Your account manager confirms receipt and flags any field that failed validation, such as blank required fields or status values outside the three accepted options.

If a required field comes back as incomplete, the data needs to be re-supplied before the report can be built. Working through the checklist below before you send avoids that round trip.

---

## Pre-submission checklist

- Two tables supplied: campaign data and sales data
- Both tables carry the same customer identifier, your own internal reference for each customer
- Both tables: ID number or additional unique PII included
- Sales: all applications for the period supplied, including declined, NTU and booked
- Sales: sale date and status filled in on every row
- Sales: status is one of Declined, NTU or Booked
- Sales: the date is the real sale date, not the extract date
- Every date on both tables is in `YYYY-MM-DD` format
- Campaign: campaign ID and start date filled in on every row
- Your own status codes mapped to Declined, NTU and Booked
- Attribution window agreed with your account manager
- Optional fields included where available

---

## Common issues

| **Issue** | **Likely cause** | **Fix** |
|---|---|---|
| All sales appear on one date in the report | The extract date was supplied instead of the actual sale date | Re-supply the sales table using the real sale or application date on each row |
| Conversion rates look far too high | Only booked sales were supplied, with declined and NTU applications left out | Re-supply all applications for the period, whatever their status |
| Applications rejected during validation | Status values outside Declined, NTU and Booked, or blank status fields | Map every one of your own status codes to one of the three accepted values before supplying |
| Dates rejected during validation | Dates supplied in a different format, such as `21/04/2026` | Re-supply both tables with every date as `YYYY-MM-DD` |
| Few or no customers appear on both tables | The customer identifier differs between the two tables, or is formatted differently | Confirm both tables use the same customer identifier in the same format |
| A customer appears only once despite two campaigns | Campaign data was supplied as one row per customer instead of one row per customer per campaign | Re-supply with one row for each customer and campaign combination |
| No uplift figures in the finished report | No control group flag was supplied | Supply the control group field marking customers deliberately held out from contact |
| Results can't be broken down by segment | Segments were supplied on the sales data rather than the campaign data | Re-supply segments on the campaign data, which is the full list of people reached |

---

## Related

- 👉 [Project Templates](https://help.omnisient.com/en/articles/13600738-project-templates)
- 👉 [Datasets](https://help.omnisient.com/en/articles/13545525-datasets)

---

## Decisions taken while writing (12 Nov 2026)

- **Rainmaker and Shoprite names removed.** The source document had a Rainmaker vs other campaign comparison table and a Shoprite segment-approval condition. Both cut; the article is campaign-type neutral.
- **DW_ID_KEY replaced** with "an ID number, or additional unique PII" in plain English. Applies to both tables, unconditionally.
- **Customer identifier is not an ID number.** It is the client's own internal reference, used to join their two tables. The ID number / PII is what Omnisient best-matches on. The source document's example ("ID number or any common identifier") conflated these and was corrected.
- **No delivery method stated.** Deliberate: the article never says how or where to send the data.
- **No link from the Rainmaker Attribution Project Template article.** Deliberate; the two articles stay unconnected.
- **Date format `YYYY-MM-DD`** confirmed as a requirement.
- **Common issues table** confirmed as written, though only the extract-date row comes from the source; the rest is inferred from what the requirements imply would break.

## Still open

- [ ] Confirm what validation feedback the client actually receives ("What to expect" is inferred)
- [ ] Article shell was created 11 Nov by another author (Intercom author id 6377655), who also renamed it to "Attribution Report Requirements" and set a Fin audience (19324) on 12 Nov – check they had no other plans for it
- [ ] Optional: a worked example with dummy rows for each table
