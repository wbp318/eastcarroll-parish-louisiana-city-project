"""Write gis/out/option_block_lists.csv: every census block in every boundary option, for attaching to records requests.

Pure standard library (sqlite3), no QGIS needed:  python gis/export_block_lists.py
Reads the *_blocks tables in gis/data/processed/louisiana_city.gpkg, written by gis/build_project.py.
"""
import csv, pathlib, sqlite3

ROOT = pathlib.Path(__file__).resolve().parent
GPKG = ROOT / "data" / "processed" / "louisiana_city.gpkg"
OUT = ROOT / "out" / "option_block_lists.csv"

con = sqlite3.connect(GPKG)
tables = sorted(r[0] for r in con.execute(
    "select table_name from gpkg_contents where table_name like '%\\_blocks' escape '\\' and table_name <> 'census_blocks_2020'"))
rows = []
for t in (t for t in tables if t[0].isupper()):   # option tables only; skips group_quarters_blocks
    option = t[0]                      # table names start with the option letter, for example B_north_shore_blocks
    for geoid, pop, hu, lat, lon in con.execute(
            f'select GEOID20, POP20, HOUSING20, INTPTLAT20, INTPTLON20 from "{t}" order by GEOID20'):
        rows.append((option, geoid, pop, hu, float(lat), float(lon)))
rows.sort(key=lambda r: (r[0], r[1]))
with OUT.open("w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["option", "census_block_geoid_2020", "population_2020", "housing_units_2020", "interior_latitude", "interior_longitude"])
    w.writerows(rows)
print(f"wrote {OUT} with {len(rows)} rows for options {sorted({r[0] for r in rows})}")
