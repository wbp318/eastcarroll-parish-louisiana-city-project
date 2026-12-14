# Email 1 - East Carroll Parish Registrar of Voters

*Draft v0.1 - 2026-12-14. Edit the bracketed items, attach the files listed in [README.md](README.md), and send. Not legal advice.*

**To:** [Registrar of Voters office email - look up on the parish site or call first]
**Cc:** [optional: your own address]
**Subject:** Public records request - registered voters by precinct, East Carroll Parish

**Attachments:** [option_block_lists.csv](../../gis/out/option_block_lists.csv), [option_B_north_shore.png](../../gis/out/option_B_north_shore.png), [option_C_north_wide.png](../../gis/out/option_C_north_wide.png), [option_S_south_standalone.png](../../gis/out/option_S_south_standalone.png)

---

Dear Registrar [Last name],

My name is [Your name], and I am a [resident / registered voter] of [community], East Carroll Parish. I am writing under the Louisiana Public Records Law (R.S. 44:1 et seq.) to request some counts, and to ask for your guidance.

A group of residents is studying whether an unincorporated area of the parish could incorporate as a municipality under R.S. 33:1 through 33:7. No petition has been filed. Before anyone decides anything, we want to work from your office's real numbers rather than estimates.

**1. Counts by precinct.** Please provide the number of active registered voters in each East Carroll Parish precinct as of the date of your reply. If you also keep inactive voters, please give that number separately. I am asking for counts only, not names or the voter list.

**2. Precinct boundaries.** Please provide the precinct boundaries (a map, shapefile, or a list of the roads in each precinct), so that I can match them to the areas we are studying.

**3. A count for a described area.** Attached are a map and a list of the 2020 census blocks that make up each area under study (Options B, C, S and the file also lists the others). Could your office count active registered voters whose residence falls inside a described area? If that is not something the office can do, please tell me what you recommend, or what a fee or turnaround would be. I understand R.S. 33:1(B)(1)(b) would later require your office to report the number of electors in an area within 10 business days after a petition is filed with the Secretary of State, and I do not mean to ask for that report early or to start any clock. I am only trying to plan.

**4. Process.** If the office has a form for public records requests, please send it, and let me know if the request needs to be mailed or delivered in person instead.

I would be glad to meet or talk by phone at your convenience. Please reply to this email or call me at [phone]. My mailing address is [address].

Thank you for your help and your time.

Sincerely,
[Your name]
[Community, East Carroll Parish]
[Phone]

---

## Follow-up note (send after 3 business days with no reply)

**Subject:** Following up - public records request, registered voters by precinct

Dear Registrar [Last name],

I wanted to follow up on my email of [date] asking for the number of active registered voters by precinct and the precinct boundaries. Could you let me know whether the office has the records and when I could expect them? I am happy to pick them up in person or to narrow the request if that helps.

Thank you,
[Your name] - [phone]

---

## What we will do with the answer

```mermaid
flowchart LR
    R[Registrar numbers by precinct] --> M[Match precincts to census blocks]
    M --> E[Replace the 4,881 over 7,459 estimate in the options table]
    E --> N[Real signature target - 25 percent of electors]
    E --> V[Real size of the electorate that decides the vote]
    N --> P[Update PLAN.md and rebuild the maps]
    V --> P
```

## Notes for the sender

- **Why electors, not residents.** Only registered voters inside the boundary can sign (25 percent needed) and vote [V R.S. 33:1(C)(1), 33:3(B)]. Our estimate scales parish totals by population and drops the 1,590-person detention center block; the real count may differ a lot.
- **Do not ask for the voter list.** Counts are public and easy to give; a list invites privacy questions and delay.
- **Expect partial answers.** Many registrars can give precinct totals but not an arbitrary boundary. Precinct totals plus the census-block list are enough for us to estimate.
- **Public records timing.** A records custodian generally must respond promptly; three business days is the usual first deadline [S, confirm in R.S. 44:32].
