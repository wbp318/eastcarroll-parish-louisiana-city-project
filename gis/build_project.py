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
    ("A_far_north",   "A  Far North (north of the lake, lat >= 32.865)", 32.865, "#00897b"),
    ("B_north_shore", "B  North Shore + north (lat >= 32.840, past town limit)", 32.840, "#d81b60"),
    ("C_north_wide",  "C  North Shore wide (lat >= 32.820)", 32.820, "#5e35b1"),
    ("D_all_rural",   "D  Entire rural parish (everything outside Lake Providence)", None, "#1b5e20"),
    ("E_hwy65_north", "E  US-65 / river corridor north (lat >= 32.840, lon >= -91.260)", 32.840, "#00838f", -91.260),
    ("F_hwy65_wide",  "F  US-65 / river corridor wide (lat >= 32.820, lon >= -91.260)", 32.820, "#3949ab", -91.260),
    ("H_north_transylvania", "H  North + Transylvania (west-side corridor; lat >= 32.64, lon >= -91.30)", None, "#0277bd"),
    ("I_north_trans_sond", "I  North + Transylvania + Sondheimer (lat >= 32.50, lon >= -91.30)", None, "#ff6f00"),
    ("J_H_plus_town_south", "J  H + south part of Lake Providence limits (needs LP de-annexation)", None, "#c62828"),
    ("K_I_plus_town_south", "K  I + south part of Lake Providence limits (needs LP de-annexation)", None, "#4e342e"),
    ("G_north_west",  "G  North, west of US-65 (lat >= 32.840, lon < -91.260)", 32.840, "#455a64", None, -91.260),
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

# Microsoft building footprints clipped to the parish (houses, barns, sheds - all structures)
MSB = os.path.join(RAW, "msbuildings", "ec_buildings.gpkg")
bld_all = QgsVectorLayer(MSB + "|layername=ms_buildings", "bld", "ogr")
bld = run("native:clip", INPUT=bld_all, OVERLAY=county)
bld_cent = run("native:centroids", INPUT=bld)

TOWN_SOUTH_LAT = 32.805   # town blocks south of this = 'south part of LP limits'
def _strip(f, in_town, latmin):
    return (not in_town) and float(f["INTPTLON20"]) >= -91.30 and float(f["INTPTLAT20"]) >= latmin
