"""Phase 5 (browser-Tableau fallback): export governorate representative points.
Input : data_raw/admin_bounds/syr_admin1.geojson
Output: data_raw/08c_tableau_gov_points.csv (admin1Pcode, name, latitude, longitude)
Centroid of the union of each governorate's polygons (WGS84)."""
import json, csv, sys
sys.path.insert(0, '/home/sam/Downloads/Capstone/.venv/lib/python3.11/site-packages')
from shapely.geometry import shape
from shapely.ops import unary_union

with open('data_raw/admin_bounds/syr_admin1.geojson') as f:
    gj = json.load(f)

rows = []
for feat in gj['features']:
    p = feat['properties']
    geom = shape(feat['geometry'])
    c = unary_union(geom) if geom.geom_type == 'MultiPolygon' else geom
    cent = c.centroid
    rows.append({
        'adm1_pcode': p.get('adm1_pcode'),
        'admin1name': p.get('admin1name') or p.get('adm1_name') or p.get('name'),
        'latitude': round(cent.y, 5),
        'longitude': round(cent.x, 5),
    })

with open('data_raw/08c_tableau_gov_points.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['adm1_pcode','admin1name','latitude','longitude'])
    w.writeheader()
    w.writerows(rows)

print(f"{len(rows)} rows written")
for r in rows:
    print(r['adm1_pcode'], r['admin1name'], r['latitude'], r['longitude'])
