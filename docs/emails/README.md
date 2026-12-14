# Draft emails to the Registrar, Assessor, Sheriff and Census Bureau

*Draft v0.1 - 2026-12-14. Ready to edit and send. Planning document, not legal advice.*

These two emails go after issue 5 on the [open issues list](https://github.com/wbp318/eastcarroll-parish-louisiana-city-project/issues): the real count of registered voters and the real assessed value inside each proposed boundary. Everything we have today is a scaled estimate. The fuller list of requests (Sheriff, Treasury, Secretary of State, Census, water providers) is in [RECORDS_REQUESTS.md](../RECORDS_REQUESTS.md).

| Email | To | What it asks for |
|---|---|---|
| [01-registrar-of-voters.md](01-registrar-of-voters.md) | East Carroll Parish Registrar of Voters | Active registered voters by precinct, precinct boundaries, and whether the office can count voters in a described area |
| [02-parish-assessor.md](02-parish-assessor.md) | East Carroll Parish Assessor | Assessed value, parcel count and homestead total in each area, the largest owners, and whether a parcel map is available |
| [03-sheriff.md](03-sheriff.md) | East Carroll Parish Sheriff | Riverbend Detention Center population by category on April 1, 2020, trend, capacity, addresses, and who serves the campus |
| [04-census-bureau.md](04-census-bureau.md) | Census Bureau (optional) | Group quarters type code, count method, and a citable usual-residence statement. The type itself is already verified from public data |

```mermaid
flowchart TD
    P[Fill in your name and contact] --> A[Attach the files below]
    A --> S1[Send to the Registrar]
    A --> S2[Send to the Assessor]
    A --> S3[Send to the Sheriff]
    A --> S4[Optional note to the Census Bureau]
    S1 --> W[Wait 3 business days for a first reply]
    S2 --> W
    S3 --> W
    S4 --> W
    W --> Q{Reply received?}
    Q -- yes --> L[Log it in the tracking sheet in RECORDS_REQUESTS.md]
    Q -- no --> F[Send the follow-up note at the bottom of each email]
    F --> W
    L --> R[Replace estimates in PLAN.md and rebuild the maps]
```

## Before you send

1. **Fill the blanks.** Replace every item in square brackets: your name, phone, mailing address, and the office email address. We do not have the offices' current email addresses; look them up on the parish or office website or call first.
2. **Attach these files** from the repository (all in [gis/out](../../gis/out)):
   - [option_block_lists.csv](../../gis/out/option_block_lists.csv): every 2020 census block in every option, with population and housing units. Filter it to the options you are asking about, or attach it whole.
   - Option maps: [option_B_north_shore.png](../../gis/out/option_B_north_shore.png), [option_C_north_wide.png](../../gis/out/option_C_north_wide.png), [option_S_south_standalone.png](../../gis/out/option_S_south_standalone.png), [option_I_north_trans_sond.png](../../gis/out/option_I_north_trans_sond.png).
   - Optional: the A3 layout PDFs, for example [layout_B_north_shore.pdf](../../gis/out/layout_B_north_shore.pdf).
3. **Email 4 is optional.** The Census table already confirms the facility type; see the status note at the top of [04-census-bureau.md](04-census-bureau.md).
4. **Be open about the purpose.** Both emails say plainly that you are studying a possible incorporation. [PLAN.md](../PLAN.md) section 7 explains why transparency matters; the Assessor and Registrar will see the petition anyway.
5. **Ask for counts, not names.** The Registrar and Sheriff emails ask only for totals. Do not request the voter list or detainee records.
6. **Keep copies** and log the date sent in the tracking sheet in [RECORDS_REQUESTS.md](../RECORDS_REQUESTS.md).

## Which options to ask about

| Option | Why include it | Census blocks | 2020 population |
|---|---|---|---|
| B | Base case, north shore and north | 65 | 359 |
| C | Fallback, a little wider | 77 | 392 |
| S | South end as a second village | 141 | 2,515 (1,590 is the detention center block) |
| I | One municipality wrapping the west side to Sondheimer | 254 | 3,493 |

```mermaid
timeline
    title Suggested sequence
    2026 : Dec 15 - send both emails : Dec 18 - first reply expected within 3 business days
    2027 : Jan - follow up and phone calls : Late Jan - replace estimates and rebuild maps : Feb 17 to 27 - safe filing window
```