CUSTOM = {
    "H_north_transylvania": lambda f, t: _strip(f, t, 32.64),
    "I_north_trans_sond":   lambda f, t: _strip(f, t, 32.50),
    "J_H_plus_town_south":  lambda f, t: _strip(f, t, 32.64) or (t and float(f["INTPTLAT20"]) < TOWN_SOUTH_LAT),
    "K_I_plus_town_south":  lambda f, t: _strip(f, t, 32.50) or (t and float(f["INTPTLAT20"]) < TOWN_SOUTH_LAT),
}
rows = []
opt_layers = {}
for key, label, cut, color, *extra in OPTIONS:
    lon_min = extra[0] if extra else None
    lon_max = extra[1] if len(extra) > 1 else None
    ids = []
    for f in blocks_poly.getFeatures():
        gid = f["GEOID20"]
        if key in CUSTOM:
            if CUSTOM[key](f, gid in in_town_ids):
                ids.append(gid)
            continue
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
    nbld = run('native:extractbylocation', INPUT=bld_cent, PREDICATE=[0], INTERSECT=dis).featureCount()
    electors = round(pop * ELECTOR_RATIO)
    rows.append(dict(option=label, population=pop, housing_units=hu, building_footprints=nbld, populated_blocks=pop_blocks,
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
water_l = save(water, "water"); bld_l = save(bld, "buildings_ms")
comm_l = save(QgsVectorLayer(os.path.join(RAW, "geofabrik", "ec_osm.gpkg") + "|layername=osm_places", "pl", "ogr"), "communities")
osm_roads = QgsVectorLayer(os.path.join(RAW, "geofabrik", "ec_osm.gpkg") + "|layername=osm_lines", "osm_roads", "ogr")
osm_roads_l = save(run("native:clip", INPUT=osm_roads, OVERLAY=county), "osm_roads")

with open(os.path.join(OUTD, "options_summary.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

# ---- styling --------------------------------------------------------------
from qgis.PyQt.QtCore import Qt, QRectF
from qgis.PyQt.QtGui import QImage, QPainter

def label(layer, expr, size=8, bold=True, color="#111111", minscale=0, maxscale=0, buf="white"):
    ts = QgsTextFormat(); ts.setFont(QFont("Arial", 1, QFont.Bold if bold else QFont.Normal)); ts.setSize(size)
    ts.setColor(QColor(color))
    b = QgsTextBufferSettings(); b.setEnabled(True); b.setSize(1.2); b.setColor(QColor(buf)); ts.setBuffer(b)
    ls = QgsPalLayerSettings(); ls.fieldName = expr; ls.isExpression = True; ls.setFormat(ts)
    if minscale:
        ls.scaleVisibility = True; ls.minimumScale = minscale; ls.maximumScale = maxscale
    layer.setLabeling(QgsVectorLayerSimpleLabeling(ls)); layer.setLabelsEnabled(True)

def outline_only(layer, color, width, dash=False):
    sym = QgsFillSymbol(); sym.deleteSymbolLayer(0)
    fl = QgsSimpleFillSymbolLayer(); fl.setBrushStyle(Qt.NoBrush); fl.setStrokeStyle(Qt.NoPen); sym.appendSymbolLayer(fl)
    ln = QgsSimpleLineSymbolLayer(QColor(color), width)
    if dash: ln.setPenStyle(Qt.DashLine)
    sym.appendSymbolLayer(ln); layer.setRenderer(QgsSingleSymbolRenderer(sym))

def option_style(layer, color):
    sym = QgsFillSymbol(); sym.deleteSymbolLayer(0)
    c = QColor(color); c.setAlpha(22)
    fl = QgsSimpleFillSymbolLayer(); fl.setFillColor(c); fl.setStrokeStyle(Qt.NoPen); sym.appendSymbolLayer(fl)
    sym.appendSymbolLayer(QgsSimpleLineSymbolLayer(QColor("white"), 2.2))      # casing
    sym.appendSymbolLayer(QgsSimpleLineSymbolLayer(QColor(color), 1.2))        # colour line
    layer.setRenderer(QgsSingleSymbolRenderer(sym))

XYZ = "type=xyz&url=https://server.arcgisonline.com/ArcGIS/rest/services/{}/MapServer/tile/%7Bz%7D/%7By%7D/%7Bx%7D&zmax=19&zmin=0"
base_street = QgsRasterLayer(XYZ.format("World_Street_Map"), "Basemap: Esri Street (streets, roads, towns - needs internet)", "wms")
base_img = QgsRasterLayer(XYZ.format("World_Imagery"), "Basemap: Esri Satellite imagery (needs internet)", "wms")

outline_only(county_ly, "#555555", 0.7, dash=True)
tsym = QgsFillSymbol(); tsym.deleteSymbolLayer(0)
tf = QgsSimpleFillSymbolLayer(); tf.setFillColor(QColor(70, 70, 70, 60)); tf.setStrokeStyle(Qt.NoPen); tsym.appendSymbolLayer(tf)
tsym.appendSymbolLayer(QgsSimpleLineSymbolLayer(QColor("white"), 3.6))
tl = QgsSimpleLineSymbolLayer(QColor("#000000"), 1.8); tl.setPenStyle(Qt.DashLine); tsym.appendSymbolLayer(tl)
town_l.setRenderer(QgsSingleSymbolRenderer(tsym))
label(town_l, "'TOWN OF LAKE PROVIDENCE' || char(10) || '(existing limits - not available)'", 10, True, "#000000")
csym = QgsMarkerSymbol.createSimple({"name": "circle", "color": "#ffffff", "outline_color": "#000000", "outline_width": "0.5", "size": "2.6"})
comm_l.setRenderer(QgsSingleSymbolRenderer(csym))
label(comm_l, '"name"', 9, True, "#000000")
outline_only(places_l, "#777777", 0.4)
bsym = QgsFillSymbol.createSimple({"color": "#455a64", "outline_color": "#263238", "outline_width": "0.12"})
bld_l.setRenderer(QgsSingleSymbolRenderer(bsym)); bld_l.setScaleBasedVisibility(True); bld_l.setMinimumScale(120000); bld_l.setMaximumScale(0)
rd = QgsRuleBasedRenderer(QgsLineSymbol.createSimple({"color": "#888888", "width": "0.2"}))
rroot = rd.rootRule()
for name, expr, col, w in [("Highways", "\"highway\" IN ('motorway','trunk','primary')", "#e8913a", "1.0"),
                           ("Secondary", "\"highway\" IN ('secondary','tertiary')", "#f0c24a", "0.7"),
                           ("Local", "\"highway\" NOT IN ('motorway','trunk','primary','secondary','tertiary','track')", "#ffffff", "0.35"),
                           ("Tracks", "\"highway\" = 'track'", "#b8a27a", "0.2")]:
    r = QgsRuleBasedRenderer.Rule(QgsLineSymbol.createSimple({"color": col, "width": w, "capstyle": "round"}), 0, 0, expr, name)
    rroot.appendChild(r)
rroot.removeChildAt(0) if False else None
osm_roads_l.setRenderer(rd)
# census blocks: neutral outlines + population numbers (hidden by default)
bsy = QgsFillSymbol.createSimple({"color": "0,0,0,0", "outline_color": "#6c7a89", "outline_width": "0.15"})
blocks_l.setRenderer(QgsSingleSymbolRenderer(bsy))
label(blocks_l, "if(\"POP20\">0, to_string(\"POP20\"), '')", 8, True, "#1f3a5f", 60000, 0)
lake_l.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({"color": "#7fb5e0", "outline_color": "#3182bd", "outline_width": "0.3"})))
water_l.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({"color": "#a6cee3", "outline_color": "#a6cee3", "outline_width": "0.05"})))
roads_l.setRenderer(QgsSingleSymbolRenderer(QgsLineSymbol.createSimple({"color": "#555555", "width": "0.25"})))

