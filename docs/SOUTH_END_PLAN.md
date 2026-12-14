# South End Plan - bringing Transylvania, Sondheimer and the south parish into the incorporation

*Draft v0.4 - 2026-12-14. Companion to [PLAN.md](PLAN.md). Planning document, not legal advice.*

**Confidence tags:** **[V]** verified in primary text we read - **[S]** secondary source, confirm - **[E]** our estimate.

**Goal:** add inhabitants by including the south end of East Carroll Parish (Transylvania about 8 mi and Sondheimer about 15 mi south of Lake Providence). **Core finding:** the south end adds a lot of *counted* people but very few *voters*, because one census block there holds **1,590 people and zero housing units**. The 2020 Census says all 1,590 are in **correctional facilities for adults** [V, table P5]; the facility is the **East Carroll Riverbend Detention Center** on US-65 near Hollybrook Road [S: sheriff address 9450 Highway 65 S, 1,340 to 1,362 beds, building footprints and the Census geocoder agree; see [PLAN.md](PLAN.md) section 2b]. Plan around that.

```mermaid
flowchart TD
    G([Goal: more inhabitants by adding the south end]) --> F1{Which people count?}
    F1 --> Q1[Counted inhabitants: 2020 census, includes the 1,590 block]
    F1 --> Q2[Electors who sign and vote: household population only]
    Q1 --> L1[Helps the more-than-200 test and the village-town-city class]
    Q2 --> L2[Sets signatures, the vote, and real tax base]
    L1 --> D{Pick a structure}
    L2 --> D
    D --> P1[1 One municipality - narrow road corridor, options L and M]
    D --> P2[2 One municipality - wide west wrap, options H and I]
    D --> P3[3 Two villages - B north plus S south]
    D --> P4[4 Take Lake Providence blocks too - J and K]
    classDef warn fill:#fff3cd,stroke:#ef6c00
    classDef bad fill:#f8d7da,stroke:#c62828
    classDef good fill:#d4edda,stroke:#2e7d32
    class P1 warn
    class P2 warn
    class P3 good
    class P4 bad
```

---

## 1. Why the south end is hard to attach to the north

- Lake Providence sits between the north and the south. A single municipality must be **contiguous** [V R.S. 33:1(A)(1)] and may only cover **unincorporated** land [V R.S. 33:1], so it has to go **around** the town: either a wide wrap on the west (H, I) or a one-block-wide strip along US-65 on the east (L, M).
- The statute also freezes annexation by any municipality of a petitioned area once the petition is filed [V R.S. 33:1(G)], so Lake Providence cannot "swallow" the corridor after you file.
- Lake Providence can sue under R.S. 33:4 (adverse effects on neighbors). A boundary that visibly wraps its town is the best exhibit for that suit.

## 2. The six south-end structures, side by side (2020 census blocks)

Electors are scaled from the parish voter ratio and **exclude the 1,590 group-quarters block** [E]. Signatures are 25% of electors [V R.S. 33:1(C)(1)]. Replace every estimate with the Registrar's count.

| Opt | Structure | Pop (counted) | of which group quarters | Household pop | Est. electors | ~25% sigs | Sq mi | Verdict |
|---|---|---|---|---|---|---|---|---|
| B | North only (base case) | 359 | 0 | 359 | 235 | 59 | 116 | Safest; small |
| **S** | **South end alone (lat < 32.72)** | 2,515 | 1,590 | 925 | 605 | 152 | 233 | **Second village; no wrap** |
| L | North + 1-block road corridor + Transylvania | 2,175 | 1,590 | 585 | 383 | 96 | 145 | Legal on paper; "shoestring" shape is litigation bait |
| M | L + Sondheimer | 2,252 | 1,590 | 662 | 433 | 109 | 157 | Same as L, longer |
| H | North + west wrap + Transylvania | 3,142 | 1,590 | 1,552 | 1,016 | 254 | 247 | Big, contested |
| I | H + Sondheimer | 3,493 | 1,590 | 1,903 | 1,245 | 312 | 330 | Most real inhabitants in one village |
| D | Entire rural parish | 3,872 | 1,590 | 2,282 | 1,493 | 374 | 439 | Maximum; strongest 33:4 challenge |

