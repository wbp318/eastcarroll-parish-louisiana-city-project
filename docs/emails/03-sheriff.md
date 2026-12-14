# Email 3 - East Carroll Parish Sheriff

*Draft v0.1 - 2026-12-14. Edit the bracketed items, attach the files listed in [README.md](README.md), and send. Not legal advice.*

**To:** [Sheriff's office email - look up on the sheriff's website or call first]
**Cc:** [optional: your own address]
**Subject:** Public records request - population and capacity of the Riverbend Detention Center

**Attachments:** [option_S_south_standalone.png](../../gis/out/option_S_south_standalone.png), [option_I_north_trans_sond.png](../../gis/out/option_I_north_trans_sond.png), [option_block_lists.csv](../../gis/out/option_block_lists.csv)

---

Dear Sheriff [Last name],

My name is [Your name], and I am a [resident / registered voter] of [community], East Carroll Parish. I am writing under the Louisiana Public Records Law (R.S. 44:1 et seq.) to ask for a few aggregate numbers about the East Carroll Riverbend Detention Center, and to ask for your guidance.

A group of residents is studying whether an unincorporated area of the parish could incorporate as a municipality under R.S. 33:1 through 33:7. No petition has been filed. Some of the areas under study, in the south of the parish along US-65, would take in the census block where the detention center is located. In the 2020 Census that block shows 1,590 people, all in "correctional facilities for adults," and no housing units. The incorporation statute requires more than 200 inhabitants in the area and a count of registered voters, so we need to understand how many of those people live in the facility, and what kind of detainees they are. I am not asking for any names or personal information, only totals.

**1. Population on April 1, 2020 (Census Day)** by category: parish pretrial, parish sentenced, state Department of Corrections, federal, other. If you can give only the average daily population for April 2020, that works.

**2. Population trend.** The average daily population for each year from 2020 through 2025, in the same categories if possible.

**3. Capacity and layout.** The current rated capacity, the number of buildings or housing units on the campus, and the street addresses the facility uses (I have seen 9450 and 9452 Highway 65 South and 219 Hollybrook Road), so that I can place it correctly on a map.

**4. Services to the campus.** Who supplies the facility's water, sewer, fire protection and solid waste, as far as the office is able to say. This helps us understand what a new municipality would and would not be responsible for.

**5. A conversation.** If you or your staff are willing, I would welcome a short meeting or call. Any boundary we draw would affect the Sheriff's office, and I would like to hear your concerns before anything is decided.

If the office has a form for public records requests, please send it, and tell me if the request must be mailed or delivered in person. Please reply to this email or call me at [phone]. My mailing address is [address].

Thank you for your help and your time.

Sincerely,
[Your name]
[Community, East Carroll Parish]
[Phone]

---

## Follow-up note (send after 3 business days with no reply)

**Subject:** Following up - public records request, Riverbend Detention Center population

Dear Sheriff [Last name],

I wanted to follow up on my email of [date] asking for the population of the Riverbend Detention Center on April 1, 2020 and its capacity. Could you let me know whether the office has these figures and when I might expect them? I am glad to narrow the request to just the April 2020 total by category.

Thank you,
[Your name] - [phone]

---

## What we will do with the answer

```mermaid
flowchart LR
    SH[Sheriff numbers by category] --> VOTE{Who could be a registered voter in the area?}
    VOTE --> PT[Pretrial detainees - can vote]
    VOTE --> FEL[People imprisoned on a felony conviction - generally cannot]
    PT --> EL[Raise the elector estimate for options that include the block]
    FEL --> NO[No change to signatures or the vote]
    SH --> INH[Counsel decides if detained people are inhabitants]
    INH --> CL[Village, town or city class - R.S. 33:341]
    EL --> P[Update PLAN.md and rebuild the maps]
    NO --> P
    CL --> P
```

## Notes for the sender

- **Why the Sheriff matters.** The detention center is the large majority of the "inhabitants" in every south-end option, and the Sheriff also has parish-wide law enforcement. A boundary that takes in the facility changes the politics. See [PLAN.md](../PLAN.md) section 2b and [SOUTH_END_PLAN.md](../SOUTH_END_PLAN.md).
- **Census confirms the type.** The 2020 Census redistricting data (table P5) puts all 1,590 people in that block in correctional facilities for adults [V, see [census_group_quarters.py](../../tools/census_group_quarters.py)]. That the facility is the Riverbend Detention Center is still our inference from the sheriff's addresses, the building cluster and its capacity [S]; the Sheriff's answer closes it.
- **Ask for totals, never names.** Detainee records are sensitive. Aggregates by category are what the plan needs.
- **Voting.** Louisiana generally suspends voting rights of people imprisoned on a felony conviction while pretrial detainees can vote [E, confirm with the Registrar]; the category split tells us how many could be electors.
- **Tone.** The facility employs local people and the Sheriff runs it. Be courteous, state the purpose plainly, and invite a conversation.
