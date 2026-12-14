# Louisiana City - Incorporation Plan (East Carroll Parish)

*Draft v0.4 - 2026-12-14. New in v0.4: official 2027 election calendar read, first-election date worked out, options E/F repaired, options L/M/S and group-quarters column added, [south end plan](SOUTH_END_PLAN.md). Planning document, not legal advice. Retain a Louisiana municipal-law attorney before filing anything.*

**Contents:** 1 Bottom line - 2 Boundary options (+2a H-K, 2b L/M/S and group quarters) - 3 Other paths - 4 Governance - 5 Step-by-step - 6 Timeline - 7 Politics - 8 Budget - 9 Open questions - 10 Sources. See also the [south end plan](SOUTH_END_PLAN.md), the [services plan template](SERVICES_PLAN_TEMPLATE.md) and the [records requests](RECORDS_REQUESTS.md). Open questions are tracked as [GitHub issues](https://github.com/wbp318/eastcarroll-parish-louisiana-city-project/issues).

**Confidence tags:** **[V]** verified in statute text read by us - **[S]** from search summaries/news, confirm - **[E]** our estimate.

---

## 1. Bottom line

1. **Incorporation is legally simple on paper and fragile in court.** A Louisiana unincorporated area with **more than 200 inhabitants** may incorporate by petition signed by **25% of its electors**, then a **majority vote of electors inside the area only** [V R.S. 33:1-33:3]. Nobody outside the boundary votes (not Lake Providence, not the rest of the parish).
2. **The area you want just clears the bar.** North of Lake Providence the 2020 census counts **359 people (Option B)** to **392 (Option C)**. Option A (only "north of the lake") has **107 - it fails**. Cushion over 200 is ~160-190 people, so boundary drawing is the whole game.
3. **The governor appoints the first officers** [V R.S. 33:6]. The incorporation election decides only whether the town exists, not who runs it. Elected officers come at the next general municipal election, which may be years away (see 6).
4. **The biggest risk is a lawsuit, not the vote.** Any elector, landowner, or affected municipality (i.e. Lake Providence) can contest within 30 days [V R.S. 33:4]. St. George's petition-to-vote took ~7 months; the court fight took ~4.5 years (*Broome v. Rials*, 4-3 for incorporation) [S].
5. **Money is the structural problem.** A ~360-person village has almost no tax base. Realistic revenue is state revenue sharing (~$4k-$12k [E]) plus whatever a voter-approved tax or grants raise. See section 8.

6. **Counted people are not voters.** One census block south of Lake Providence has **1,590 people and zero housing units**. Census table P5 says all 1,590 are in **correctional facilities for adults** [V]; the facility is the **East Carroll Riverbend Detention Center** (sheriff address 9450 Highway 65 S; 1,340 to 1,362 beds listed) [S, see section 2b]. It inflates every south-end option, but incarcerated people are mostly not registered electors in the area. Options D to M therefore have far fewer real electors than their headline population. See section 2b and the [south end plan](SOUTH_END_PLAN.md).

**Recommendation:** pursue **Option B or C**, with B as the base case and C as the fallback if a registrar count shows B is too thin. Treat the **services plan** and **boundary legal description** as the two documents that will be litigated.

---

## 2. Boundary options (QGIS, built from 2020 census blocks, Lake Providence limits excluded)

| Opt | Description | Pop | Sq mi | Est. electors [E] | ~25% sigs [E] | >200? | Contiguous? | Verdict |
|---|---|---|---|---|---|---|---|---|
| A | Far north of the lake (lat >= 32.865) | 107 | 96 | 70 | 18 | **No** | yes | Not viable |
| **B** | **North shore + everything north (lat >= 32.840)** | **359** | 116 | 235 | 59 | Yes | yes | **Base case** |
| **C** | North shore wide (lat >= 32.820) | 392 | 130 | 257 | 65 | Yes | yes | **Fallback / bigger cushion** |
| D | Entire rural parish outside Lake Providence | 3,872 | 439 | ~1,493 | ~374 | Yes | yes | Viable but a different project (see 3) |
| E | US-65 / river corridor north (repaired with connecting blocks) | 306 | 85 | ~200 | ~50 | Yes | yes | Contiguous now; still much smaller than B |
| F | US-65 corridor wide (repaired) | 334 | 90 | ~219 | ~55 | Yes | yes | Contiguous now; no better than C |
| G | North, west of US-65 | 61 | 42 | 40 | 10 | **No** | yes | Not viable |
| H | North + Transylvania (west-side corridor around the town) | 3,142 | 247 | ~1,016 | ~254 | Yes | yes | Viable on paper; swallows most of the rural parish (see 2a) |
| I | North + Transylvania + Sondheimer | 3,493 | 330 | ~1,245 | ~312 | Yes | yes | Same as H, plus the far south |
| J | H + south part of Lake Providence limits | 5,134 | 248 | ~2,319 | ~580 | Yes | yes | **Needs LP to give up territory**; pop > 5,000 = "city" class |
| K | I + south part of Lake Providence limits | 5,485 | 331 | ~2,549 | ~638 | Yes | yes | Same as J, plus the far south |
| L | North + 1-block road corridor along US-65 + Transylvania (draft) | 2,175 | 145 | ~383 | ~96 | Yes | yes | Legal on paper; shoestring shape invites a 33:4 challenge |
| M | L + Sondheimer (draft) | 2,252 | 157 | ~433 | ~109 | Yes | yes | Same as L, longer |
| S | South end alone (lat < 32.72), a second village | 2,515 | 233 | ~605 | ~152 | Yes | yes | Independent of the north; no wrap |

Notes:
- Elector counts are scaled from parish-wide registered voters / population (4,881 / 7,459, Oct 2022) after **removing the 1,590-person zero-housing block** where it falls inside an option [E]. **The registrar's actual count (reported within 10 business days of filing) replaces these** [V R.S. 33:1(B)].
- Required contiguity: the petition must state all land is contiguous [V R.S. 33:1(A)(1)]. E/F could be repaired by adding the connecting blocks; that would move them toward B/C.
- **Pittman Island (Mississippi territory) cannot be included** - it is not Louisiana and is not in these census blocks.
- Lake Providence's lake (Lk Providence) extends north of the town limit; the lake's north end is in the unincorporated area for B/C.
- Every boundary should follow census-block edges where possible so the population count is exact and defensible. The final legal description needs a licensed surveyor.
- **Map files:** [gis/louisiana_city.qgz](../gis/louisiana_city.qgz) (QGIS project: 14 option layers A to M and S in one layer group, each in its own colour; Esri street/satellite basemaps [needs internet]; ~10.7k building footprints from Microsoft; OSM roads with highway labels; Lake Providence limits; census blocks with population labels; spatial bookmarks per option plus the south end); A3 layout PDFs and PNG maps in [gis/out/](../gis/out); table [gis/out/options_summary.csv](../gis/out/options_summary.csv) with group-quarters columns. Rebuild with [gis/build_project.py](../gis/build_project.py) (raw data not committed; see [README.md](../README.md)).
- **Structures vs people:** Option B has 336 building footprints (houses, barns, sheds) for 359 people, so real homes are few; the registrar's elector count matters even more.

### 2.1 Which option? (decision flow)

```mermaid
flowchart TD
    S([Start: want a new town north of Lake Providence]) --> Q1{Population over 200 inhabitants?}
    Q1 -- No: A 107, G 61 --> X1[Not legal - enlarge boundary]
    Q1 -- Yes --> Q2{Contiguous area?}
    Q2 -- No --> X2[Add connecting blocks - done for E and F]
    Q2 -- Yes --> Q3{Need Transylvania or Sondheimer?}
    Q3 -- No --> B[B 359 people - base case]
    B --> C[C 392 people - fallback if registrar count is thin]
    Q3 -- Yes --> Q4{Willing to take most of rural parish?}
    Q4 -- Yes --> HI[H 3,142 or I 3,493 - village becomes a town class]
    Q4 -- No --> HAND[Draft narrow US-65 corridor L or M - surveyor must redraw, issue 13]
    Q3 -- Prefer a separate south village --> SS[S south end alone - second petition]
    HI --> Q5{Include south part of Lake Providence limits?}
    Q5 -- No --> OK[Stay with H or I]
    Q5 -- Yes --> JK[J 5,134 or K 5,485 - city class and needs LP de-annexation - issue 12]
    classDef good fill:#d4edda,stroke:#2e7d32
    classDef bad fill:#f8d7da,stroke:#c62828
    classDef warn fill:#fff3cd,stroke:#ef6c00
    class B,C good
    class X1,X2 bad
    class JK,HAND warn
    class SS good
```


### 2.2 Counted versus household population

```mermaid
xychart-beta
    title "Counted versus household population by option"
    x-axis [A, B, C, D, E, F, G, H, I, J, K, L, M, S]
    y-axis "People" 0 --> 6000
    bar [107, 359, 392, 3872, 306, 334, 61, 3142, 3493, 5134, 5485, 2175, 2252, 2515]
    bar [107, 359, 392, 2282, 306, 334, 61, 1552, 1903, 3544, 3895, 585, 662, 925]
```

### 2.3 Estimated signatures needed

```mermaid
xychart-beta
    title "Estimated signatures needed at 25 percent of electors"
    x-axis [A, B, C, D, E, F, G, H, I, J, K, L, M, S]
    y-axis "Signatures" 0 --> 700
    bar [18, 59, 65, 374, 50, 55, 10, 254, 312, 580, 638, 96, 109, 152]
```

### 2.4 Legal risk versus real electors (illustrative scores)

```mermaid
quadrantChart
    title Options by legal risk and estimated electors
    x-axis Low legal risk --> High legal risk
    y-axis Few electors --> Many electors
    quadrant-1 Big and contested
    quadrant-2 Big and safe
    quadrant-3 Small and safe
    quadrant-4 Small and risky
    B: [0.10, 0.09]
    C: [0.12, 0.10]
    S: [0.28, 0.23]
    L: [0.62, 0.15]
    M: [0.66, 0.17]
    H: [0.72, 0.39]
    I: [0.76, 0.48]
    D: [0.85, 0.57]
    J: [0.93, 0.89]
    K: [0.97, 0.98]
```

### 2.5 Which census blocks make up each option

```mermaid
flowchart TD
    ALL[All East Carroll census blocks] --> T{Inside Lake Providence limits?}
    T -- yes --> OUT[Excluded, except J and K south part]
    T -- no --> RULE{Option rule}
    RULE --> LAT[Latitude and longitude cuts - A B C E F G H I]
    RULE --> HUB[Within 3.5 km of Transylvania or Sondheimer - L M]
    RULE --> SOUTH[Latitude below 32.72 - S]
    LAT --> CON{One contiguous area?}
    HUB --> CON
    SOUTH --> CON
    CON -- no --> FIX[Add cheapest chain of blocks, highways cost less]
    CON -- yes --> DONE[Dissolve, count people, write layer]
    FIX --> DONE
```

### 2a. Options H-K: Transylvania, Sondheimer, and part of Lake Providence (added v0.3.0)

- **How H/I were drawn:** every non-town census block with longitude >= -91.30 and latitude >= 32.64 (H, reaches Transylvania at ~32.68) or >= 32.50 (I, reaches Sondheimer at ~32.55). Transylvania is ~8 mi and Sondheimer ~15 mi south of Lake Providence, so the area must wrap around the **west** side of the town to stay contiguous. That pulls in most of the rural west parish, which is why H is 3,142 people, not a few hundred. A narrow ribbon along US-65 / LA-134 would need a hand-drawn boundary (a surveyor or manual QGIS edit).
- **J/K "south part of Lake Providence limits":** modelled as town blocks with an interior point south of lat 32.805 (about 1,990 people, the dense core). **This is only legal if Lake Providence's limits shrink first.** The incorporation statute covers *unincorporated* area (R.S. 33:1). We have **not** researched de-annexation of town territory; it is an open question (issue filed). Lake Providence would very likely sue under the R.S. 33:4 adverse-effects test.
- **Classification jump:** J (5,134) and K (5,485) exceed 5,000, which makes the new municipality a **city** under R.S. 33:341 (5-9 aldermen under 33:382, not 3). That raises costs and officers, and the 5,000 line is close enough that a recount matters.
- **De-annexation, researched (issue 12) [V]:** a town's limits can be contracted only by ordinance of its own governing body (R.S. 33:171), using the annexation procedure (R.S. 33:176): a petition of a majority of registered voters, a majority of resident property owners and 25% of the value of resident property in the area to be removed, certified by the assessor and registrar (R.S. 33:172), one published notice and 10 days before adoption, effective 30 days after publication unless a citizen sues in that window (R.S. 33:173-175), boundary filed with the district clerk (R.S. 33:178). Owners cannot force it: *Kel-Kan v. Village of Greenwood*, 428 So.2d 401 (La. 1983), reversed a court-ordered de-annexation [S, summary only]. Because R.S. 33:1(A) requires an *unincorporated* area, all of this must be **finished before the petition is filed**. Net: J and K need Lake Providence's council to vote itself smaller first. Treat them as dead.
- **Signature burden and electorate:** H-K have 500-900 signatures to collect and an electorate large enough to be a real, contested election.
- **Recommendation unchanged:** B/C stay the base case. H/I are the "if needed" expansion; J/K only if LP agrees.

### 2b. Options L, M, S and the group-quarters problem (added v0.4)

- **L and M (draft corridor):** North area B plus every block within 3.5 km of Transylvania (L) and Sondheimer (M), joined by the cheapest chain of whole census blocks that follows state highways (cost 1 per block on a highway, 8 elsewhere). It threads along US-65 on the east side of Lake Providence, one block wide in places. Contiguous on paper [V R.S. 33:1(A)(1)] but exactly the shape Lake Providence would show a judge under R.S. 33:4. Treat it as a placeholder for the surveyor (issue 13).
- **S (south alone):** every non-town block south of latitude 32.72. A second village with its own petition. No wrap, no corridor, no Lake Providence exhibit. See the [south end plan](SOUTH_END_PLAN.md).
- **The 1,590-person block, identified:** GEOID 220350002002002, about 16 sq mi, 0 housing units. **The Census Bureau's own 2020 redistricting data (table P5) puts all 1,590 people in group quarters, every one of them in "correctional facilities for adults" [V]**; juvenile, nursing, other institutional, college, military and other types are all 0. Reproduce it with [tools/census_group_quarters.py](../tools/census_group_quarters.py). That the facility is specifically the Riverbend Detention Center is an inference [S]: Its cluster of large buildings (each roughly 3,000 to 4,700 square meters, from the Microsoft footprints) sits at roughly 32.739 N, 91.178 W on US-65 near Hollybrook Road, next to where the Census geocoder puts 219 Hollybrook Rd, the address the sheriff's office gave for the detention center. The sheriff lists the men's facility at 9450 Highway 65 S and the women's at 9452 [2019 student memo, [Riverbend Detention Center memo](https://incarcerationtransparency.org/wp-content/uploads/2024/06/Riverbend-Detention-Center-Memo.pdf)]. Capacity is 1,340 to 1,362 beds on Jaildata and InmateAid, and the parish bought the private prison in 2013 and houses state (DOC) prisoners there under a 2012 deal [S, same memo]. The count of 1,590 is the April 2020 census count. The Census file now confirms the *type*; only the sheriff confirms which facility (see [emails/03-sheriff.md](emails/03-sheriff.md)). Both the block and an approximate facility outline are now layers in the QGIS project. Whether institutionalized people are "inhabitants" for the 200-person test and the village/town/city class [V R.S. 33:341] is not settled in anything we read; ask counsel. Louisiana generally suspends voting rights of people imprisoned for a felony conviction while pretrial detainees can vote [E, confirm with the Registrar], so the facility adds little to signatures or the vote. A facility inside a new municipality also brings the sheriff into the politics. **Shape matters:** the block is not just the facility. It is a long strip along US-65 and the river, from just south of the Lake Providence limit to below Transylvania, with the facility near its north end. That strip is exactly the one-block corridor that options L and M use to reach Transylvania, so L and M are really "north plus the detention-center block", and S includes the whole strip.
- **E and F repaired (issue 11):** the build script now adds the fewest connecting blocks needed, so both are one contiguous area (306 and 334 people). They are still no better than B and C. A licensed surveyor must still confirm the boundary against block edges.

```mermaid
flowchart LR
    CEN[Census count of inhabitants] --> GQ{Block has zero housing units and 100 or more people?}
    GQ -- Yes: 1,590 block --> G[Group quarters - counted, not electors]
    GQ -- No --> HH[Household population]
    HH --> EL[Estimated electors - signatures and vote]
    G --> CL[Maybe counts toward 200 and class - ask counsel]
    HH --> CL
```

### 3.1 Choosing a path

```mermaid
flowchart TD
    Q{What matters most} --> A1[Lowest legal risk]
    Q --> A2[Most inhabitants in one town]
    Q --> A3[Two local governments are fine]
    A1 --> P1[Path 1 incorporate B or C]
    A2 --> P2[Path 2 incorporate D or option I]
    A3 --> P3[B plus S as two villages]
    P1 -.-> F4[Fallback path 4 special districts]
    P2 -.-> F5[Long shot path 5 new parish]
    P3 --> IGA[Intergovernmental agreement for sheriff and clerk]
    classDef good fill:#d4edda,stroke:#2e7d32
    classDef warn fill:#fff3cd,stroke:#ef6c00
    class P1,P3 good
    class P2 warn
```

## 3. Other viable paths (compared)

| Path | What it is | Legal route | Verdict |
|---|---|---|---|
| **1. Incorporate B/C** | New Lawrason-Act village on ~360 people | R.S. 33:1-33:6, no legislature needed | **Recommended** |
| 2. Incorporate D | Town of ~3,872 (class "town": >1,000 and <5,000 [V R.S. 33:341]) | Same statute | Bigger revenue, but 634 signatures, hits Lake Providence's tax/aid base directly, strongest 33:4 "adverse effects" challenge. Effectively a Polk-Parish-lite without the constitutional amendment. Revisit only if B/C stalls. |
| 3. Annex to Lake Providence | Opposite of independence | R.S. 33:172 (needs contiguity, majority of voters/owners, 25% of value) [S] | Not what you want; listed so you know it is the other side's counter-move. |
| 4. Special districts only | Fire / recreation / road-lighting districts for the north | Parish police jury creates | Fallback with zero litigation risk, but no self-government. |
| 5. Parish secession (old Polk Parish plan) | New parish from East Carroll | Const. Art. VI s1(B), legislature + 2/3 in both | Very hard; keep as long-term leverage. |

---

## 4. Governance the new village would get

```mermaid
flowchart TD
    G[Governor - appoints first officers, R.S. 33:6] --> M[Mayor - elected at large]
    G --> A[3 aldermen - village class, R.S. 33:382]
    G --> P[Chief of police]
    M -->|appoints with board approval, R.S. 33:386| CL[Clerk]
    M -->|appoints with board approval| TC[Tax collector]
    A -->|majority is quorum, mayor breaks ties, R.S. 33:405| M
    CL --> AUD[LLA filings - certification or compilation by revenue]
    P -.->|cheaper option| SH[Contract with sheriff or marshal]
```


### 4.1 Village, town or city

```mermaid
stateDiagram-v2
    [*] --> Unincorporated
    Unincorporated --> Village: 201 to 1000 inhabitants
    Unincorporated --> Town: 1001 to 4999 inhabitants
    Unincorporated --> City: 5000 or more inhabitants
    Village --> Town: grows past 1000
    Town --> City: grows past 5000
    Village --> [*]
```

Under the Lawrason Act (default for new municipalities):
- **Village** = 1,000 or fewer inhabitants [V R.S. 33:341]. Officers: **mayor, 3 aldermen, chief of police, tax collector, clerk** [V R.S. 33:381-382]. Mayor and chief of police are elected at large. Clerk and tax collector are appointed by the mayor with board approval [V 33:386]. Quorum = majority of the board, mayor breaks ties [V 33:405].
- A village can run lean: contract the sheriff for law enforcement instead of a police department [E]; clerk part-time.
- Taxes available: up to **7 mills** property tax [V R.S. 33:2801] and a sales tax up to 2.5% with voter approval (a majority of those voting) [V per agent reading of R.S. 47:338.1; confirm]. Revenue sharing from the state [S].

---

## 5. Step-by-step plan

```mermaid
flowchart TD
    P0[Phase 0 - counsel, chairperson, surveyor, assessor value, services plan, canvass] --> F[File petition with Secretary of State]
    F --> N[SOS notice of filing date within 10 business days]
    N --> R[Registrar reports elector count within 10 business days]
    R --> NT[14-day written notice to registrar]
    NT --> SIG[Collect signatures - 25 percent of electors, 180-day limit]
    SIG --> CH{Registrar certifies 25 percent?}
    CH -- No --> EX[60-day extension]
    EX --> CH2{Still short?}
    CH2 -- Yes --> BAR1[No petition for the area for 2 years]
    CH2 -- No --> GOV
    CH -- Yes --> GOV[Governor reviews and calls special election]
    GOV --> V{Majority of area electors votes yes?}
    V -- No --> BAR2[No petition for 2 years]
    V -- Yes --> PUB[Publish result in parish journal]
    PUB --> W{Lawsuit filed within 30 days?}
    W -- Yes --> LIT[District court, appeal - months to years]
    LIT --> W2{Incorporation upheld?}
    W2 -- No --> BAR3[Denied - no petition for 2 years]
    W2 -- Yes --> BORN
    W -- No --> BORN[Municipality incorporated - filings to SOS]
    BORN --> APP[Governor appoints officers, they post bond]
    APP --> ORG[First meetings, budget, LLA registration, LMA training]
    ORG --> EL[First general municipal election - date to be confirmed]
    classDef bad fill:#f8d7da,stroke:#c62828
    class BAR1,BAR2,BAR3 bad
```


### 5.1 Who does what, in order

```mermaid
sequenceDiagram
    participant C as Chairperson
    participant S as Secretary of State
    participant R as Registrar of Voters
    participant G as Governor
    participant E as Electors
    participant D as District court
    C->>S: File petition, not in a blackout window
    S-->>C: Filing date notice
    R-->>C: Elector count
    C->>R: 14 day notice then signed petition
    R->>G: Certificate of 25 percent
    G->>E: Special election
    E-->>C: Result
    C->>C: Publish once in parish journal
    D-->>C: Any suit must be filed within 30 days
    C->>S: File petition, results and notice
    G->>C: Appoints officers who give bond
```

### 5.2 What the court asks if someone sues under R.S. 33:4

```mermaid
flowchart TD
    SUIT[Elector, landowner or town sues within 30 days] --> T1{Statute followed?}
    T1 -- no --> LOSE[Incorporation denied, 2 year bar]
    T1 -- yes --> T2{Can the village provide the proposed services in reasonable time?}
    T2 -- no --> LOSE
    T2 -- yes --> T3{Reasonable given adverse effects on neighbors?}
    T3 -- no --> LOSE
    T3 -- yes --> WIN[Incorporation upheld]
    classDef bad fill:#f8d7da,stroke:#c62828
    classDef good fill:#d4edda,stroke:#2e7d32
    class LOSE bad
    class WIN good
```

### 5.3 Petition blackout windows around the 2027 elections

```mermaid
gantt
    title Conservative filing blackouts and the safe window
    dateFormat YYYY-MM-DD
    axisFormat %b %d
    section Blackout
    Feb 6 election  :crit, k1, 2027-01-24, 2027-02-16
    Mar 13 election :crit, k2, 2027-02-28, 2027-03-23
    Apr 17 election :crit, k3, 2027-04-04, 2027-04-27
    May 29 election :crit, k4, 2027-05-16, 2027-06-08
    section Safe
    File here       :done, s1, 2027-02-17, 2027-02-27
```

### Phase 0 - Foundations (Dec 2026 - Jan 2027)
1. **Hire counsel**: Louisiana municipal/election attorney; ask them to review R.S. 33:1-33:7 and the 33:4 reasonableness test, and to read *Broome v. Rials* (La. Apr. 26, 2024).
2. **Pick chairperson and vice chairperson** (required on the petition [V]). Choose people who live in the area and are registered voters.
3. **Lock the name** "Louisiana City" [petition item: corporate name, V 33:1(A)(5)]. Check for conflict with existing municipal names; note a village is not a "city" under 33:341 - the name is allowed but expect questions.
4. **Finalize boundary** (B or C) with a licensed surveyor: legal description + map + contiguity statement + list of parishes (East Carroll only) [V 33:1(A)(1)].
5. **Get the assessed value** of immovable property in the area from the East Carroll Parish Assessor [V 33:1(A)(3)].
6. **Draft the public-services plan** [V 33:1(A)(4)] - the document *Broome v. Rials* turned on. Be concrete: what services (roads? streetlights? contract policing? water?), who provides them, a 3-year budget (see section 8).
7. **Canvass the area** privately: who lives there, are they registered, who supports it. Run a **voter-registration drive**: unregistered adults do not count as "electors," so registering supporters changes the 25% base (and the election electorate).
8. Download the SOS petition form (Rev. 08/25, 5 pages): https://www.sos.la.gov/media/32xddyrz/incorporation-petition.pdf and the chairperson affidavit (Rev. 7-16): https://www.sos.la.gov/media/gbtotyss/incorporation-petition-chairperson-affidavit-form.pdf [V]. It asks for the desired name and parishes, a population figure and assessed value, the chairperson and vice chairperson, Attachment A (legal description, map, contiguity statement), Attachment B (services list and plan, free-form, no template), signature pages of 15 lines, and a registrar certification page per parish. The old URL returns 404; current links are on the SOS election guides page: https://www.sos.la.gov/elections-voting/election-guides-handbooks

### Phase 1 - File and collect (Feb - Apr 2027)
9. **File the petition with the Secretary of State first.** *No signatures may be collected until the chairperson receives the SOS notice of the filing date* [V 33:1(B)]. SOS notifies within 10 business days.
   - **Do not file from 13 days before through 10 days after any election** [V 33:1(B)(1)(c)]. The statute does not say whether "any election" means in the area or statewide. The official 2027 calendar [V, SOS revised 12/2026] has Feb 6 and Mar 13 (special legislative, other parishes only), **Apr 17** (municipal primary), **May 29** (municipal general), **Oct 9** and **Nov 20**. Conservative blackouts: Jan 24-Feb 16, Feb 28-Mar 23, Apr 4-27, May 16-Jun 8. **Safe filing window: Feb 17-27, 2027** (or before Jan 24). Ask the SOS in writing which reading it uses.
10. Registrar of Voters reports the elector count within 10 business days [V]. **Now you know the real signature target** (25%).
11. **Give written notice to the registrar at least 14 days before submitting** [V 33:1(C)(2)].
12. **Collect signatures.** You have 180 days from the SOS notice [V 33:1(C)(2)(a)]; with ~60 needed you only need weeks. Collect well beyond 25% (aim 40%+) - the registrar strikes invalid/duplicate signatures, and signers may withdraw within 5 days of submission [V 33:1(D)]. Include the affidavit that no signatures predate the SOS notice [V].
13. **Submit to the registrar.** If under 25% you get 60 more days; if still short, no petition for the area for 2 years [V 33:2(B)].

### Phase 2 - Certification and election (Apr - Nov 2027)
14. Registrar certifies and forwards to the **governor** [V 33:2(C)].
15. Governor checks compliance, including >200 inhabitants, and **calls a special election for the next possible special-election date under R.S. 18:402** [V 33:3(A)]. Fall 2027 dates from the official calendar [V]: **Oct 9** (proposition and specials deadline Jul 6) or **Nov 20** (deadline Sep 20); spring 2028 dates are not yet published. Election cost falls on East Carroll Parish [V 33:3(B)]. Municipal elections are **not** held in fall 2027 - Oct 9 is the gubernatorial primary - so incorporation rides a statewide ballot date.
16. **Campaign.** Only electors inside the boundary vote; ~235 electors means roughly 60-120 votes decide it. Turnout operation matters more than advertising.
17. **Vote**: majority of those voting. If it fails, no petition for any part of the area for **2 years** [V 33:3(C)].

### Phase 3 - Challenge window and birth (Nov 2027 - ?)
18. Chairperson **publishes the result once in the parish official journal**. Incorporation takes effect **30 days after publication** unless a challenge is filed and served on the chairperson within those 30 days [V 33:3(D)].
19. **Challenge risk** [V 33:4]: any area elector, landowner, or affected municipality/official (Lake Providence, the police jury) may sue in the district court. Court tests: statute followed; village can likely provide proposed services in a reasonable time; incorporation reasonable given adverse effects on neighbors. Have counsel ready, and budget for it (section 8).
20. If no suit: the village is a municipal corporation. Chairperson files petition, certified results, and publication notice with the SOS [V 33:3(E)].

### Phase 4 - Standing up the government (first 6 months after birth)
21. **Governor appoints** mayor, aldermen, chief of police, etc.; they post bond [V 33:6]. Ask the governor's office early; propose the committee's chosen slate.
22. First meetings: adopt ordinances (meeting schedule, compensation [33:404.1, S], fiscal year, bank account), appoint clerk and tax collector [V 33:386], hire an attorney, enroll in LMA training and the LMA risk program [S].
23. Adopt first budget; notify the **Louisiana Legislative Auditor** and register for annual filing (see section 8).
24. Contract services: sheriff for law enforcement, parish/DOTD for roads (roads stay with their current owners unless transferred), water from an existing provider (no new system - a 25+ person system is regulated).
25. Ask LDR / parish about collecting any municipal sales tax, and the Revenue Sharing Fund about eligibility and timing for a new municipality [open question].

### Phase 5 - First elected government (date uncertain)
26. Officers appointed under 33:6 serve until the **next general municipal election** and until successors take their oaths [V]. R.S. 33:383(A)(1) sets municipal elections every 4 years on the R.S. 18:402(D) date, officers seated July 1 [V]. The spring 2027 municipal election (Apr 17 / May 29) comes before any new village can exist [V calendar]; the gubernatorial-year opt-in plan had to be filed by Jan 12, 2027 and moves existing towns to fall 2031 with terms to Jul 1, 2032 [V 33:383(A)(3)]; a not-yet-existing village cannot use it. **Best reading [E]:** the first general municipal election is the next regular spring cycle, **spring 2031**, officers seated **Jul 1, 2031** - about **3.5 years** of governor-appointed government for a village born in late 2027. Counsel must confirm the exact date because 18:402(D) is written for odd non-gubernatorial years and was amended by Acts 2025 No. 386 and Acts 2026 No. 7.

---

## 6. Election timeline (target case)

```mermaid
gantt
    title Louisiana City - target timeline (dates to be confirmed with the SOS)
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    section Prepare
    Counsel, surveyor, assessor, services plan, canvass :a1, 2026-12-15, 2027-02-16
    section Petition
    File with SOS in the Feb 17-27 window                :a2, 2027-02-17, 2027-02-27
    Registrar count and 14-day notice                    :a3, 2027-02-27, 2027-03-31
    Collect signatures                                   :a4, 2027-03-31, 2027-05-01
    Registrar certification and governor review          :a5, 2027-05-01, 2027-07-06
    section Election
    Petition blackout around Apr 17 municipal primary   :crit, b1, 2027-04-04, 2027-04-27
    Special election Oct 9 or Nov 20 2027                :milestone, b2, 2027-10-09, 0d
    Publish result, 30-day challenge window              :b3, 2027-10-10, 2027-11-15
    section Stand-up
    Governor appoints officers, first meetings           :c1, 2027-11-15, 2028-02-15
    Appointed council governs until spring 2031 election :c2, 2028-02-15, 2031-07-01
    section Risk
    If sued - St. George took about 4.5 years            :crit, d1, 2027-11-01, 2032-04-30
```


### 6.1 Key dates

```mermaid
timeline
    title Target timeline
    2026 : Dec - counsel, surveyor, canvass
    2027 : Feb 17 to 27 - file with SOS : Mar to May - signatures and certification : Jul 6 - call deadline for Oct 9 : Oct 9 or Nov 20 - special election : Dec - officers appointed
    2028 : First budget : Contracts with sheriff and parish
    2031 : Spring - first general municipal election : Jul 1 - elected officers seated
```

| When | Event |
|---|---|
| Dec 2026 - Jan 2027 | Counsel, chairperson, surveyor, assessor value, services plan, canvass, registration drive |
| Feb 17-27 2027 | **File petition with SOS** (between the Feb 6 / Mar 13 and Apr 17 blackouts, conservative reading) |
| ~Mar 2027 | SOS notice of filing date (within 10 business days); registrar elector count (10 business days) |
| Mar - Apr 2027 | 14-day notice to registrar; collect signatures (weeks) |
| ~May 2027 | Submit signatures to registrar (not on the Apr 17 or May 29 election days) |
| May - Jul 2027 | Registrar certification, governor review; governor must be able to call by **Jul 6** for Oct 9 [V calendar] |
| **Oct 9 or Nov 20, 2027** | **Special election** (verify with SOS) |
| +~10 days | Publish result in parish journal |
| +30 days | Incorporation effective if no suit |
| Dec 2027 - Jan 2028 | Governor appoints officers; first meeting |
| 2028 - Jun 2031 | Appointed council governs until the first general municipal election, **spring 2031** [E] |
| If sued | Add months to **years** (St. George ~4.5 years [S]) |

Date source: official SOS 2027 election calendar (revised 12/2026), read in full [V]; it says dates are subject to change by the Legislature. 2028-2029 calendars are not yet read. **Confirm every date with the SOS Elections Division and counsel.**

---

## 7. Politics and opposition (read before you file)

### 7.1 Who has a stake

```mermaid
mindmap
  root((Stakeholders))
    Supporters
      Residents who sign
      Chairperson and vice chairperson
      Voters registered in the area
    Likely opponents
      Town of Lake Providence
      Police jury
      Large landowners
    Deciders
      Registrar of Voters
      Governor
      District court
    Helpers
      Municipal attorney
      Surveyor
      Louisiana Municipal Association
```

- **Lake Providence / police jury** are the likely opponents; a loss of the northern tax base is their "adverse effect" argument. Pre-negotiate: offer an intergovernmental agreement (roads, sheriff, fire) before filing.
- **Landowners** inside the boundary can sue; many large farms/hunting clubs have few residents but real standing. Find them first; consider drawing around hostile ownerships if population allows.
- **Voters outside the boundary have no vote** - but they will lobby the governor and legislators. Expect a bill to change incorporation law if this succeeds (St. George triggered such efforts).
- Be transparent about the village's purpose and costs; the fastest way to lose in court is a thin services plan.

---

## 8. Budget (all [E] unless noted - replace with quotes)

```mermaid
flowchart LR
    subgraph Pre[One-time - citizen funded 21k to 62k]
      L1[Attorney 15-40k]
      L2[Surveyor 3-10k]
      L3[Canvass and filings 3-12k]
    end
    subgraph Risk[Litigation reserve 50k to 250k plus]
      R1[33:4 challenge]
    end
    subgraph Y1[Year 1 operating 24k lean to 118k fuller]
      O1[Clerk, stipends, insurance]
      O2[Legal, CPA, sheriff contract]
    end
    subgraph Rev[Revenue]
      V1[Revenue sharing 4-12k]
      V2[Voter-approved property tax up to 7 mills]
      V3[Voter-approved sales tax up to 2.5 percent]
      V4[Franchise fees, fines, grants]
    end
    Pre --> Risk --> Y1
    Rev --> Y1
```


### 8.1 Lean first-year budget by line

```mermaid
pie showData
    title Lean first-year operating budget about 24,300 dollars
    "Clerk" : 9000
    "Mayor and aldermen stipends" : 4800
    "Insurance" : 4000
    "Legal" : 3000
    "CPA help" : 1500
    "Office and training" : 2000
```

### 8.2 One-time costs, low versus high

```mermaid
xychart-beta
    title "One-time pre-incorporation costs in dollars"
    x-axis [Attorney, Surveyor, Filings, Canvass, Publication]
    y-axis "Dollars" 0 --> 45000
    bar [15000, 3000, 1000, 2000, 300]
    bar [40000, 10000, 3000, 8000, 1500]
```

### 8.3 Who pays for what

```mermaid
flowchart LR
    CIT[Citizens committee] --> PRE[Attorney, surveyor, canvass]
    PAR[East Carroll Parish] --> ELE[Cost of the special election]
    LIT[Litigation reserve] --> SUIT[Defense of a 33:4 suit]
    STATE[State revenue sharing] --> VIL[Village general fund]
    TAX[Voter-approved taxes] --> VIL
    VIL --> OPS[Clerk, insurance, legal, sheriff contract]
```

### 8a. One-time pre-incorporation costs (citizen-funded)

| Item | Low | High | Notes |
|---|---|---|---|
| Municipal/election attorney (petition, services plan review, SOS/governor liaison) | $15,000 | $40,000 | Quotes needed |
| Licensed surveyor: legal description + map | $3,000 | $10,000 | ~116-130 sq mi, block-line based |
| Assessor value report, records, filing, mailings, notices, petition printing | $1,000 | $3,000 | |
| Canvass / voter-registration drive / signage | $2,000 | $8,000 | Volunteers reduce this |
| Publication of results in parish journal | $300 | $1,500 | |
| **Subtotal** | **~$21,000** | **~$62,500** | |
| **Litigation reserve** (defense of 33:4 challenge) | $50,000 | $250,000+ | St. George took 4.5 years; a small-area suit may be much cheaper, but budget for it or have counsel on contingency/pro-bono |
| East Carroll Parish cost of special election | (parish pays) | | ~$10k-$30k stand-alone, lower if on a statewide date [E/S] |

### 8b. First-year village operating budget (illustrative)

| Line | Lean | Fuller |
|---|---|---|
| Clerk (part-time) | $9,000 | $24,000 |
| Mayor / 3 aldermen stipends | $4,800 | $15,000 |
| Insurance (liability/bond, LMA program) | $4,000 | $10,000 |
| Legal / municipal attorney | $3,000 | $10,000 |
| CPA compilation or certification help | $1,500 | $8,000 |
| Sheriff contract / marshal | $0 | $30,000 |
| Street lights, signs, minor roads (if village takes any) | $0 | $15,000 |
| Office, website, notices, supplies, training | $2,000 | $6,000 |
| **Total** | **~$24,300** | **~$118,000** |

### 8c. Revenue (what could pay for it)

| Source | Estimate | Basis |
|---|---|---|
| State revenue sharing | ~$4,000/yr at 360 people; ~$20-25k at 3,500-5,000 [E] | Fund is $90M, 80% by population and 20% by homestead to parishes; East Carroll gets only **$131,028**, and a third of the excess goes to incorporated municipalities pro rata by population, shared with Lake Providence (~3,587 people) [V FY2025-26 Act 280]. Population is the LSU AgCenter estimate and applies the **next fiscal year** [V]; a new village waits at least one year [E] |
| Property tax (up to 7 mills [S]) | 1 mill parish-wide = ~$69.5k; the village gets only its own area's value - **get from assessor** | Parish assessed value 2024 is $69,525,933 [V]; parish millage already totals 38.57 police jury + 12.85 sheriff [V]. Farm and hunting land assess low |
| Municipal sales tax (voter-approved [S]) | likely small | Parish-wide local tax is already 5% (school board 3%, police jury 1%, sheriff 1%) [V LLA audits]; rural areas total 10%, Lake Providence 12% [S]. Sheriff's 1% yields ~$783k parish-wide, so 1% in a 360-person farm area is tiny [E] |
| Utility franchise fees, occupational/alcohol licenses, fines | small | |
| Grants, donations, partnerships | variable | State/federal small-community programs |

**Honest read:** a lean village (~$24k/yr) is plausible on revenue sharing + a modest millage + volunteers. A "full" village is not funded by this tax base. Residents would pay parish taxes **plus** any village tax.

### 8d. Audit threshold [V R.S. 24:513(J)(1)(c)]
- Revenue **<= $75,000**: no audit; file a certification and sworn financial statements (R.S. 24:514).
- **> $75,000 to < $200,000**: annual compilation.
- $200,000 to < $500,000: annual review. $500,000+: annual audit. (CPI adjustment from July 1, 2027; check enrolled 2026 HB 1045.)

---

## 9. Open questions (research before filing)

Status after the v0.4 research pass. Each open item is a [GitHub issue](https://github.com/wbp318/eastcarroll-parish-louisiana-city-project/issues).

| # | Question | Status |
|---|---|---|
| 1 | First general municipal election after incorporation (issue 1) | **Worked out [E]:** appointed officers until the spring 2031 cycle (section 5 step 26). Counsel to confirm |
| 2 | 2027 election dates and blackout windows (issue 2) | **Resolved [V]** from the official SOS calendar; 2028 spring dates unpublished. Open: does "any election" mean statewide |
| 3 | Revenue sharing eligibility and population (issue 3) | **Mostly resolved [V]:** next-fiscal-year effect; tiny amounts (section 8c). Treasury to confirm timing for a new village |
| 4 | Minimum distance or area rule (issue 4) | **Resolved [V]:** none in R.S. 33:1-33:7 or 33:341. Only >200 inhabitants, contiguous unincorporated area, 25% signatures; the check is the R.S. 33:4(D) reasonableness test. Const. Art. VI not read |
| 5 | Registrar elector count and assessed value (issue 5) | **Cannot be researched online; requests drafted** in [RECORDS_REQUESTS.md](RECORDS_REQUESTS.md) (Registrar, Assessor, with the map and block list). Parish population 7,459 (2020), est. 6,760 (2025) [S] |
| 6 | Sales tax split and millage (issue 6) | **Resolved [V/S]** (section 8c) |
| 7 | Water, sewer, roads (issue 7) | **Partial:** Transylvania served by East Carroll Water System South, which buys from Lake Providence [S]; parish roads by police jury [V]; rural north and Sondheimer water and all wastewater unknown. Provider questions drafted in [RECORDS_REQUESTS.md](RECORDS_REQUESTS.md) section 7; filled into the [services plan template](SERVICES_PLAN_TEMPLATE.md) |
| 8 | Recent bills (issue 8) | **Mostly resolved:** R.S. 33:1-33:7 show no 2025 or 2026 amendments [V]. Acts 2025 No. 354 changed R.S. 33:383 [V]. 2026: HB 842, the Election Code revision (Acts 2026 No. 7 [S]), cancelled the 2026 U.S. House party primaries and touched R.S. 18:402; HB 400 would limit bond and tax elections to scheduled dates [S]; no 2026 bill on incorporation found. Re-check the 2027 regular session |
| 9 | SOS petition form (issue 9) | **Resolved [V]:** form and affidavit found (section 5 phase 0). No official services-plan template exists, so we wrote one: [SERVICES_PLAN_TEMPLATE.md](SERVICES_PLAN_TEMPLATE.md) |
| 10 | Name "Louisiana City" (issue 10) | **Resolved [V/S]:** no statute restricts a new municipality's name (R.S. 33:1(A)(5) only requires one; R.S. 33:8 covers renames). Census TIGER 2024 lists 489 Louisiana places and none contains "Louisiana"; six end in "City" (Amite City, Bossier City, Bridge City, Junction City, Morgan City, Oil City) and Junction City is a village [S]. Not checked against SOS business filings or GNIS |
| 11 | E/F contiguity (issue 11) | **Fixed in the maps**; surveyor still needed |
| 12 | De-annexation for J/K (issue 12) | **Resolved [V]:** only the town can do it, by ordinance, using the annexation procedure including a petition of a majority of voters, a majority of resident owners and 25% of value (section 2a). Must finish before filing. J/K effectively dead |
| 13 | Narrow corridor (issue 13) | **Draft drawn** as options L/M; surveyor must redraw |

The 1,590-person block (section 2b) is now identified as the Riverbend Detention Center [S]; confirm with the Census Bureau group-quarters file and the sheriff, and ask counsel whether those residents count as inhabitants.

```mermaid
flowchart LR
    I1[Issue 1 first election] --> R1[Worked out]
    I2[Issue 2 dates] --> R2[Resolved]
    I6[Issue 6 taxes] --> R2
    I3[Issue 3 revenue sharing] --> R3[Mostly resolved]
    I11[Issue 11 contiguity] --> R2
    I13[Issue 13 corridor] --> R3
    I5[Issue 5 registrar and assessor] --> H[Needs a human]
    I7[Issue 7 utilities] --> P[Partial]
    I12[Issue 12 de-annexation] --> P
    I4[Issues 4 8 9 10] --> L[Legal review pending]
    classDef ok fill:#d4edda,stroke:#2e7d32
    classDef warn fill:#fff3cd,stroke:#ef6c00
    classDef bad fill:#f8d7da,stroke:#c62828
    class R1,R2,R3 ok
    class P,L warn
    class H bad
```

## 10. Source list
- R.S. 33:1 https://legis.la.gov/Legis/LawPrint.aspx?d=88644 - 33:2 ...d=89485 - 33:3 ...d=90107 - 33:4 ...d=90469 - 33:5 ...d=91269 - 33:6 ...d=91316 - 33:7 ...d=91364
- R.S. 33:341 ...d=90178 - 33:381 ...d=90347 - 33:382 ...d=90367 - 33:383 ...d=90382 - 33:386 ...d=90395 - 33:405 ...d=90486 - 33:172 ...d=89389 - 33:2801 ...d=90037
- R.S. 24:513 https://legis.la.gov/Legis/LawPrint.aspx?d=84127 - R.S. 18:402 https://legis.la.gov/legis/Law.aspx?d=81545
- *Broome v. Rials* https://supreme.justia.com/cases/louisiana/supreme-court/2024/2023-c-01108.html
- SOS 2027 election calendar (read in full, revised 12/2026): https://www.sos.la.gov/media/byfpyc5f/elections-calendar-2027.pdf
- R.S. 18:402 ...d=81545 - R.S. 33:171, 33:176, 33:178 ...d=89388 and nearby (de-annexation)
- Revenue sharing, FY2025-26 Act 280 (HB 462): https://www.treasury.la.gov/_files/ugd/d75eaf_17139b20c07046bd8129e907c5b64720.pdf
- Parish sales tax and millage: Legislative Auditor reports for the East Carroll school board, police jury and sheriff (see the research notes in [south end plan](SOUTH_END_PLAN.md) section 7)
- Census 2020 blocks (TIGER 2024 tabblock20), population totals reconcile to East Carroll 7,459.