Maps: QGIS layers B, L, M, S, H, I, D in [gis/louisiana_city.qgz](../gis/louisiana_city.qgz); layout PDFs [gis/out/layout_*.pdf](../gis/out). Options L and M are **draft** road-following boundaries drawn by a shortest-path script over whole census blocks ([gis/build_project.py](../gis/build_project.py)); a surveyor must redraw them.

### 2.1 Estimated electors and signatures

```mermaid
xychart-beta
    title "South end structures - estimated electors and signatures"
    x-axis [B, S, L, M, H, I, D]
    y-axis "People" 0 --> 1600
    bar [235, 605, 383, 433, 1016, 1245, 1493]
    bar [59, 152, 96, 109, 254, 312, 374]
```

### 2.2 Where the rural parish population sits

```mermaid
pie showData
    title Rural parish 3,872 people by kind
    "Facility block near Transylvania" : 1590
    "North of the lake option B" : 359
    "Rest of rural parish households" : 1923
```

### 2.3 How the south joins the north

```mermaid
flowchart LR
    N[North area B] --- LP[Town of Lake Providence]
    N -->|west wrap| W[H and I]
    N -->|one block road strip on US-65| C[L and M]
    W --> SOUTH[Transylvania and Sondheimer]
    C --> SOUTH
    SOUTH --- SS[S south end alone]
    LP -->|only if the town shrinks| JK[J and K]
```

### Class and officers depend on which count is used

A municipality with **1,000 or fewer inhabitants is a village; more than 1,000 and under 5,000 is a town; 5,000+ is a city** [V R.S. 33:341]. Counting the 1,590 block or not flips L, M and S between village and town, and J/K between town and city:

| Option | Counted | Household only | Class either way? |
|---|---|---|---|
| B | 359 | 359 | village |
| L / M / S | 2,175 / 2,252 / 2,515 | 585 / 662 / 925 | town if counted, village if not |
| H / I | 3,142 / 3,493 | 1,552 / 1,903 | town |
| J / K | 5,134 / 5,485 | 3,544 / 3,895 | city if counted, town if not |

```mermaid
flowchart LR
    C[Census count includes group quarters] --> T{Total inhabitants}
    T -- 200 or fewer --> NO[Cannot incorporate]
    T -- 201 to 1000 --> V[Village - mayor and 3 aldermen]
    T -- 1001 to 4999 --> TW[Town - larger board, see R.S. 33:382]
    T -- 5000 or more --> CI[City]
    HH[Household-only count] -.->|counsel must decide which governs| T
```

Whether people held in a facility are "inhabitants" who "reside" in the area under R.S. 33:1/33:3 is **not settled in anything we read** - ask counsel; the governor tests it at certification [V R.S. 33:3(A)].

## 3. Recommended path

1. **Primary: file the north (Option B, fallback C) alone, on the earliest legal date.** It is cheap, contiguous, and clears the 200 bar by about 160.
2. **In parallel, scope a second village S in the south** (605 estimated electors, no wrap, no Lake Providence exhibit). It is legally independent: its own petition, signatures, vote and officers. Two small villages can sign an intergovernmental agreement for the sheriff contract, shared clerk and road work.
3. **Only if the goal is one big municipality, prefer Option I over L/M.** I has about 1,250 electors and 1,900 household inhabitants, so it is a real town. L/M are 1-block ribbons and are the shape a judge is most likely to call unreasonable.
4. **Do not plan on J/K** unless Lake Providence itself agrees to shrink (see the de-annexation note in section 7).

```mermaid
flowchart TD
    A[Dec 2026 - decide structure with counsel] --> B[Petition 1 - north village B]
    A --> S[Petition 2 - south village S]
    B --> B1[File Feb 2027 - see window in section 5]
    S --> S1[Canvass south, get registrar count, confirm facility status]
    S1 --> S2{South electors enough to sign 25 percent and carry the vote?}
    S2 -- Yes --> S3[File second petition - cannot overlap the first area]
    S2 -- No --> S4[Fold into one municipality: I]
    B1 --> E1[Special election Oct 9 or Nov 20 2027]
    S3 --> E1
    E1 --> G[Governor appoints officers for each village]
    G --> IGA[Intergovernmental agreement - sheriff, clerk, roads]
```

### 3.1 Two villages working together

