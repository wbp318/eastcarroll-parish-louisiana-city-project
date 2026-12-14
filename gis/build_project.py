"""Build the Louisiana City (East Carroll Parish) incorporation QGIS project.

Run with:  C:\\OSGeo4W\\bin\\python-qgis-ltr.bat gis\\build_project.py

Inputs  (gis/data/raw):  Census TIGER 2024 (blocks w/ 2020 POP, place, water, roads, county)
Outputs: gis/data/processed/louisiana_city.gpkg, gis/louisiana_city.qgz,
         gis/out/option_*.png, gis/out/options_summary.csv
Boundary options are built from whole 2020 census blocks (so population is exact),
excluding anything inside the Town of Lake Providence limits (must be unincorporated).
"""
import csv, glob, os, sys, zipfile

from qgis.core import *
from qgis.PyQt.QtCore import QSize, QVariant
from qgis.PyQt.QtGui import QColor, QFont

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, "data", "raw")
PROC = os.path.join(ROOT, "data", "processed")
OUTD = os.path.join(ROOT, "out")
GPKG = os.path.join(PROC, "louisiana_city.gpkg")
os.makedirs(PROC, exist_ok=True); os.makedirs(OUTD, exist_ok=True)

QgsApplication.setPrefixPath(r"C:\OSGeo4W\apps\qgis-ltr", True)
app = QgsApplication([], False); app.initQgis()
sys.path.append(r"C:\OSGeo4W\apps\qgis-ltr\python\plugins")
import processing
from processing.core.Processing import Processing
Processing.initialize()

# Registered voters / population, East Carroll (README: ~4,881 / 7,459, Oct 2022). Estimate only.
ELECTOR_RATIO = 4881 / 7459

# name, label, latitude cut (None = whole rural parish), colour
OPTIONS = [
    ("A_far_north",   "A  Far North (north of the lake, lat >= 32.865)", 32.865, "#1b9e77"),
    ("B_north_shore", "B  North Shore + north (lat >= 32.840, past town limit)", 32.840, "#d95f02"),
    ("C_north_wide",  "C  North Shore wide (lat >= 32.820)", 32.820, "#7570b3"),
    ("D_all_rural",   "D  Entire rural parish (everything outside Lake Providence)", None, "#e7298a"),
    ("E_hwy65_north", "E  US-65 / river corridor north (lat >= 32.840, lon >= -91.260)", 32.840, "#e6ab02", -91.260),
    ("F_hwy65_wide",  "F  US-65 / river corridor wide (lat >= 32.820, lon >= -91.260)", 32.820, "#66a61e", -91.260),
    ("G_north_west",  "G  North, west of US-65 (lat >= 32.840, lon < -91.260)", 32.840, "#a6761d", None, -91.260),
]

def shp(name):
    return glob.glob(os.path.join(RAW, name, "*.shp"))[0]

if os.path.exists(GPKG):
    os.remove(GPKG)

def save(layer, name):
    o = QgsVectorFileWriter.SaveVectorOptions()
    o.driverName = "GPKG"; o.layerName = name
    o.actionOnExistingFile = (QgsVectorFileWriter.CreateOrOverwriteLayer if os.path.exists(GPKG)
                              else QgsVectorFileWriter.CreateOrOverwriteFile)
    err = QgsVectorFileWriter.writeAsVectorFormatV3(layer, GPKG, QgsProject.instance().transformContext(), o)
    assert err[0] == 0, err
    return QgsVectorLayer(f"{GPKG}|layername={name}", name, "ogr")

def run(alg, **p):
    p.setdefault("OUTPUT", "memory:")
    return processing.run(alg, p)["OUTPUT"]

CRS = QgsCoordinateReferenceSystem("EPSG:4269")  # NAD83 as delivered
UTM = QgsCoordinateReferenceSystem("EPSG:26915")  # NAD83 / UTM 15N for areas

# ---- base layers -----------------------------------------------------------
blocks_all = QgsVectorLayer(shp("blocks"), "blocks", "ogr")
blocks = run("native:extractbyexpression", INPUT=blocks_all, EXPRESSION="\"COUNTYFP20\"='035'")
places = QgsVectorLayer(shp("tl_2024_22_place"), "place", "ogr")
town = run("native:extractbyexpression", INPUT=places, EXPRESSION="\"NAME\"='Lake Providence'")
county_l = QgsVectorLayer(shp("tl_2024_us_county"), "county", "ogr")
county = run("native:extractbyexpression", INPUT=county_l, EXPRESSION="\"STATEFP\"='22' AND \"COUNTYFP\"='035'")
water = QgsVectorLayer(shp("tl_2024_22035_areawater"), "water", "ogr")
roads = QgsVectorLayer(shp("tl_2024_22035_roads"), "roads", "ogr")
other_places = run("native:extractbyexpression", INPUT=places,
                   EXPRESSION="\"NAME\" IN ('Lake Providence','Oak Grove','Epps')")

