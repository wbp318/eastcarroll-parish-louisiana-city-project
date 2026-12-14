# Records Requests and Questions to Send

*Draft v0.1 - 2026-12-14. Ready-to-send questions for the offices that hold the facts we cannot find online. Planning document, not legal advice.*

Several open issues can only be answered by an office, not by research. This page turns each into a short written request so the answers land before the petition is filed in the Feb 17-27, 2027 window (see [PLAN.md](PLAN.md) section 5 and [SOUTH_END_PLAN.md](SOUTH_END_PLAN.md) section 5). Tags: **[V]** verified, **[S]** secondary source, **[E]** our estimate.

Public records in Louisiana are governed by R.S. 44:1 et seq.; a custodian generally must respond promptly, within three business days to say whether the record exists and when it will be available [S, confirm in R.S. 44:32 before relying on it]. Put every request in writing and keep a copy.

```mermaid
flowchart LR
    I5[Issue 5 electors and assessed value] --> REG[Registrar of Voters]
    I5 --> ASR[Parish Assessor]
    I3[Issue 3 revenue sharing] --> TRE[State Treasurer]
    I1[Issue 1 first election] --> SOS[Secretary of State Elections Division]
    I2[Issue 2 blackout reading] --> SOS
    I7[Issue 7 water and roads] --> WTR[Water providers, police jury, DOTD]
    BLK[Detention center block] --> SHF[East Carroll Sheriff]
    BLK --> CEN[Census Bureau]
    CNS[Inhabitants question] --> ATT[Municipal attorney]
```

## How to describe the area

Each office needs a boundary it can count. Send them the same package:
1. The option letter and a PNG map from [gis/out](../gis/out) (for example option_B_north_shore.png).
2. The list of 2020 census block numbers in the option: [gis/out/option_block_lists.csv](../gis/out/option_block_lists.csv), made by [gis/export_block_lists.py](../gis/export_block_lists.py).
3. A plain-words description: "north of the Lake Providence limits, latitude 32.840 and above."

## 1. Registrar of Voters - issue 5

**Full draft email: [emails/01-registrar-of-voters.md](emails/01-registrar-of-voters.md).**

**Ask:** the number of active registered voters residing in the proposed area, as of the date of reply. The statute requires the Registrar to report this within 10 business days of the petition being filed [V R.S. 33:1(B)(1)(b)], so this early request is a courtesy, not a duty. By precinct is fine if a custom boundary count is not possible.

> To: East Carroll Parish Registrar of Voters
> Re: Public records request - registered voters by precinct
> Please provide, by precinct, the number of active registered voters in East Carroll Parish as of today, and the precinct boundaries or a list of the streets and roads in each precinct. We are studying a possible boundary north of the Town of Lake Providence and in the south of the parish and need to estimate the electorate. [Your name and contact]

**Why:** replaces our scaled estimate (4,881 voters over 7,459 people, Oct 2022) [E] and sets the 25 percent signature target.

## 2. Parish Assessor - issue 5

**Full draft email: [emails/02-parish-assessor.md](emails/02-parish-assessor.md).**

**Ask:** total assessed value of immovable property inside the area, the number of parcels, and the 20 largest owners by assessed value. Assessed value is a required petition item [V R.S. 33:1(A)(3)]. Parish-wide assessed value was $69,525,933 in 2024 [V].

> To: East Carroll Parish Assessor
> Re: Public records request - assessed value by area
> Please provide the 2024 or 2025 total assessed value of immovable property, number of parcels, and homestead exemption total within the described area (map and census block list attached). Please also provide the twenty largest owners by assessed value in the area. [Your name and contact]

**Why:** sets the 7-mill property tax capacity and shows which landowners could sue under R.S. 33:4.

## 3. Secretary of State, Elections Division - issues 1 and 2

> To: Louisiana Secretary of State, Elections Division
> Please confirm in writing: (1) whether the restriction in R.S. 33:1(B)(1)(c) on filing an incorporation petition from 13 days before through 10 days after "any election" applies to any election in the state or only to an election held in the area proposed for incorporation, including the Feb 6 and Mar 13, 2027 special legislative elections held in other parishes; (2) the 2028 election calendar when published; and (3) when the first general municipal election will be for a municipality incorporated in the second half of 2027, given R.S. 33:6, R.S. 33:383 and R.S. 18:402. [Your name and contact]

**Why:** decides whether the safe filing window is Feb 17-27, 2027 (statewide reading) or much wider (local reading), and settles the 2031 estimate.