```mermaid
sequenceDiagram
    participant N as North village B
    participant S as South village S
    participant SH as Sheriff
    participant P as Parish and DOTD
    participant G as Governor
    G->>N: Appoints officers
    G->>S: Appoints officers
    N->>SH: Law enforcement contract
    S->>SH: Law enforcement contract
    N->>S: Shared clerk and attorney agreement
    N->>P: Road and lighting agreement
    S->>P: Road and lighting agreement
```

### 3.2 Decision gates

```mermaid
flowchart TD
    G1{Census block confirmed as group quarters?} -- yes --> G2
    G1 -- no --> G2
    G2{Counsel says institutionalized people are inhabitants?} -- yes --> C1[Counted population governs class]
    G2 -- no --> C2[Household population governs class]
    C1 --> G3
    C2 --> G3
    G3{Registrar count supports 25 percent signatures?} -- yes --> F[File petition in the Feb 17 to 27 window]
    G3 -- no --> W[Run a registration drive then recount]
    W --> G3
```

## 4. Step-by-step plan for the south end

### Phase S0 - Facts first (Dec 2026 - Jan 2027)
1. **Confirm the 1,590-person block** (GEOID 220350002002002, about 16 sq mi). The Census Bureau's 2020 data already confirms all 1,590 are in correctional facilities for adults [V, see [tools/census_group_quarters.py](../tools/census_group_quarters.py)], and we identified the facility as the East Carroll Riverbend Detention Center [S]. Ask the sheriff what the April 2020 population was (county, state and federal prisoners, men and women): [emails/03-sheriff.md](emails/03-sheriff.md). It is a layer in the QGIS project. Everything below changes if it is not an institution, and the sheriff becomes a key stakeholder if the facility lands inside a new municipality.
2. **Ask the Registrar of Voters** for registered voters by precinct for the south end (a precinct list is a faster ask than a custom boundary count). Compare with our 605 / 1,245 estimates.
3. **Ask the Assessor** for assessed value in the south end and for the biggest landowners (farms, hunting clubs, the facility, levee district lands).
4. **Ask counsel** two questions: (a) do institutionalized people count as "inhabitants" for R.S. 33:1/33:3; (b) is a 1-block corridor "contiguous" and "reasonable" under R.S. 33:4.
5. **Water and roads:** Transylvania is served by East Carroll Water System South (PWSID LA1035007), which buys water from the Lake Providence system and Walnut Bayou Water Association [S]. The rural north, Sondheimer and wastewater providers are **unknown** (septic presumed [E]). Parish roads are maintained by the police jury from its road fund [V]; US-65, LA-2 and LA-134 are state (DOTD) roads [E - confirm]. The services plan must name who provides what [V R.S. 33:1(A)(4)].
6. **Canvass the south end** the way you would the north: who lives there, who is registered, who supports it. Hold a voter-registration drive; only electors sign and vote.

### 4.1 What the services plan must cover

```mermaid
mindmap
  root((Services plan))
    Public safety
      Sheriff contract
      Fire protection
    Roads
      Parish roads by police jury
      US-65 LA-2 LA-134 by DOTD
      Street lights and signs
    Water and sewer
      East Carroll Water System South
      Rural north unknown
      Wastewater unknown
    Administration
      Clerk
      Attorney
      Insurance
    Money
      Revenue sharing
      Property tax
      Sales tax with voter approval
```

### Phase S1 - Draw and file (Jan - Feb 2027)
7. Decide structure (section 3). If two villages: the two areas must not overlap, each needs its own chairperson, name, services plan, legal description and assessed value [V R.S. 33:1(A)].
8. Surveyor redraws the draft boundary along parcel and block lines (issues 11 and 13).
9. **File inside the allowed window** (section 5). Registrar reports electors within 10 business days; give the registrar 14 days' notice; collect up to 180 days of signatures [V R.S. 33:1(B)-(C)].

### Phase S2 - Certification and vote (Mar - Nov 2027)
10. Registrar certifies 25%; governor checks compliance (including more than 200 inhabitants) and calls the special election for the next possible R.S. 18:402 date [V R.S. 33:3(A)]. Official 2027 dates: **Oct 9** and **Nov 20** (fall), **Apr 17** and **May 29** (spring) [V SOS calendar, revised 12/2026]. A one-year-plus fall election is the realistic target.
11. Only electors **inside each boundary** vote; majority of those voting carries [V R.S. 33:3(B)-(C)]. A failed vote bars any petition for any part of the area for 2 years [V R.S. 33:3(C)].

