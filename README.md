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
- [docs/obsidian-sync.md](docs/obsidian-sync.md) - how pushes mirror the docs into the Obsidian vault.
- [docs/PLAN.md](docs/PLAN.md) section 9 tracks the status of all 13 open issues.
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

**Heads-up:** one census block near Transylvania holds 1,590 people with zero housing units (likely a detention facility). It inflates the south-end options; those people are counted inhabitants but not voters.

The governor appoints the first officers (R.S. 33:6); the largest risk is a post-vote lawsuit (R.S. 33:4). Not legal advice.

## Rebuild the maps
1. Install QGIS (OSGeo4W) and place raw inputs in gis/data/raw/ (a folder you create; ignored by git) (not committed): Census TIGER 2024 shapefiles and tl_2024_22_tabblock20, Microsoft Louisiana building footprints (msbuildings/ec_buildings.gpkg), and an OSM extract (geofabrik/ec_osm.gpkg with layers osm_lines, osm_places).
2. Run C:\OSGeo4W\bin\python-qgis-ltr.bat gis\build_project.py.

Boundary options are built from whole 2020 census blocks, excluding the Town of Lake Providence (except J/K). Legal basis: La. R.S. 33:1-33:7. Data sources: US Census Bureau, Microsoft Global ML Building Footprints, OpenStreetMap contributors, Esri basemap.
