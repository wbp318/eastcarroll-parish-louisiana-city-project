"""CI data checks on gis/out/options_summary.csv: every option is one contiguous area and the numbers are consistent."""
import csv, pathlib, sys

f = pathlib.Path(__file__).resolve().parent.parent / "gis" / "out" / "options_summary.csv"
rows = list(csv.DictReader(f.open(encoding="utf-8")))
errors = []
if len(rows) < 14:
    errors.append(f"expected 14 options, found {len(rows)}")
for r in rows:
    k = r["option"][:1]
    if r["contiguous_parts"] != "1":
        errors.append(f"option {k}: {r['contiguous_parts']} parts (must be contiguous, R.S. 33:1(A)(1))")
    if int(r["population"]) != int(r["group_quarters_pop"]) + int(r["household_pop"]):
        errors.append(f"option {k}: population != group quarters + household")
    if (r["passes_200_inhabitants"] == "True") != (int(r["population"]) > 200):
        errors.append(f"option {k}: 200-inhabitant flag disagrees with population")
print(f"checked {len(rows)} options")
for e in errors:
    print("ERROR", e)
sys.exit(1 if errors else 0)