### Phase S3 - Challenge window and birth (Nov 2027 on)
12. Publish the result; the municipality exists 30 days later unless sued [V R.S. 33:3(D)-(E)]. Expect Lake Providence, the police jury or large landowners to consider a suit [V R.S. 33:4].
13. Governor appoints the officers; they serve until the next general municipal election [V R.S. 33:6].

```mermaid
gantt
    title South end - target timeline (all dates confirm with the SOS)
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    section Facts
    Identify 1,590 block, registrar by precinct, assessor, counsel questions :f1, 2026-12-15, 2027-01-31
    Canvass and registration drive, services plan draft                      :f2, 2027-01-05, 2027-02-15
    section Petition
    Filing window between election blackouts                                  :crit, p1, 2027-02-17, 2027-02-27
    SOS notice, registrar count, 14-day notice                                :p2, 2027-02-27, 2027-03-31
    Collect signatures, registrar certification                               :p3, 2027-03-31, 2027-07-06
    section Election
    Governor must call by Jul 6 for Oct 9, or by Sep 20 for Nov 20           :milestone, e1, 2027-07-06, 0d
    Special election Oct 9 or Nov 20                                           :milestone, e2, 2027-10-09, 0d
    30-day challenge window                                                    :e3, 2027-10-10, 2027-11-20
    section Stand-up
    Governor appoints officers                                                 :s1, 2027-11-20, 2028-02-15
    Appointed officers govern until first general municipal election          :s2, 2028-02-15, 2031-06-30
```

## 5. When can the petition be filed? (issue 2, resolved)

Official 2027 calendar (Secretary of State, revised 12/2026) [V]:

| Date | Election |
|---|---|
| Feb 6 and Mar 13 | Special legislative primary / general - **St. Tammany, Orleans and St. Bernard districts only** |
| **Apr 17** | Municipal primary, BESE and party primary |
| **May 29** | Municipal general, BESE and second party primary |
| **Oct 9** | Gubernatorial primary, BESE general (municipal elections are **not** held in the fall of 2027) |
| **Nov 20** | Gubernatorial general |

The filing rule: no copy of the petition may be filed from **13 days before through 10 days after "any election"** [V R.S. 33:1(B)(1)(c)]. The statute does not say whether that means any election *in the area* or anywhere in the state. **Conservative reading (any statewide election):**

| Election | Blackout (no filing) |
|---|---|
| Feb 6 | Jan 24 - Feb 16 |
| Mar 13 | Feb 28 - Mar 23 |
| Apr 17 | Apr 4 - Apr 27 |
| May 29 | May 16 - Jun 8 |

**Safe window: Feb 17 - Feb 27, 2027** (or file before Jan 24). Ask the SOS in writing which reading it applies.

Deadlines that drive the back half [V calendar]: the "Specials" and "Propositions" deadlines are **Jul 6, 2027 for Oct 9** and **Sep 20, 2027 for Nov 20**, so the governor must be able to call the election by then. The 2027 candidate-qualifying window for fall offices is Aug 3-5.

### 5.1 Blackout windows and the safe filing window

```mermaid
gantt
    title 2027 filing blackouts, conservative reading
    dateFormat YYYY-MM-DD
    axisFormat %b %d
    section Blackout
    Feb 6 election  :crit, b1, 2027-01-24, 2027-02-16
    Mar 13 election :crit, b2, 2027-02-28, 2027-03-23
    Apr 17 election :crit, b3, 2027-04-04, 2027-04-27
    May 29 election :crit, b4, 2027-05-16, 2027-06-08
    section Safe
    File the petition :done, w1, 2027-02-17, 2027-02-27
```

## 6. First general municipal election (issue 1, resolved to the extent the text allows)

