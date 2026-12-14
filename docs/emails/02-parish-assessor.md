# Email 2 - East Carroll Parish Assessor

*Draft v0.1 - 2026-12-14. Edit the bracketed items, attach the files listed in [README.md](README.md), and send. Not legal advice.*

**To:** [Assessor's office email - look up on the parish site or call first]
**Cc:** [optional: your own address]
**Subject:** Public records request - assessed value and parcel data by area, East Carroll Parish

**Attachments:** [option_block_lists.csv](../../gis/out/option_block_lists.csv), [option_B_north_shore.png](../../gis/out/option_B_north_shore.png), [option_C_north_wide.png](../../gis/out/option_C_north_wide.png), [option_S_south_standalone.png](../../gis/out/option_S_south_standalone.png), [option_I_north_trans_sond.png](../../gis/out/option_I_north_trans_sond.png)

---

Dear Assessor [Last name],

My name is [Your name], and I am a [resident / property owner] in [community], East Carroll Parish. I am writing under the Louisiana Public Records Law (R.S. 44:1 et seq.) to request assessment records, and to ask for your guidance.

A group of residents is studying whether an unincorporated area of the parish could incorporate as a municipality under R.S. 33:1 through 33:7. No petition has been filed. A petition must state the assessed value of the immovable property in the area (R.S. 33:1(A)(3)), and a village may later levy a property tax, so we want to use your office's figures rather than estimates.

For each area under study, please provide the following from the most recent assessment roll (2025 if available, otherwise 2024):

**1. Total assessed value of immovable property** (land and improvements), excluding exempt property, and the **number of parcels**.

**2. Total homestead exemption** (amount and number of parcels) and any other exemption totals, such as agricultural or hunting-land use values, if they are available by area.

**3. The 20 largest owners** by assessed value, with acreage. Assessment rolls are public; I do not need mailing addresses.

**4. Parcel map data.** If your office has a parcel layer (a shapefile, GIS download or online map), could you tell me how to get it, and whether there is a fee? With it I could add up the totals myself from the census-block list.

The areas are in the attached files: a map for each, and a list of the 2020 census blocks in each (Options B, C, S and I are the ones I care about most; the file lists the others). If your office organizes records by section, township and range, or by subdivision rather than by census block, please say so and I will convert the areas.

For reference, I understand the parish-wide assessed value for 2024 was $69,525,933. If you could confirm that number and say which roll it comes from, that would help me check my work.

If the office has a form for public records requests, please send it, and tell me if the request must be mailed or delivered in person. Please reply to this email or call me at [phone]. My mailing address is [address].

Thank you for your help and your time.

Sincerely,
[Your name]
[Community, East Carroll Parish]
[Phone]

---

## Follow-up note (send after 3 business days with no reply)

**Subject:** Following up - public records request, assessed value by area

Dear Assessor [Last name],

I wanted to follow up on my email of [date] asking for assessed value, parcel counts and the largest owners in the areas I described. Could you let me know whether the office has these and when I could expect them? I am glad to narrow the request, pick it up in person, or start with just the parish-wide totals by section and township if that is easier.

Thank you,
[Your name] - [phone]

---

## What we will do with the answer

```mermaid
flowchart LR
    A[Assessor totals and parcel data] --> V[Assessed value for Attachment A of the petition]
    A --> T[Property tax capacity - 1 mill is assessed value times 0.001]
    A --> O[Largest owners]
    O --> S[Who has standing to sue under R.S. 33:4]
    V --> P[Update PLAN.md and the services plan budget]
    T --> P
    S --> P
```

## Notes for the sender

- **Why this matters.** Assessed value is a required item on the petition [V R.S. 33:1(A)(3)]. It also caps what a property tax could raise: parish-wide one mill is about $69.5k, and a village would get only its own area's share [E]. Farmland and hunting land assess low.
- **Why the owners list matters.** Large landowners with few residents still have standing to challenge an incorporation [V R.S. 33:4]. Knowing them early lets you talk to them first.
- **Expect rolls by parcel.** Most assessors can total by section, township and range or by ward; census blocks are unusual for them, so be ready to offer a plain-words description of each area as a backup.
- **Detention center block.** Options that include the block along US-65 near Hollybrook Road take in the Riverbend Detention Center; tell the Assessor if you want that parcel broken out, because it may be exempt or unusual [E].
