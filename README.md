# eastcarroll-parish-louisiana-city-project

Planning and QGIS mapping for incorporating a new municipality, **Louisiana City**, in East Carroll Parish, Louisiana (north of Lake Providence).

- **`docs/PLAN.md` - the full step-by-step incorporation plan: boundary options, election timeline, budget, risks, open questions**
- `gis/louisiana_city.qgz` - QGIS project (open in QGIS; layers in `gis/data/processed/louisiana_city.gpkg`)
- `gis/build_project.py` - rebuilds everything: `C:\OSGeo4W\bin\python-qgis-ltr.bat gis\build_project.py`
- `gis/out/` - 7 boundary options as PNGs and A3 layout PDFs and `options_summary.csv`
- Raw Census TIGER 2024 inputs are not committed (see `.gitignore`); place them in `gis/data/raw/`.

Boundary options are built from whole 2020 census blocks, excluding the Town of Lake Providence. Legal basis: La. R.S. 33:1-33:3.