## 4. State Treasurer, Revenue Sharing - issue 3

> To: Louisiana Department of the Treasury, Revenue Sharing
> Please explain how a newly incorporated municipality becomes eligible for the Revenue Sharing Fund under the current appropriation act: which population estimate is used, when a new municipality first appears, and whether the first-year share is prorated. Please also say whether institutional or group-quarters population is included in the municipal population used for distribution. [Your name and contact]

**Why:** we found the fund rules in Act 280 (FY2025-26) but not new-municipality timing [V/E]. A third of East Carroll's excess goes to municipalities by population; the parish total is only $131,028.

## 5. East Carroll Sheriff - the detention center block

**Full draft email: [emails/03-sheriff.md](emails/03-sheriff.md).**

The block with 1,590 people and zero housing units is the East Carroll Riverbend Detention Center [S, inferred; see [PLAN.md](PLAN.md) section 2b].

> To: East Carroll Parish Sheriff's Office
> Re: Public records request - facility population
> Please provide the population of the East Carroll Riverbend Detention Center on April 1, 2020 by category (parish pretrial, parish sentenced, state Department of Corrections, federal, other), and the facility's current capacity. [Your name and contact]

**Why:** tells us how many of the 1,590 could be electors (pretrial detainees can vote; people imprisoned on a felony conviction generally cannot [E, confirm]).

## 6. Census Bureau - the same block

**Mostly answered from public data [V]:** the 2020 redistricting table P5 shows all 1,590 people in block 220350002002002 are in correctional facilities for adults ([tools/census_group_quarters.py](../tools/census_group_quarters.py) reproduces it). A short optional email for the type code, count method and a citable usual-residence statement is drafted in [emails/04-census-bureau.md](emails/04-census-bureau.md).

Ask the Census Bureau's Geography Division (or look in the 2020 Count Question Resolution and Redistricting Data files) whether Block 2002 of tract 2 in East Carroll Parish, GEOID 220350002002002, is classified as a correctional facility group quarters.

## 7. Water providers, police jury and DOTD - issue 7

| Who | Ask |
|---|---|
| East Carroll Water System South (PWSID LA1035007) | Which areas it serves; its supplier; willingness to confirm continued service to a new municipality in writing |
| Lake Providence Water System and Walnut Bayou Water Association | Whether they serve any rural area north of town or at Sondheimer |
| Police jury | Which roads it maintains in the area; whether it would sign a road and lighting agreement |
| DOTD (District office) | Confirm US-65, LA-2 and LA-134 are state-maintained; no change on incorporation |
| LDH Safe Drinking Water | Public water systems in the area (their website returned 403 to us) |

## 8. Municipal attorney - the inhabitants question

> Do people held in a detention facility count as "inhabitants" residing in the area for the more-than-200 test in R.S. 33:1 and 33:3, and for the village, town or city class in R.S. 33:341? Does a one-block-wide corridor along a highway satisfy the contiguity statement in R.S. 33:1(A)(1) and the reasonableness test in R.S. 33:4(D)?

## Timeline for sending

```mermaid
gantt
    title When to send each request
    dateFormat YYYY-MM-DD
    axisFormat %b %d
    section Send now
    Registrar, Assessor, Sheriff, SOS, Treasury, Census :a1, 2026-12-15, 7d
    Attorney questions                                    :a2, 2026-12-15, 14d
    section Follow up
    Chase unanswered requests                             :a3, 2026-12-29, 14d
    Water providers and police jury letters of intent     :a4, 2027-01-05, 30d
    section Use the answers
    Replace estimates in PLAN and rebuild maps            :a5, 2027-01-20, 20d
    File petition in the safe window                      :crit, a6, 2027-02-17, 10d
```

## Tracking sheet

| Office | Issue | Sent | Reply due | Reply received | Number or answer |
|---|---|---|---|---|---|
| Registrar | 5 | [TODO] | [TODO] | [TODO] | [TODO] |
| Assessor | 5 | [TODO] | [TODO] | [TODO] | [TODO] |
| Secretary of State | 1, 2 | [TODO] | [TODO] | [TODO] | [TODO] |
| Treasury | 3 | [TODO] | [TODO] | [TODO] | [TODO] |
| Sheriff | block | [TODO] | [TODO] | [TODO] | [TODO] |
| Census Bureau | block | [TODO] | [TODO] | [TODO] | [TODO] |
| Water providers | 7 | [TODO] | [TODO] | [TODO] | [TODO] |
| Attorney | all | [TODO] | [TODO] | [TODO] | [TODO] |
