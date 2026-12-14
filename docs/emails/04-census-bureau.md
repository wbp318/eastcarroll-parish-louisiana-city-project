# Email 4 - Census Bureau (optional, narrower than first planned)

*Draft v0.1 - 2026-12-14. Edit the bracketed items and send only if you want the Bureau's written answer. Not legal advice.*

**Status: the main question is already answered from public data.** The 2020 Census redistricting file (table P5, group quarters population by major type) shows that block 220350002002002 has **1,590 people in group quarters, all of them in "correctional facilities for adults"**, and nothing in juvenile, nursing, other institutional, college, military or other categories [V]. You can reproduce it with [census_group_quarters.py](../../tools/census_group_quarters.py). What the Census Bureau will *not* tell you is the facility's name: it protects individual facility data. So this email only asks the few things public tables cannot answer.

**To:** [Census Bureau contact - use the Ask Census / Customer Services form on census.gov, or the Louisiana State Data Center; look up the current address first]
**Subject:** Question about 2020 Census group quarters data for one block in East Carroll Parish, Louisiana

---

Hello,

I am working on a local planning study in East Carroll Parish, Louisiana, and have a question about one 2020 Census block: Block 2002, Census Tract 2, East Carroll Parish (GEOID 220350002002002). In the 2020 PL 94-171 redistricting file it shows 1,590 total population, 0 housing units, and a group quarters population of 1,590, all in "correctional facilities for adults" (table P5).

1. **Group quarters type code.** In the 2020 Census group quarters coding, which type code does this block's facility have (for example 101 federal detention center, 103 state prison, 104 local jail or other municipal confinement facility)? Is that published anywhere at block level?
2. **Count method.** For correctional facilities in 2020, was the population enumerated on April 1, 2020 directly, or taken from administrative records supplied by the facility? Was there any Count Question Resolution (CQR) case for this block?
3. **Population by facility.** If more than one correctional facility lies inside this block, is it possible to tell how the 1,590 divides among them, or is that confidential under Title 13?
4. **Where to find it.** Is there a published table or product (for example the Demographic and Housing Characteristics file) that shows group quarters by type for this block or tract that I should be using?
5. **Official wording.** Is there a short, citable statement of how the Census Bureau defines "usual residence" for people in correctional facilities, which I can quote in a municipal-incorporation context?

I am not asking for any confidential or personal information. Please reply to this email, or point me to the right office. My contact details are [phone] and [address].

Thank you for your time.

Sincerely,
[Your name]
[Community, East Carroll Parish]

---

## What we will do with the answer

```mermaid
flowchart TD
    CEN[Census answers] --> T[Type code and count method]
    CEN --> UR[Usual residence statement]
    T --> D{Is the 1,590 one facility?}
    D -- yes --> ID[Confirm it is the Riverbend Detention Center with the Sheriff]
    D -- no --> SPLIT[Look for more than one facility in the block]
    UR --> LAW[Give counsel the Bureau's definition]
    LAW --> Q[Are detained people inhabitants under R.S. 33:1 and 33:3?]
    ID --> P[Update PLAN.md]
    SPLIT --> P
    Q --> P
```

## Notes for the sender

- **You may not need to send this.** The count and the type are already verified from public data; the Sheriff's reply (Email 3) closes the identification. The only thing the Bureau adds is a citable definition of usual residence and the count method, which counsel may want.
- **The legal question is not the Bureau's.** Whether detained people are "inhabitants" for the more-than-200 test and the village, town or city class under R.S. 33:341 is a question for a Louisiana municipal attorney and ultimately the governor [PLAN.md](../PLAN.md) section 2b.
- **Reference.** Census Day residence rules: people in correctional facilities are counted where the facility is, not at a home address [S, from the Bureau's 2020 residence criteria; confirm the wording].