proj = QgsProject.instance(); proj.setCrs(QgsCoordinateReferenceSystem("EPSG:3857"))
proj.setFilePathStorage(Qgis.FilePathType.Relative)   # portable project, no local paths
_md = QgsProjectMetadata(); _md.setAuthor("Louisiana City project"); _md.setTitle("Louisiana City - East Carroll Parish incorporation")
proj.setMetadata(_md)                                  # keeps the OS account name out of the PDFs/project
proj.setTitle("Louisiana City - East Carroll Parish incorporation")
root = proj.layerTreeRoot()
opts = []
for key, (ly, lbl, color, pop) in opt_layers.items():
    option_style(ly, color); ly.setName(f"{lbl}  [{pop:,} pop]")
    label(ly, f"'{key.split('_')[0]}  -  {pop:,} people'", 13, True, color, buf="white")
    opts.append(ly)
for ly, nm in [(town_l, "Town of Lake Providence limits (existing)"), (comm_l, "Communities (OSM)"), (county_ly, "East Carroll Parish line"),
               (bld_l, "Houses & buildings (Microsoft footprints)"), (blocks_l, "2020 census blocks + population"),
               (osm_roads_l, "OSM roads (vector)"), (roads_l, "Census TIGER roads"), (lake_l, "Lake Providence (lake)"),
               (water_l, "Water"), (places_l, "Other places")]:
    ly.setName(nm)
order = opts + [comm_l, town_l, county_ly, bld_l, blocks_l, osm_roads_l, roads_l, lake_l, water_l, places_l, base_img, base_street]
for ly in order:
    proj.addMapLayer(ly, False); root.addLayer(ly)
def vis(ly, on): root.findLayer(ly.id()).setItemVisibilityChecked(on)
for ly in order: vis(ly, False)
for ly in [comm_l, town_l, county_ly, bld_l, base_street]: vis(ly, True)
vis([l for k, (l, *_r) in opt_layers.items() if k.startswith("B_")][0], True)

_tr = QgsCoordinateTransform(CRS, proj.crs(), proj.transformContext())
def X(rect): return _tr.transformBoundingBox(rect)
northrect = QgsRectangle(-91.27, 32.74, -91.05, 33.03)
proj.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(X(northrect), proj.crs()))
proj.viewSettings().setPresetFullExtent(QgsReferencedRectangle(X(northrect), proj.crs()))
bmm = proj.bookmarkManager()
for nm, rect in [("Overview - north of Lake Providence", northrect), ("East Carroll Parish", county_ly.extent()),
                 ("Lake Providence lake + town edge", QgsRectangle(-91.23, 32.79, -91.15, 32.87))] + \
                [(f"Option {k.split('_')[0]}", ly.extent()) for k, (ly, *_r) in opt_layers.items()]:
    bk = QgsBookmark(); bk.setName(nm); bk.setExtent(QgsReferencedRectangle(rect, CRS)); bmm.addBookmark(bk)