lake = run("native:extractbyexpression", INPUT=water, EXPRESSION="\"FULLNAME\"='Lk Providence'")

# block centroid inside town? -> tag blocks
blocks = run("native:pointonsurface", INPUT=blocks)  # keeps attributes, geometry -> point (used for tests)
blocks_poly = run("native:extractbyexpression", INPUT=blocks_all, EXPRESSION="\"COUNTYFP20\"='035'")
# join: is the block's interior point in town?
joined = run("native:joinattributesbylocation", INPUT=blocks, PREDICATE=[0], JOIN=town,
             JOIN_FIELDS=["NAME"], METHOD=1, DISCARD_NONMATCHING=False, PREFIX="town_")
in_town_ids = {f["GEOID20"] for f in joined.getFeatures() if f["town_NAME"]}
lat_by_id = {f["GEOID20"]: f["INTPTLAT20"] for f in blocks.getFeatures()}

rows = []
opt_layers = {}
for key, label, cut, color, *extra in OPTIONS:
    lon_min = extra[0] if extra else None
    lon_max = extra[1] if len(extra) > 1 else None
    ids = []
    for f in blocks_poly.getFeatures():
        gid = f["GEOID20"]
        if gid in in_town_ids:
            continue
        if cut is not None and float(f["INTPTLAT20"]) < cut:
            continue
        x = float(f["INTPTLON20"])
        if lon_min is not None and x < lon_min:
            continue
        if lon_max is not None and x >= lon_max:
            continue
        ids.append(gid)
    idset = ",".join(f"'{i}'" for i in ids)
    sel = run("native:extractbyexpression", INPUT=blocks_poly, EXPRESSION=f"\"GEOID20\" IN ({idset})")
    pop = sum(f["POP20"] for f in sel.getFeatures())
    hu = sum(f["HOUSING20"] for f in sel.getFeatures())
    pop_blocks = sum(1 for f in sel.getFeatures() if f["POP20"] > 0)
    dis = run("native:dissolve", INPUT=sel)
    parts = run("native:multiparttosingleparts", INPUT=dis)
    nparts = parts.featureCount()
    g = next(dis.getFeatures()).geometry()
    da = QgsDistanceArea(); da.setSourceCrs(CRS, QgsProject.instance().transformContext())
    da.setEllipsoid("GRS80")
    sqmi = da.measureArea(g) / 2589988.11
    land = sum(f["ALAND20"] for f in sel.getFeatures()) / 2589988.11
    electors = round(pop * ELECTOR_RATIO)
    rows.append(dict(option=label, population=pop, housing_units=hu, populated_blocks=pop_blocks,
                     total_sq_mi=round(sqmi, 1), land_sq_mi=round(land, 1),
                     est_electors=electors, sigs_needed_25pct=-(-electors // 4),
                     contiguous_parts=nparts, passes_200_inhabitants=pop > 200))
    # attribute fields on the dissolved polygon
    f0 = QgsVectorLayerUtils  # noqa
    out = QgsVectorLayer("Polygon?crs=EPSG:4269&field=option:string&field=population:int&field=sq_mi:double&field=est_electors:int",
                         key, "memory")
    out.dataProvider().addFeatures([])
    feat = QgsFeature(out.fields()); feat.setGeometry(g)
    feat.setAttributes([label, pop, round(sqmi, 1), electors])
    out.dataProvider().addFeature(feat)
    opt_layers[key] = (save(out, key), label, color, pop)
    save(sel, key + "_blocks")
    print(label, "| pop", pop, "| sq mi", round(sqmi, 1), "| parts", nparts)

for ly, nm in [(town, "lake_providence_town"), (lake, "lake_providence_lake"), (county, "east_carroll_parish"),
               (other_places, "places"), (blocks_poly, "census_blocks_2020")]:
    pass
town_l = save(town, "lake_providence_town"); lake_l = save(lake, "lake_providence_lake")
county_ly = save(county, "east_carroll_parish"); blocks_l = save(blocks_poly, "census_blocks_2020")
roads_l = save(roads, "roads"); places_l = save(other_places, "places")
water_l = save(water, "water")

with open(os.path.join(OUTD, "options_summary.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

# ---- styling --------------------------------------------------------------
def fill(layer, color, alpha=0.35, outline=None, width=0.5):
    s = QgsFillSymbol.createSimple({"color": color, "outline_color": outline or color,
                                    "outline_width": str(width)})
    s.setOpacity(alpha); layer.setRenderer(QgsSingleSymbolRenderer(s))

def label(layer, expr, size=8, bold=True, color="#000000"):
    ts = QgsTextFormat(); ts.setFont(QFont("Arial", 1, QFont.Bold if bold else QFont.Normal)); ts.setSize(size)
    ts.setColor(QColor(color))
    b = QgsTextBufferSettings(); b.setEnabled(True); b.setSize(1); b.setColor(QColor("white")); ts.setBuffer(b)
    ls = QgsPalLayerSettings(); ls.fieldName = expr; ls.isExpression = True; ls.setFormat(ts)
    layer.setLabeling(QgsVectorLayerSimpleLabeling(ls)); layer.setLabelsEnabled(True)

fill(county_ly, "#ffffff", 0.0, "#444444", 0.8)
fill(water_l, "#a6cee3", 0.9, "#a6cee3", 0.05)
fill(lake_l, "#6baed6", 1.0, "#3182bd", 0.3)
fill(town_l, "#fdd0a2", 0.8, "#a63603", 0.7)
# blocks: population choropleth
cats = [(0, 0, "#f7f7f7", "0"), (1, 10, "#fee8c8", "1-10"), (11, 50, "#fdbb84", "11-50"),
        (51, 200, "#e34a33", "51-200"), (201, 5000, "#7f0000", "200+")]
blocks_l.setRenderer(QgsGraduatedSymbolRenderer("POP20", [
    QgsRendererRange(lo, hi, QgsFillSymbol.createSimple({"color": c, "outline_color": "#bbbbbb", "outline_width": "0.05"}), lbl)
    for lo, hi, c, lbl in [(a, b, c, d) for a, b, c, d in [(0, 0, "#f7f7f7", "0 people"), (1, 10, "#fee8c8", "1-10"),
                           (11, 50, "#fdbb84", "11-50"), (51, 200, "#e34a33", "51-200"), (201, 5000, "#7f0000", "201+")]]]))
roads_sym = QgsLineSymbol.createSimple({"color": "#555555", "width": "0.25"}); roads_l.setRenderer(QgsSingleSymbolRenderer(roads_sym))
places_sym = QgsFillSymbol.createSimple({"color": "#fdd0a2", "outline_color": "#a63603", "outline_width": "0.5"})
places_l.setRenderer(QgsSingleSymbolRenderer(places_sym)); label(places_l, '"NAME"', 9)
label(town_l, "'Lake Providence\n(excluded - already a town)'", 8, True, "#a63603")

proj = QgsProject.instance(); proj.setCrs(CRS); proj.setTitle("Louisiana City - East Carroll Parish incorporation")
root = proj.layerTreeRoot()
order = []
for key, (ly, lbl, color, pop) in opt_layers.items():
    fill(ly, color, 0.35, color, 0.9); ly.setName(lbl + f"  [{pop:,} pop]")
    label(ly, f"'{key.split('_')[0]}'", 14)
    order.append(ly)
for ly, nm in [(roads_l, "Roads"), (water_l, "Water"), (lake_l, "Lake Providence (lake)"),
               (town_l, "Town of Lake Providence limits"), (places_l, "Other incorporated places"),
               (blocks_l, "2020 census blocks (population)"), (county_ly, "East Carroll Parish")]:
    ly.setName(nm); order.append(ly)
for ly in order:
    proj.addMapLayer(ly, False)
tree_order = [county_ly, *[o for o in order[:len(OPTIONS)]], town_l, places_l, lake_l, water_l, roads_l, blocks_l]
for ly in order:
    root.addLayer(ly)
# order top->bottom: options, then context, blocks at bottom
bottom = [county_ly, roads_l, town_l, places_l, lake_l, water_l, blocks_l]
top = order[:len(OPTIONS)]
root.setHasCustomLayerOrder(True)
root.setCustomLayerOrder(top + [county_ly, roads_l, town_l, places_l, lake_l, water_l, blocks_l])
for k, (ly, *_r) in opt_layers.items():
    root.findLayer(ly.id()).setItemVisibilityChecked(k.startswith("B_"))
root.findLayer(blocks_l.id()).setItemVisibilityChecked(True)
root.findLayer(roads_l.id()).setItemVisibilityChecked(True)
roads_l.setSubsetString("\"MTFCC\" IN ('S1100','S1200')")
roads_l.setRenderer(QgsSingleSymbolRenderer(QgsLineSymbol.createSimple({"color": "#333333", "width": "0.5"})))
label(roads_l, '"FULLNAME"', 7, False, "#222222")

qgz = os.path.join(ROOT, "louisiana_city.qgz")
_ext = QgsRectangle(-91.27, 32.74, -91.05, 33.03)
proj.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(_ext, CRS))
proj.viewSettings().setPresetFullExtent(QgsReferencedRectangle(_ext, CRS))
proj.write(qgz); print("wrote", qgz)

# ---- PNG renders -----------------------------------------------------------
def render(path, vis_key, extent):
    for k, (ly, *_r) in opt_layers.items():
        root.findLayer(ly.id()).setItemVisibilityChecked(k == vis_key)
    s = QgsMapSettings(); s.setDestinationCrs(CRS); s.setOutputSize(QSize(1400, 1500))
    s.setExtent(extent); s.setBackgroundColor(QColor("white"))
    s.setLayers([l for l in root.customLayerOrder() if root.findLayer(l.id()).isVisible()])
    s.setFlag(QgsMapSettings.DrawLabeling, True)
    img = QImage(s.outputSize(), QImage.Format_ARGB32); img.fill(QColor("white"))
    p = QPainter(img); j = QgsMapRendererCustomPainterJob(s, p); j.start(); j.waitForFinished(); p.end()
    img.save(path)

from qgis.PyQt.QtGui import QImage, QPainter
ext = county_ly.extent(); ext.scale(1.05)
north = QgsRectangle(-91.27, 32.78, -91.05, 33.03)
for key in opt_layers:
    render(os.path.join(OUTD, f"option_{key}.png"), key, ext)
render(os.path.join(OUTD, "option_B_north_shore_zoom.png"), "B_north_shore", north)
for k, (ly, *_r) in opt_layers.items():
    root.findLayer(ly.id()).setItemVisibilityChecked(k.startswith("B_"))
proj.write(qgz)

# ---- print layouts: one PDF per option ------------------------------------
from qgis.PyQt.QtCore import QRectF
def layout_pdf(key, ext, name):
    for k, (ly, *_r) in opt_layers.items():
        root.findLayer(ly.id()).setItemVisibilityChecked(k == key)
    lay = QgsPrintLayout(proj); lay.initializeDefaults(); lay.setName(name)
    pg = lay.pageCollection().page(0); pg.setPageSize("A3", QgsLayoutItemPage.Orientation.Landscape)
    m = QgsLayoutItemMap(lay); m.attemptSetSceneRect(QRectF(10, 20, 270, 270)); m.setFrameEnabled(True)
    m.setExtent(ext); m.setLayers([l for l in root.customLayerOrder() if root.findLayer(l.id()).isVisible()])
    lay.addLayoutItem(m)
    t = QgsLayoutItemLabel(lay); t.setText(f"Louisiana City - {opt_layers[key][1]}"); t.setFont(QFont("Arial", 18, QFont.Bold))
    t.attemptSetSceneRect(QRectF(10, 5, 400, 12)); lay.addLayoutItem(t)
    lg = QgsLayoutItemLegend(lay); lg.setLinkedMap(m); lg.setAutoUpdateModel(True)
    lg.attemptSetSceneRect(QRectF(285, 20, 120, 200)); lay.addLayoutItem(lg)
    sb = QgsLayoutItemScaleBar(lay); sb.setLinkedMap(m); sb.setUnits(QgsUnitTypes.DistanceMiles); sb.setUnitLabel("mi")
    sb.setNumberOfSegments(2); sb.setUnitsPerSegment(2); sb.attemptSetSceneRect(QRectF(285, 270, 100, 15)); lay.addLayoutItem(sb)
    r = next(x for x in rows if x["option"] == opt_layers[key][1])
    n = QgsLayoutItemLabel(lay)
    n.setText(f"Pop (2020): {r['population']:,}   Area: {r['total_sq_mi']} sq mi   Est. electors: {r['est_electors']}   25% signatures: ~{r['sigs_needed_25pct']}   >200 inhabitants: {'YES' if r['passes_200_inhabitants'] else 'NO'}\nSource: Census TIGER 2024 / 2020 PL94-171 blocks. Estimates; not a legal boundary description.")
    n.attemptSetSceneRect(QRectF(10, 292, 400, 12)); lay.addLayoutItem(n)
    proj.layoutManager().addLayout(lay)
    QgsLayoutExporter(lay).exportToPdf(os.path.join(OUTD, f"layout_{key}.pdf"), QgsLayoutExporter.PdfExportSettings())
for key in opt_layers:
    layout_pdf(key, north if key != "D_all_rural" else ext, "Layout " + key)
for k, (ly, *_r) in opt_layers.items():
    root.findLayer(ly.id()).setItemVisibilityChecked(k.startswith("B_"))
proj.write(qgz)
app.exitQgis()
