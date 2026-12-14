# eastcarroll-parish-louisiana-city-project

Planning and QGIS mapping for incorporating a new municipality, **Louisiana City**, in East Carroll Parish, Louisiana (north of Lake Providence).

## Install QGIS (to view the maps)

The maps live in a QGIS project, so you need QGIS 3.x (free, Windows/macOS/Linux).

1. **Download** the **Long Term Release (LTR)** from <https://qgis.org/download/>.
   - **Windows:** use the *QGIS Standalone Installer* (easiest), or the **OSGeo4W** network installer if you also want to rebuild the maps (see below).
   - **macOS / Linux:** follow the page's instructions for your system.
2. **Open the project:** launch QGIS, then **Project > Open** and choose [gis/louisiana_city.qgz](gis/louisiana_city.qgz). (Or double-click the file.)
3. **Get around:**
   - **Layers panel:** tick one boundary option at a time (A-M and S; each has its own colour in the Boundary options group). Option B is on by default.
   - **View > Spatial Bookmarks:** jump to the overview, the lake, the parish, or any option.
   - **Project > Layouts:** the A3 map layouts, one per option.
   - If the map looks blank, click **Zoom Full** (magnifier icon) or right-click a layer > **Zoom to Layer**.
4. **Internet needed:** the street and satellite basemaps are online Esri tiles. Without internet you still see the boundaries, buildings and town limits, just no basemap.

> Don't want to install anything? The PNG maps in [gis/out/](gis/out) and the PDFs attached to each [release](https://github.com/wbp318/eastcarroll-parish-louisiana-city-project/releases) show the same maps.

