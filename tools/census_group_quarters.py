"""Show the 2020 Census group-quarters population (table P5) of one census block, straight from the public PL 94-171 file.

    python tools/census_group_quarters.py 220350002002002
    python tools/census_group_quarters.py 220350002002002 --state Louisiana --abbr la

Downloads about 24 MB from census.gov into a fresh temporary folder and only reads it as text (nothing is executed).
Table P5 is group quarters population by major type: total, institutionalized (correctional facilities for adults,
juvenile facilities, nursing facilities, other institutional) and noninstitutionalized (college, military, other).
"""
import argparse, io, tempfile, urllib.request, zipfile

P5 = ["P5_001N total group quarters", "P5_002N institutionalized total", "P5_003N correctional facilities for adults",
      "P5_004N juvenile facilities", "P5_005N nursing facilities", "P5_006N other institutional",
      "P5_007N noninstitutionalized total", "P5_008N college or university housing", "P5_009N military quarters",
      "P5_010N other noninstitutional"]

ap = argparse.ArgumentParser()
ap.add_argument("geoid", help="15-digit census block GEOID, for example 220350002002002")
ap.add_argument("--state", default="Louisiana", help="state folder name on census.gov")
ap.add_argument("--abbr", default="la", help="two-letter file prefix")
a = ap.parse_args()

url = ("https://www2.census.gov/programs-surveys/decennial/2020/data/01-Redistricting_File--PL_94-171/"
       f"{a.state}/{a.abbr}2020.pl.zip")
print("downloading", url)
with urllib.request.urlopen(url, timeout=300) as r:
    z = zipfile.ZipFile(io.BytesIO(r.read()))
with tempfile.TemporaryDirectory() as tmp:
    z.extractall(tmp)
    read = lambda n: open(f"{tmp}/{a.abbr}{n}2020.pl", encoding="latin-1")
    logrec = None
    with read("geo") as fh:
        for line in fh:
            f = line.split("|")
            if f[2] == "750" and any(x.endswith(a.geoid) for x in f):
                logrec = f[7]
                break
    if not logrec:
        raise SystemExit(f"block {a.geoid} not found")
    with read("00003") as fh:      # file 3 holds P5 (group quarters) and H1
        for line in fh:
            f = line.rstrip("\n").split("|")
            if f[4] == logrec:
                print(f"block {a.geoid} (logical record {logrec}), 2020 Census group quarters:")
                for label, v in zip(P5, f[5:15]):
                    print(f"  {label}: {int(v):,}")
                break