- R.S. 33:6: the governor-appointed officers serve until **the next general municipal election** and until successors take their oaths [V].
- R.S. 33:383(A)(1): municipal elections are held **every four years** on the R.S. 18:402(D) date; officers take office **July 1** after election and serve four years [V].
- The statewide **spring 2027 municipal election** (Apr 17 / May 29) happens **before** any of these villages can exist [V SOS calendar].
- The gubernatorial-year opt-in plan had to be filed by **Jan 12, 2027** and moves existing municipalities elected spring 2027 to a fall 2031 election with terms to **Jul 1, 2032** [V R.S. 33:383(A)(3)]. A municipality that does not yet exist cannot file it. A congressional-year plan must be filed at least one year before qualifying for the congressional primary at which the first election would occur [V R.S. 33:383(A)(2)].
- **Best reading [E]:** a village created in late 2027 runs on appointed officers until the next regular four-year spring cycle, **spring 2031**, with elected officers seated **Jul 1, 2031** - about **3.5 years** of governor-appointed government. R.S. 18:402(D) is written for odd-numbered non-gubernatorial years while 2031 is a gubernatorial year, so **counsel must confirm the exact date** (and R.S. 18:402 was amended again by Acts 2025 No. 386 and Acts 2026 No. 7).
- Politically that means the appointed council sets the first budget, taxes (with voter approval) and contracts. Plan the slate of nominees early.

### 6.1 From filing to elected officers

```mermaid
timeline
    title South end first election path
    2027 : Feb 17 to 27 - file : Oct 9 or Nov 20 - special election
    2028 : Governor appoints officers
    2031 : Spring - first general municipal election : Jul 1 - officers seated
```

## 7. Money (south-end additions to PLAN.md section 8)

| Item | Finding |
|---|---|
| State revenue sharing | The $90M fund goes 80% by population and 20% by homestead to parishes; East Carroll gets about **$131,028** [V FY2025-26 Act 280]. A third of the excess goes to incorporated municipalities pro rata by population, shared with Lake Providence (about 3,587 people) [V]. At most about **$43.7k/yr** for all municipalities combined, so about **$4k** for a 360-person village and **$20-25k** for a 3,500-5,000-person one [E]. Population is the LSU AgCenter estimate, effective the **next fiscal year** [V] - expect a year or more of delay. |
| Sales tax | Parish-wide local tax is **5%** (school board 3%, police jury 1%, sheriff 1%) [V LLA audits]; Lake Providence totals 12%, rural areas 10% [S]. A new municipal tax would stack on 10% and needs voter approval. |
| Property tax | Parish assessed value **$69.5M**; one mill parish-wide is about **$69.5k** [V LLA/assessor]. A municipality gets only its own area's value - get it from the Assessor. The 7-mill limit (R.S. 33:2801) is [S]; our fetch failed. |
| Scale | Group-quarters people add to the revenue-sharing population but **pay no local tax**; real tax base is farmland and houses. |

**De-annexation for J/K [V]:** only the town's own council can contract its limits, by ordinance, using the annexation procedure: a petition signed by a majority of registered voters, a majority of resident owners and 25% of the property value in the area removed, then notice, a 10-day wait and a 30-day contest window (R.S. 33:171-178). Courts cannot order it (Kel-Kan v. Village of Greenwood, 428 So.2d 401 [S]). It must finish before the incorporation petition is filed because R.S. 33:1(A) requires an unincorporated area. Treat J/K as dead unless Lake Providence itself leads it.

### 7.1 Money flow for two villages

```mermaid
flowchart LR
    TR[State Treasury revenue sharing] -->|third of the excess by population| MU[All municipalities in the parish]
    MU --> LPT[Lake Providence share]
    MU --> NV[North village share]
    MU --> SV[South village share]
    ST[5 percent parish sales tax] --> PJ[Police jury, school board, sheriff]
    NV --> OP1[Lean operating budget]
    SV --> OP2[Lean operating budget]
```

## 8. Risks specific to the south end

```mermaid
flowchart LR
    R1[Facility block not counted as inhabitants] --> I1[L, M, S, H, I fall to household count - still above 200]
    R2[Corridor looks like a gerrymander] --> I2[33:4 challenge by Lake Providence]
    R3[Registrar count lower than estimate] --> I3[More signatures per head needed]
    R4[Large landowners object] --> I4[Standing to sue]
    R5[Water or roads provider refuses contract] --> I5[Services plan fails - the Broome v. Rials issue]
    R6[Appointed council for about 3.5 years] --> I6[Governor picks the first officers]
    classDef risk fill:#f8d7da,stroke:#c62828
    class R1,R2,R3,R4,R5,R6 risk
```

## 9. Open items this plan depends on
Tracked as [GitHub issues](https://github.com/wbp318/eastcarroll-parish-louisiana-city-project/issues): 5 (registrar elector count and assessed value), 7 (water, sewer, roads), 11 (contiguity), 12 (de-annexation), 13 (narrow corridor), 3 (revenue sharing), 6 (sales tax and millage).
