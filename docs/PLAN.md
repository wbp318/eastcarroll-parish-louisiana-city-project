# Louisiana City - Incorporation Plan (East Carroll Parish)

*Draft v0.3 - 2026-12-14. Planning document, not legal advice. Retain a Louisiana municipal-law attorney before filing anything.*

**Contents:** 1 Bottom line - 2 Boundary options (+2a H-K) - 3 Other paths - 4 Governance - 5 Step-by-step - 6 Timeline - 7 Politics - 8 Budget - 9 Open questions - 10 Sources. Open questions are tracked as [GitHub issues](https://github.com/wbp318/eastcarroll-parish-louisiana-city-project/issues).

**Confidence tags:** **[V]** verified in statute text read by us - **[S]** from search summaries/news, confirm - **[E]** our estimate.

---

## 1. Bottom line

1. **Incorporation is legally simple on paper and fragile in court.** A Louisiana unincorporated area with **more than 200 inhabitants** may incorporate by petition signed by **25% of its electors**, then a **majority vote of electors inside the area only** [V R.S. 33:1-33:3]. Nobody outside the boundary votes (not Lake Providence, not the rest of the parish).
2. **The area you want just clears the bar.** North of Lake Providence the 2020 census counts **359 people (Option B)** to **392 (Option C)**. Option A (only "north of the lake") has **107 - it fails**. Cushion over 200 is ~160-190 people, so boundary drawing is the whole game.
3. **The governor appoints the first officers** [V R.S. 33:6]. The incorporation election decides only whether the town exists, not who runs it. Elected officers come at the next general municipal election, which may be years away (see 6).
4. **The biggest risk is a lawsuit, not the vote.** Any elector, landowner, or affected municipality (i.e. Lake Providence) can contest within 30 days [V R.S. 33:4]. St. George's petition-to-vote took ~7 months; the court fight took ~4.5 years (*Broome v. Rials*, 4-3 for incorporation) [S].
5. **Money is the structural problem.** A ~360-person village has almost no tax base. Realistic revenue is state revenue sharing (~$4k-$12k [E]) plus whatever a voter-approved tax or grants raise. See section 8.

**Recommendation:** pursue **Option B or C**, with B as the base case and C as the fallback if a registrar count shows B is too thin. Treat the **services plan** and **boundary legal description** as the two documents that will be litigated.

---

## 2. Boundary options (QGIS, built from 2020 census blocks, Lake Providence limits excluded)

| Opt | Description | Pop | Sq mi | Est. electors [E] | ~25% sigs [E] | >200? | Contiguous? | Verdict |
|---|---|---|---|---|---|---|---|---|
| A | Far north of the lake (lat >= 32.865) | 107 | 96 | 70 | 18 | **No** | yes | Not viable |
| **B** | **North shore + everything north (lat >= 32.840)** | **359** | 116 | 235 | 59 | Yes | yes | **Base case** |
| **C** | North shore wide (lat >= 32.820) | 392 | 130 | 257 | 65 | Yes | yes | **Fallback / bigger cushion** |
| D | Entire rural parish outside Lake Providence | 3,872 | 439 | 2,534 | 634 | Yes | yes | Viable but a different project (see 3) |
| E | US-65 / river corridor north | 298 | 74 | 195 | 49 | Yes | **No (3 parts)** | Fails contiguity as drawn |
| F | US-65 corridor wide | 326 | 79 | 213 | 54 | Yes | **No (3 parts)** | Fails contiguity as drawn |
| G | North, west of US-65 | 61 | 42 | 40 | 10 | **No** | yes | Not viable |
| H | North + Transylvania (west-side corridor around the town) | 3,142 | 247 | ~2,050 | ~512 | Yes | yes | Viable on paper; swallows most of the rural parish (see 2a) |
| I | North + Transylvania + Sondheimer | 3,493 | 330 | ~2,280 | ~570 | Yes | yes | Same as H, plus the far south |
| J | H + south part of Lake Providence limits | 5,134 | 248 | ~3,350 | ~838 | Yes | yes | **Needs LP to give up territory**; pop > 5,000 = "city" class |
| K | I + south part of Lake Providence limits | 5,485 | 331 | ~3,570 | ~893 | Yes | yes | Same as J, plus the far south |

Notes:
- Elector counts are scaled from parish-wide registered voters / population (4,881 / 7,459, Oct 2022) [E]. **The registrar's actual count (reported within 10 business days of filing) replaces these** [V R.S. 33:1(B)].
- Required contiguity: the petition must state all land is contiguous [V R.S. 33:1(A)(1)]. E/F could be repaired by adding the connecting blocks; that would move them toward B/C.
- **Pittman Island (Mississippi territory) cannot be included** - it is not Louisiana and is not in these census blocks.
- Lake Providence's lake (Lk Providence) extends north of the town limit; the lake's north end is in the unincorporated area for B/C.
- Every boundary should follow census-block edges where possible so the population count is exact and defensible. The final legal description needs a licensed surveyor.
- **Map files:** `gis/louisiana_city.qgz` (QGIS project: 11 toggleable option layers, Esri street/satellite basemaps [needs internet], ~10.7k building footprints from Microsoft, OSM roads and communities, Lake Providence limits, census blocks with population labels, spatial bookmarks per option); A3 layout PDFs `gis/out/layout_*.pdf`; PNGs `gis/out/option_*.png`; table `gis/out/options_summary.csv`. Rebuild with `gis/build_project.py` (raw data not committed; see README).
- **Structures vs people:** Option B has 336 building footprints (houses, barns, sheds) for 359 people, so real homes are few; the registrar's elector count matters even more.

### 2.1 Which option? (decision flow)

```mermaid
flowchart TD
    S([Start: want a new town north of Lake Providence]) --> Q1{Population over 200 inhabitants?}
    Q1 -- No: A 107, G 61 --> X1[Not legal - enlarge boundary]
    Q1 -- Yes --> Q2{Contiguous area?}
    Q2 -- No: E, F are 3 parts --> X2[Add connecting blocks, redraw]
    Q2 -- Yes --> Q3{Need Transylvania or Sondheimer?}
    Q3 -- No --> B[B 359 people - base case]
    B --> C[C 392 people - fallback if registrar count is thin]
    Q3 -- Yes --> Q4{Willing to take most of rural parish?}
    Q4 -- Yes --> HI[H 3,142 or I 3,493 - village becomes a town class]
    Q4 -- No --> HAND[Hand-draw narrow US-65 corridor - issue 13]
    HI --> Q5{Include south part of Lake Providence limits?}
    Q5 -- No --> OK[Stay with H or I]
    Q5 -- Yes --> JK[J 5,134 or K 5,485 - city class and needs LP de-annexation - issue 12]
    classDef good fill:#d4edda,stroke:#2e7d32
    classDef bad fill:#f8d7da,stroke:#c62828
    classDef warn fill:#fff3cd,stroke:#ef6c00
    class B,C good
    class X1,X2 bad
    class JK,HAND warn
```


### 2a. Options H-K: Transylvania, Sondheimer, and part of Lake Providence (added v0.3.0)

- **How H/I were drawn:** every non-town census block with longitude >= -91.30 and latitude >= 32.64 (H, reaches Transylvania at ~32.68) or >= 32.50 (I, reaches Sondheimer at ~32.55). Transylvania is ~8 mi and Sondheimer ~15 mi south of Lake Providence, so the area must wrap around the **west** side of the town to stay contiguous. That pulls in most of the rural west parish, which is why H is 3,142 people, not a few hundred. A narrow ribbon along US-65 / LA-134 would need a hand-drawn boundary (a surveyor or manual QGIS edit).
- **J/K "south part of Lake Providence limits":** modelled as town blocks with an interior point south of lat 32.805 (about 1,990 people, the dense core). **This is only legal if Lake Providence's limits shrink first.** The incorporation statute covers *unincorporated* area (R.S. 33:1). We have **not** researched de-annexation of town territory; it is an open question (issue filed). Lake Providence would very likely sue under the R.S. 33:4 adverse-effects test.
- **Classification jump:** J (5,134) and K (5,485) exceed 5,000, which makes the new municipality a **city** under R.S. 33:341 (5-9 aldermen under 33:382, not 3). That raises costs and officers, and the 5,000 line is close enough that a recount matters.
- **Signature burden and electorate:** H-K have 500-900 signatures to collect and an electorate large enough to be a real, contested election.
- **Recommendation unchanged:** B/C stay the base case. H/I are the "if needed" expansion; J/K only if LP agrees.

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


### Phase 0 - Foundations (Dec 2026 - Jan 2027)
1. **Hire counsel**: Louisiana municipal/election attorney; ask them to review R.S. 33:1-33:7 and the 33:4 reasonableness test, and to read *Broome v. Rials* (La. Apr. 26, 2024).
2. **Pick chairperson and vice chairperson** (required on the petition [V]). Choose people who live in the area and are registered voters.
3. **Lock the name** "Louisiana City" [petition item: corporate name, V 33:1(A)(5)]. Check for conflict with existing municipal names; note a village is not a "city" under 33:341 - the name is allowed but expect questions.
4. **Finalize boundary** (B or C) with a licensed surveyor: legal description + map + contiguity statement + list of parishes (East Carroll only) [V 33:1(A)(1)].
5. **Get the assessed value** of immovable property in the area from the East Carroll Parish Assessor [V 33:1(A)(3)].
6. **Draft the public-services plan** [V 33:1(A)(4)] - the document *Broome v. Rials* turned on. Be concrete: what services (roads? streetlights? contract policing? water?), who provides them, a 3-year budget (see section 8).
7. **Canvass the area** privately: who lives there, are they registered, who supports it. Run a **voter-registration drive**: unregistered adults do not count as "electors," so registering supporters changes the 25% base (and the election electorate).
8. Download the SOS petition form (revised 08/25). The fetched URL returned an error for us - get it from sos.la.gov directly [S].

### Phase 1 - File and collect (Feb - Apr 2027)
9. **File the petition with the Secretary of State first.** *No signatures may be collected until the chairperson receives the SOS notice of the filing date* [V 33:1(B)]. SOS notifies within 10 business days.
   - **Do not file from 13 days before through 10 days after any election** [V 33:1(B)(1)(c)]. For the Apr 17, 2027 municipal primary [S] that blackout is about Apr 4-27; the May 29 general [S] about May 16-Jun 8 (confirm with SOS). **Target filing: early Feb 2027.**
10. Registrar of Voters reports the elector count within 10 business days [V]. **Now you know the real signature target** (25%).
11. **Give written notice to the registrar at least 14 days before submitting** [V 33:1(C)(2)].
12. **Collect signatures.** You have 180 days from the SOS notice [V 33:1(C)(2)(a)]; with ~60 needed you only need weeks. Collect well beyond 25% (aim 40%+) - the registrar strikes invalid/duplicate signatures, and signers may withdraw within 5 days of submission [V 33:1(D)]. Include the affidavit that no signatures predate the SOS notice [V].
13. **Submit to the registrar.** If under 25% you get 60 more days; if still short, no petition for the area for 2 years [V 33:2(B)].

### Phase 2 - Certification and election (Apr - Nov 2027)
14. Registrar certifies and forwards to the **governor** [V 33:2(C)].
15. Governor checks compliance, including >200 inhabitants, and **calls a special election for the next possible special-election date under R.S. 18:402** [V 33:3(A)]. Candidate dates [S - SOS calendar PDF could not be read; verify]: **Oct 9, 2027** (qualifying Aug 3-5), **Nov 20, 2027**, or a spring 2028 date. Election cost falls on East Carroll Parish [S - confirm 33:3(B)].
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
26. Officers appointed under 33:6 serve until the **next general municipal election** and until successors qualify [V]. Under R.S. 33:383, elections are every 4 years on the 18:402(D) municipal date, officers seated July 1; a municipality may opt by ordinance into congressional-year or gubernatorial-year cycles (the gubernatorial opt-in needed filing by Jan 12, 2027) [V]. One page read by our research agent referred to officers elected in spring 2027 serving until **July 1, 2032** [S]. **Open question for the SOS/LMA:** when is the first election for a village incorporated in late 2027 or 2028? Plan on the appointed council lasting up to several years unless counsel finds an earlier date.

---

## 6. Election timeline (target case)

```mermaid
gantt
    title Louisiana City - target timeline (dates to be confirmed with the SOS)
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    section Prepare
    Counsel, surveyor, assessor, services plan, canvass :a1, 2026-12-15, 2027-01-31
    section Petition
    File with SOS and wait for filing-date notice       :a2, 2027-02-01, 2027-02-20
    Registrar count and 14-day notice                    :a3, 2027-02-20, 2027-03-10
    Collect signatures                                   :a4, 2027-03-10, 2027-04-01
    Registrar certification and governor review          :a5, 2027-04-01, 2027-07-31
    section Election
    Petition blackout around Apr 17 municipal primary   :crit, b1, 2027-04-04, 2027-04-27
    Special election Oct 9 or Nov 20 2027                :milestone, b2, 2027-10-09, 0d
    Publish result, 30-day challenge window              :b3, 2027-10-10, 2027-11-15
    section Stand-up
    Governor appoints officers, first meetings           :c1, 2027-11-15, 2028-02-15
    Appointed council governs until first municipal election :c2, 2028-02-15, 2031-06-30
    section Risk
    If sued - St. George took about 4.5 years            :crit, d1, 2027-11-01, 2032-04-30
```


| When | Event |
|---|---|
| Dec 2026 - Jan 2027 | Counsel, chairperson, surveyor, assessor value, services plan, canvass, registration drive |
| Early Feb 2027 | **File petition with SOS** (before the Apr 4-27 blackout) |
| ~Feb 15 - Mar 1 2027 | SOS notice of filing date; registrar elector count |
| Mar 2027 | 14-day notice to registrar; collect signatures (weeks) |
| ~Apr 1 2027 | Submit signatures to registrar *(avoid conflicts with Apr 17 primary)* |
| Apr - Jun 2027 | Registrar certification, governor review (St. George: ~months [S]) |
| **Oct 9 or Nov 20, 2027** | **Special election** (verify with SOS) |
| +~10 days | Publish result in parish journal |
| +30 days | Incorporation effective if no suit |
| Dec 2027 - Jan 2028 | Governor appoints officers; first meeting |
| 2028 - 2031/32 | Appointed council governs until first general municipal election (verify) |
| If sued | Add months to **years** (St. George ~4.5 years [S]) |

Date risk: SOS 2027-2029 election-calendar PDFs could not be read by our tools; dates above are from search summaries and "subject to change by the Legislature." **Confirm every date with the SOS Elections Division and counsel.**

---

## 7. Politics and opposition (read before you file)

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
| State revenue sharing | ~$4,000 - $12,000/yr | ~$10-30/person x ~360 [E]; eligibility timing for a new municipality **not verified** |
| Property tax (up to 7 mills [V]) | depends on assessed value - **get from assessor** | 1 mill = 0.001 x assessed value; farm and hunting land assess low |
| Municipal sales tax (up to 2.5%, voter-approved [V/S]) | likely small | Area is mostly farmland with little retail; also stacks on ~10% rate [S] |
| Utility franchise fees, occupational/alcohol licenses, fines | small | |
| Grants, donations, partnerships | variable | State/federal small-community programs |

**Honest read:** a lean village (~$24k/yr) is plausible on revenue sharing + a modest millage + volunteers. A "full" village is not funded by this tax base. Residents would pay parish taxes **plus** any village tax.

### 8d. Audit threshold [V R.S. 24:513(J)(1)(c)]
- Revenue **<= $75,000**: no audit; file a certification and sworn financial statements (R.S. 24:514).
- **> $75,000 to < $200,000**: annual compilation.
- $200,000 to < $500,000: annual review. $500,000+: annual audit. (CPI adjustment from July 1, 2027; check enrolled 2026 HB 1045.)

---

## 9. Open questions (research before filing)

1. Exact 2027/2028 SOS election dates and qualifying; governor's special-election timing.
2. When is the **first general municipal election** for a village incorporated after the 2027 spring cycle (33:383 / 18:402(D))?
3. Whether any minimum-distance/area rule applies elsewhere in Title 33 (agent found none in R.S. 33:1-33:7; sweep not exhaustive).
4. Revenue-sharing eligibility and timing for new municipalities; the population figure used.
5. East Carroll sales-tax split, ad valorem millage, and assessed value of the area.
6. Water/sewer provider options for residents.
7. Any 2026-2027 bills amending R.S. 33:1-33:7 or 33:383 (not found, but not exhaustively searched).
8. Final signed petition form and the services-plan template (SOS form URL errored in our fetch).
9. Whether the "Louisiana City" name is acceptable for a village.

## 10. Source list
- R.S. 33:1 https://legis.la.gov/Legis/LawPrint.aspx?d=88644 - 33:2 ...d=89485 - 33:3 ...d=90107 - 33:4 ...d=90469 - 33:5 ...d=91269 - 33:6 ...d=91316 - 33:7 ...d=91364
- R.S. 33:341 ...d=90178 - 33:381 ...d=90347 - 33:382 ...d=90367 - 33:383 ...d=90382 - 33:386 ...d=90395 - 33:405 ...d=90486 - 33:172 ...d=89389 - 33:2801 ...d=90037
- R.S. 24:513 https://legis.la.gov/Legis/LawPrint.aspx?d=84127 - R.S. 18:402 https://legis.la.gov/legis/Law.aspx?d=81545
- *Broome v. Rials* https://supreme.justia.com/cases/louisiana/supreme-court/2024/2023-c-01108.html
- SOS election calendars (verify): https://www.sos.la.gov/ElectionsAndVoting/PublishedDocuments/ElectionsCalendar2027.pdf
- Census 2020 blocks (TIGER 2024 tabblock20), population totals reconcile to East Carroll 7,459.
