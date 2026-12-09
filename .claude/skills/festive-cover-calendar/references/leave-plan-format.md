# Leave Plan.xlsx – layout and codes

**Location:** SharePoint, HumanResources site, `Shared Documents/General/Leave Plan 2026/Leave Plan.xlsx`. Find it with `sharepoint_search` ("Leave Plan", xlsx) and read it with `read_resource` on the returned `file:///` URI.

## Worksheets

- **Season sheets**, one per year (e.g. "DEC 24-JAN 25", "DEC 25-JAN 26", "DEC 26 - JAN 27"). Earlier years are hidden. Use the visible sheet for the coming season. The year comes from the sheet name: Dec dates are in the first year, and Jan dates are in the second.
- **Global Public Holidays**: columns are Date, Day, South Africa, US, UK, Brazil, Nigeria, UAE, India and Vietnam. A non-empty cell is a holiday for that region. Company closure days (e.g. Sun* events in the Vietnam column) count as holidays for people in that region.

## Season sheet layout (2026/27 version)

- **Rows 1–11 are the legend** (colours only):
  - The public holiday rows (universal, UK, USA, UAE, India, UAE & India, Vietnam, Nigeria & SA, SA) are reference only. Use the Global Public Holidays sheet instead.
  - "Leave (Add in Yellow)"
  - "Support (Add in Green)"
- **Weekday row:** Tue, Wed, … above the dates.
- **Header row:** `Region | Department | Resource | 1-Dec | 2-Dec | … | 31-Jan`.
- **One row per person after that.**
- Older sheets have no Region column (`Dept | Resource | dates…`). Assume SA for those.

## Cell values (what the connector can see)

| Value | Meaning | Script field |
|---|---|---|
| `L` | On leave | `leave` |
| `S` / `s` | On support/standby duty: working, counts as available | `support` |
| `L/S` | On leave but on call for support: counts as away | `leave_support` |
| `0.5` | Half day of leave. Count as working and mention it in the person's `note` | (note only) |
| blank | Nothing typed. **This may still be leave coloured yellow**, so always confirm with the person | — |

Match codes case-insensitively and ignore surrounding spaces.

## Departments and regions

- Department names may have trailing spaces ("Engineering ", "Data Engineering "). Trim them and match case-insensitively.
- The departments seen in 2026/27 were: Sales, Data Engineering, Data Engineering (Futures), Data Science, Engineering, Finance, Human Resources, Information Security, Legal, Marketing, Product, Operations and Center of Excellence. Teams like Customer Success are **not** a department. They span several, so ask for the member list.
- How each Region value maps to a holidays column:

| Region value | Holidays column |
|---|---|
| SA | South Africa |
| USA | US |
| UK | UK |
| Brazil | Brazil |
| Nigeria | Nigeria |
| UAE | UAE |
| India | India |
| Vietnam | Vietnam |

  Use the Region value (SA, USA, …) as the person's `region` in the config, and as the key in `holidays`.
