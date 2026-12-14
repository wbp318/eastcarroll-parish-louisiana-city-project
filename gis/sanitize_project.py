"""Make louisiana_city.qgz portable and anonymous.

QGIS stamps the OS account name into the project (saveUser/saveUserFull) and, for layers
created in scripts, can store absolute paths. This rewrites the .qgz in place:
absolute paths under this repo's gis/ folder -> relative './...', user fields blanked.
Usage: python gis/sanitize_project.py [path/to/project.qgz]
"""
import os, re, shutil, sys, zipfile

def sanitize(qgz):
    root = os.path.dirname(os.path.abspath(qgz))               # .../gis
    variants = {root, root.replace("\\", "/")}
    tmp = qgz + ".tmp"
    with zipfile.ZipFile(qgz) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.endswith(".qgs"):
                t = data.decode("utf-8")
                for v in sorted(variants, key=len, reverse=True):
                    t = t.replace(v + "\\", "./").replace(v + "/", "./")
                t = re.sub(r"(\./[^\"<|]*)", lambda m: m.group(1).replace("\\", "/"), t)
                t = re.sub(r'saveUserFull="[^"]*"', 'saveUserFull=""', t)
                t = re.sub(r'saveUser="[^"]*"', 'saveUser=""', t)
                data = t.encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp, qgz)

if __name__ == "__main__":
    sanitize(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "louisiana_city.qgz"))