**To rebuild the project from raw data** (optional): install QGIS through **OSGeo4W** into C:\OSGeo4W with the qgis-ltr package, then follow [Rebuild the maps](#rebuild-the-maps). A standalone install uses different paths, so edit the two C:\OSGeo4W\apps\qgis-ltr lines near the top of [gis/build_project.py](gis/build_project.py).

```mermaid
flowchart LR
    CEN[Census 2020 blocks and TIGER 2024] --> BUILD[gis/build_project.py]
    MSB[Microsoft building footprints] --> BUILD
    OSM[OpenStreetMap via Geofabrik] --> BUILD
    BUILD --> GP[(louisiana_city.gpkg)]
    BUILD --> QGZ[louisiana_city.qgz - open in QGIS]
    BUILD --> OUT[gis/out - PNGs, A3 PDFs, options_summary.csv]
    OUT --> PLAN[docs/PLAN.md]
    LAW[La. R.S. 33:1 to 33:7] --> PLAN
```

## Start here
- **[docs/PLAN.md](docs/PLAN.md)** - full step-by-step incorporation plan: 14 boundary options (A-M and S), decision flow, legal process, election timeline, governance, budget, risks, open questions.
- [gis/louisiana_city.qgz](gis/louisiana_city.qgz) - QGIS project (open in QGIS 3.x; layers in [gis/data/processed/louisiana_city.gpkg](gis/data/processed/louisiana_city.gpkg)). Basemap tiles need internet.
- [gis/out/](gis/out) - per-option PNG maps, A3 layout PDFs and options_summary.csv.
- **[docs/SOUTH_END_PLAN.md](docs/SOUTH_END_PLAN.md)** - full plan to bring Transylvania, Sondheimer and the south parish in (one municipality or two villages), with timeline, money and risks.
- **[docs/SERVICES_PLAN_TEMPLATE.md](docs/SERVICES_PLAN_TEMPLATE.md)** - fill-in template for Attachment B of the SOS petition, the services plan the court tests.
- **[docs/emails/](docs/emails/README.md)** - draft emails to the Registrar of Voters, Parish Assessor, Sheriff and Census Bureau, with the census-block list to attach.
- **[docs/RECORDS_REQUESTS.md](docs/RECORDS_REQUESTS.md)** - ready-to-send requests to the Registrar, Assessor, Sheriff, Treasury, SOS and Census for the facts we cannot find online.
- [docs/obsidian-sync.md](docs/obsidian-sync.md) - how pushes mirror the docs into the Obsidian vault.
- [docs/PLAN.md](docs/PLAN.md) section 9 tracks the status of all 13 original issues; 7 are closed and 6 (1, 3, 5, 7, 8, 13) are open.
- [Issues](https://github.com/wbp318/eastcarroll-parish-louisiana-city-project/issues) - open research questions (election dates, first-election timing, revenue sharing, de-annexation, elector counts).

## Headline findings
| Option | Pop (2020) | Verdict |
|---|---|---|
| B North shore + north | 359 | Base case |
| C North shore wide | 392 | Fallback |
| A, G | 107, 61 | Fail the more-than-200-inhabitants test |
| E, F | 306, 334 | Repaired to be contiguous; no better than B and C |
| D, H, I | 3,872 / 3,142 / 3,493 | Legal on paper, much bigger project |
| J, K | 5,134 / 5,485 | Need Lake Providence to give up territory; city class only if the facility block is counted |
| L, M | 2,175 / 2,252 | Draft one-block road corridor to Transylvania / Sondheimer; shoestring shape, risky |
| S | 2,515 | South end alone as a second village; no wrap |

**Heads-up:** one census block south of Lake Providence holds 1,590 people with zero housing units. The 2020 Census data says all of them are in correctional facilities for adults, and it is almost certainly the East Carroll Riverbend Detention Center (sheriff address 9450 Highway 65 S; 1,340 to 1,362 beds listed). Those people are counted inhabitants but almost none are voters, and the block inflates every south-end option. It is its own layer in the QGIS project. Reproduce the Census figure with [tools/census_group_quarters.py](tools/census_group_quarters.py).

The governor appoints the first officers (R.S. 33:6); the largest risk is a post-vote lawsuit (R.S. 33:4). Not legal advice.

## Project at a glance

Every diagram below is Mermaid and renders on GitHub. Numbers come from the 2020 census blocks in [gis/out/options_summary.csv](gis/out/options_summary.csv); electors and risk scores are estimates.

### The whole project on one page

```mermaid
mindmap
  root((Louisiana City))
    Goal
      New municipality north of Lake Providence
      Bring in the south end for more inhabitants
    Law
      R.S. 33:1 to 33:7
      More than 200 inhabitants
      25 percent of electors sign
      Majority of area electors vote
      Governor appoints first officers
    Maps
      14 options A to M and S
      QGIS project
      A3 layouts and PNGs
    Money
      Revenue sharing about 4k a year
      Lean budget about 24k a year
      Litigation reserve 50k and up
    Risks
      Lawsuit by Lake Providence
      Thin services plan
      Facility block counts but does not vote
```

### Where the 7,459 people live (2020 census)

```mermaid
sankey-beta

East Carroll Parish,Town of Lake Providence,3587
East Carroll Parish,Unincorporated rural parish,3872
Unincorporated rural parish,Facility block near Transylvania,1590
Unincorporated rural parish,Households in rural parish,2282
Households in rural parish,North of the lake option B,359
Households in rural parish,South end and the rest,1923
```

### Options by verdict

```mermaid
pie showData
    title The 14 boundary options by verdict
    "Base case or fallback B C" : 2
    "Fails 200 inhabitants A G" : 2
    "Repaired to be contiguous E F" : 2
    "Big rural D H I" : 3
    "Needs Lake Providence to shrink J K" : 2
    "South end L M S" : 3
```

### Counted people versus household people

```mermaid
xychart-beta
    title "Counted population versus household population by option"
    x-axis [A, B, C, D, E, F, G, H, I, J, K, L, M, S]
    y-axis "People" 0 --> 6000
    bar [107, 359, 392, 3872, 306, 334, 61, 3142, 3493, 5134, 5485, 2175, 2252, 2515]
    bar [107, 359, 392, 2282, 306, 334, 61, 1552, 1903, 3544, 3895, 585, 662, 925]
```

### Legal risk versus real electors (illustrative)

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
    E: [0.15, 0.08]
    F: [0.17, 0.09]
    S: [0.28, 0.23]
    L: [0.62, 0.15]
    M: [0.66, 0.17]
    H: [0.72, 0.39]
    I: [0.76, 0.48]
    D: [0.85, 0.57]
    J: [0.93, 0.89]
    K: [0.97, 0.98]
```

### Who talks to whom during the petition

```mermaid
sequenceDiagram
    participant C as Chairperson
    participant S as Secretary of State
    participant R as Registrar of Voters
    participant G as Governor
    participant E as Electors in the area
    participant D as District court
    C->>S: File petition
    S-->>C: Filing date notice within 10 business days
    S->>R: Copy of petition
    R-->>C: Elector count within 10 business days
    C->>R: Signed petition with 25 percent
    R->>G: Certificate
    G->>E: Calls special election
    E-->>C: Majority votes yes
    C->>D: 30 day window for a lawsuit
    G->>C: Appoints the first officers
```

### Life of the municipality

```mermaid
stateDiagram-v2
    [*] --> Idea
    Idea --> Petition_filed: file with SOS
    Petition_filed --> Collecting: SOS notice received
    Collecting --> Certified: 25 percent verified
    Collecting --> Barred_2_years: short after 60 day extension
    Certified --> Election: governor calls special election
    Election --> Barred_2_years: majority votes no
    Election --> Challenge_window: majority votes yes
    Challenge_window --> Litigation: suit filed in 30 days
    Challenge_window --> Incorporated: no suit
    Litigation --> Incorporated: upheld
    Litigation --> Barred_2_years: struck down
    Incorporated --> Appointed_officers: governor appoints
    Appointed_officers --> Elected_officers: first general municipal election
    Elected_officers --> [*]
```

### Key dates

```mermaid
timeline
    title From plan to elected officers
    2026 : Dec - plan, maps and research
    2027 : Feb 17 to 27 - file petition : Apr 17 and May 29 - municipal elections already past : Jul 6 - governor call deadline for Oct 9 : Oct 9 or Nov 20 - special election
    2028 : Governor appoints officers : First budget and contracts
    2031 : Spring - first general municipal election : Jul 1 - elected officers take office
```

### A resident's journey

```mermaid
journey
    title A resident backing incorporation
    section Sign
      Hear about the plan: 3: Resident
      Check voter registration: 4: Resident
      Sign the petition: 5: Resident
    section Vote
      Special election: 5: Resident
    section After
      Governor appoints officers: 2: Resident
      Wait for the 2031 election: 2: Resident
      Vote for the first elected officers: 5: Resident
```

### Repository layout

```mermaid
flowchart TD
    ROOT[Repository] --> R[README.md]
    ROOT --> D[docs folder]
    ROOT --> G[gis folder]
    ROOT --> T[tools folder]
    ROOT --> H[.githooks folder]
    ROOT --> W[.github folder]
    D --> D1[PLAN.md]
    D --> D2[SOUTH_END_PLAN.md]
    D --> D3[obsidian-sync.md]
    G --> G1[build_project.py]
    G --> G2[louisiana_city.qgz]
    G --> G3[out - PNGs, PDFs, options_summary.csv]
    G --> G4[data processed - GeoPackage]
    T --> T1[check_docs.py]
    T --> T2[check_data.py]
    T --> T3[obsidian_sync.py]
    H --> H1[pre-push]
    H --> H2[post-merge]
    W --> W1[workflows ci.yml]
    W --> W2[pull_request_template.md]
```

### Data model behind the maps

```mermaid
erDiagram
    CENSUS_BLOCK {
        string GEOID20
        int POP20
        int HOUSING20
        float INTPTLAT20
        float INTPTLON20
    }
    OPTION {
        string key
        int population
        int group_quarters_pop
        int est_electors
        int contiguous_parts
    }
    TOWN_LIMITS {
        string name
    }
    BUILDING {
        string footprint
    }
    COMMUNITY {
        string name
    }
    OPTION ||--o{ CENSUS_BLOCK : built_from
    TOWN_LIMITS ||--o{ CENSUS_BLOCK : excludes
    CENSUS_BLOCK ||--o{ BUILDING : contains
    COMMUNITY }o--o{ OPTION : near
```

### How a change reaches main and the vault

```mermaid
flowchart LR
    B[Feature branch] --> PR[Pull request]
    PR --> CI{CI checks pass?}
    CI -- no --> FIX[Fix and push again]
    FIX --> PR
    CI -- yes --> AM[Auto-merge with merge commit]
    AM --> M[main]
    M --> REL[Tagged release]
    M --> PULL[git pull]
    PULL --> HOOK[post-merge hook]
    HOOK --> VAULT[Obsidian vault note]
```

### Release history

```mermaid
gitGraph
    commit id: "v0.3.3"
    branch release
    checkout release
    commit id: "CI checks"
    commit id: "gitattributes"
    commit id: "build script"
    commit id: "regenerated maps"
    commit id: "PLAN v0.4"
    commit id: "south end plan"
    commit id: "README"
    commit id: "obsidian sync"
    checkout main
    merge release tag: "v0.4.0"
```

## Rebuild the maps
1. Install QGIS (OSGeo4W) and place raw inputs in gis/data/raw/ (a folder you create; ignored by git) (not committed): Census TIGER 2024 shapefiles and tl_2024_22_tabblock20, Microsoft Louisiana building footprints (msbuildings/ec_buildings.gpkg), and an OSM extract (geofabrik/ec_osm.gpkg with layers osm_lines, osm_places).
2. Run C:\OSGeo4W\bin\python-qgis-ltr.bat gis\build_project.py.

Boundary options are built from whole 2020 census blocks, excluding the Town of Lake Providence (except J/K). Legal basis: La. R.S. 33:1-33:7. Data sources: US Census Bureau, Microsoft Global ML Building Footprints, OpenStreetMap contributors, Esri basemap.