qgz = os.path.join(ROOT, "louisiana_city.qgz")
proj.write(qgz); print("wrote", qgz)

def only_option(key):
    for k, (ly, *_r) in opt_layers.items(): vis(ly, k == key)

def render(path, key, rect, size=(1600, 1600)):
    only_option(key)
    st = QgsMapSettings(); st.setDestinationCrs(proj.crs()); st.setOutputSize(QSize(*size))
    st.setExtent(X(rect)); st.setBackgroundColor(QColor("white"))
    st.setLayers([l for l in order if root.findLayer(l.id()).isVisible()])
    st.setFlag(QgsMapSettings.DrawLabeling, True)
    img = QImage(st.outputSize(), QImage.Format_ARGB32); img.fill(QColor("white"))
    pt = QPainter(img); job = QgsMapRendererCustomPainterJob(st, pt); job.start(); job.waitForFinished(); pt.end()
    img.save(path)

def layout_pdf(key, rect):
    only_option(key)
    lay = QgsPrintLayout(proj); lay.initializeDefaults(); lay.setName("Layout " + key)
    lay.pageCollection().page(0).setPageSize("A3", QgsLayoutItemPage.Orientation.Landscape)
    m = QgsLayoutItemMap(lay); m.attemptSetSceneRect(QRectF(10, 20, 270, 270)); m.setFrameEnabled(True)
    m.setExtent(X(rect)); m.setLayers([l for l in order if root.findLayer(l.id()).isVisible()]); lay.addLayoutItem(m)
    t = QgsLayoutItemLabel(lay); t.setText(f"Louisiana City - {opt_layers[key][1]}"); t.setFont(QFont("Arial", 18, QFont.Bold))
    t.attemptSetSceneRect(QRectF(10, 5, 400, 12)); lay.addLayoutItem(t)
    lg = QgsLayoutItemLegend(lay); lg.setLinkedMap(m); lg.setLegendFilterByMapEnabled(True)
    lg.attemptSetSceneRect(QRectF(285, 20, 120, 200)); lay.addLayoutItem(lg)
    sb = QgsLayoutItemScaleBar(lay); sb.setLinkedMap(m); sb.setUnits(QgsUnitTypes.DistanceMiles); sb.setUnitLabel("mi")
    sb.setNumberOfSegments(2); sb.setUnitsPerSegment(2); sb.attemptSetSceneRect(QRectF(285, 270, 100, 15)); lay.addLayoutItem(sb)
    r = next(x for x in rows if x["option"] == opt_layers[key][1])
    n = QgsLayoutItemLabel(lay)
    n.setText(f"Pop (2020): {r['population']:,}   Structures: {r['building_footprints']:,}   Area: {r['total_sq_mi']} sq mi   Est. electors: {r['est_electors']}   25% signatures: ~{r['sigs_needed_25pct']}   >200 inhabitants: {'YES' if r['passes_200_inhabitants'] else 'NO'}\nSources: Census TIGER 2024 / 2020 blocks; Microsoft building footprints; OpenStreetMap; Esri basemap. Estimates, not a legal description.")
    n.attemptSetSceneRect(QRectF(10, 292, 400, 12)); lay.addLayoutItem(n)
    proj.layoutManager().addLayout(lay)
    QgsLayoutExporter(lay).exportToPdf(os.path.join(OUTD, f"layout_{key}.pdf"), QgsLayoutExporter.PdfExportSettings())

for key in opt_layers:
    render(os.path.join(OUTD, f"option_{key}.png"), key, northrect if key[0] not in "DHIJK" else county_ly.extent())
render(os.path.join(OUTD, "option_B_closeup.png"), "B_north_shore", QgsRectangle(-91.215, 32.80, -91.13, 32.87))
for key in opt_layers:
    layout_pdf(key, northrect if key[0] not in "DHIJK" else county_ly.extent())
only_option([k for k in opt_layers if k.startswith("B_")][0])
proj.write(qgz)
sys.path.insert(0, ROOT)
from sanitize_project import sanitize
sanitize(qgz)          # anonymise + make paths relative
app.exitQgis()
