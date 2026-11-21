"""
Phase 3 final step — build the master 14-governorate analysis table.
Joins: WB damage/reconstruction (01b), IOM DTM rollup (04b),
       HNRP PiN (05b), NTL monthly series (06c).
Outputs: data_raw/master_governorate_analysis.csv
Every derivation is logged to stdout for the changelog.
"""
import csv

RAW = "/home/sam/Downloads/Capstone/data_raw/"

# ---- canonical reference (from docs/changelog.md) ----
PCODES = ["SY01","SY02","SY03","SY04","SY05","SY06","SY07","SY08","SY09","SY10","SY11","SY12","SY13","SY14"]
NAMES = {"SY01":"Damascus","SY02":"Aleppo","SY03":"Rural Damascus","SY04":"Homs","SY05":"Hama",
         "SY06":"Lattakia","SY07":"Idleb","SY08":"Al-Hasakeh","SY09":"Deir-ez-Zor","SY10":"Tartous",
         "SY11":"Ar-Raqqa","SY12":"Dar'a","SY13":"As-Sweida","SY14":"Quneitra"}
AREAS = {"SY01":116.68,"SY02":19891.01,"SY03":26262.19,"SY04":43231.36,"SY05":11094.84,
         "SY06":2388.35,"SY07":5416.46,"SY08":23168.88,"SY09":25157.63,"SY10":1873.98,
         "SY11":17627.37,"SY12":3833.53,"SY13":6358.06,"SY14":1718.07}

# WB naming -> P-code alias (Damascus city -> Damascus is the known WB quirk)
WB_ALIAS = {"Damascus city":"SY01","Damascus":"SY01","Aleppo":"SY02","Rif Dimashq":"SY03","Homs":"SY04","Hama":"SY05",
            "Lattakia":"SY06","Idleb":"SY07","Al-Hasakeh":"SY08","Deir-ez-Zor":"SY09",
            "Tartous":"SY10","Ar-Raqqa":"SY11","Dar'a":"SY12","As-Sweida":"SY13","Quneitra":"SY14"}

master = {pc: {"name": NAMES[pc], "area_km2": AREAS[pc]} for pc in PCODES}

# ---- 1. WB damage/reconstruction ----
for row in csv.DictReader(open(RAW + "01b_WB_governorate_damage_reconstruction.csv")):
    pc = WB_ALIAS[row["governorate"]]
    m = master[pc]
    m["damage_total_musd"] = float(row["damage_total_musd"])
    m["recon_total_musd"] = float(row["recon_total_musd"])
    m["damage_residential_musd"] = float(row["damage_residential_musd"])
    m["damage_infrastructure_musd"] = float(row["damage_infrastructure_musd"])
print("01b joined: 14/14" if all("damage_total_musd" in master[p] for p in PCODES) else "01b JOIN ERROR")

# ---- 2. IOM DTM rollup ----
for row in csv.DictReader(open(RAW + "04b_IOM_governorate_rollup.csv")):
    m = master[row["admin1Pcode"]]
    m["pop_total"] = float(row["total_population"])
    m["residents"] = float(row["resident_individuals"])
    m["idp_returnees_since_dec2024"] = float(row["idp_returnees_since_dec2024"])
    m["idps_current"] = float(row["idp_individuals"])
    m["returnees_abroad_origin"] = float(row["returnees_from_abroad_origin_since_dec2024"])
print("04b joined: 14/14" if all("pop_total" in master[p] for p in PCODES) else "04b JOIN ERROR")

# ---- 3. HNRP PiN ----
for row in csv.DictReader(open(RAW + "05b_HNRP_governorate_pin.csv")):
    m = master[row["admin1Pcode"]]
    m["pin_intersector"] = float(row["intersector_pin"])
    m["pin_target"] = float(row["intersector_target"])
    m["severity_mode"] = row["severity_mode"]
    m["shelter_pin"] = float(row["shelter_pin"])
    m["health_pin"] = float(row["health_pin"])
    m["fsal_pin"] = float(row["fsal_pin"])
print("05b joined: 14/14" if all("pin_intersector" in master[p] for p in PCODES) else "05b JOIN ERROR")

# ---- 4. NTL: trend metrics from monthly series ----
rows = list(csv.DictReader(open(RAW + "06c_NTL_governorate_monthly.csv")))

def annual_mean(rows, year):
    sel = [r for r in rows if r["month"].startswith(year)]
    n = len(sel)
    return {pc: sum(float(r[pc]) for r in sel)/n for pc in PCODES}

pre    = {y: annual_mean(rows, y) for y in ("2012","2013")}   # pre-war baseline
trough = {y: annual_mean(rows, y) for y in ("2015","2016")}   # conflict trough
post   = {y: annual_mean(rows, y) for y in ("2021","2022")}    # latest available
print("NTL windows: baseline 2012-13, trough 2015-16, recent 2021-22 (8 months of 2022)")

def avg2(a, b, pc): return (a[pc] + b[pc]) / 2

for pc in PCODES:
    m = master[pc]
    base = avg2(pre["2012"], pre["2013"], pc)
    low  = avg2(trough["2015"], trough["2016"], pc)
    now  = avg2(post["2021"], post["2022"], pc)
    m["ntl_baseline_2012_13"] = base
    m["ntl_trough_2015_16"] = low
    m["ntl_recent_2021_22"] = now
    m["ntl_collapse_pct"] = (low/base - 1) * 100 if base > 0 else float("nan")
    m["ntl_rebound_ratio"] = now/low if low > 0 else float("nan")   # >1 = recovering
print("06c joined: 14/14" if all("ntl_baseline_2012_13" in master[p] for p in PCODES) else "06c JOIN ERROR")

# ---- 5. Derived metrics ----
for pc in PCODES:
    m = master[pc]
    m["recon_cost_per_capita_usd"] = m["recon_total_musd"] * 1e6 / m["pop_total"]
    m["damage_density_musd_km2"] = m["damage_total_musd"] / m["area_km2"]
    m["returnee_share_pct"] = m["idp_returnees_since_dec2024"] / m["pop_total"] * 100
    m["idp_share_pct"] = m["idps_current"] / m["pop_total"] * 100
    m["pin_share_pct"] = m["pin_intersector"] / m["pop_total"] * 100
    m["returnee_per_damage_musd"] = m["idp_returnees_since_dec2024"] / m["recon_total_musd"]

# ---- 6. write master table ----
COLS = ["admin1Pcode","name","area_km2",
        # damage / cost axis
        "damage_total_musd","damage_residential_musd","damage_infrastructure_musd",
        "recon_total_musd","recon_cost_per_capita_usd","damage_density_musd_km2",
        # population / recovery axis
        "pop_total","residents","idps_current","idp_share_pct",
        "idp_returnees_since_dec2024","returnee_share_pct","returnee_per_damage_musd",
        "returnees_abroad_origin",
        # need axis
        "pin_intersector","pin_share_pct","pin_target","severity_mode",
        "shelter_pin","health_pin","fsal_pin",
        # NTL axis
        "ntl_baseline_2012_13","ntl_trough_2015_16","ntl_recent_2021_22",
        "ntl_collapse_pct","ntl_rebound_ratio"]

with open(RAW + "master_governorate_analysis.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
    w.writeheader()
    for pc in PCODES:
        w.writerow(master[pc])

# ---- 7. validation summary ----
tot_recon = sum(master[p]["recon_total_musd"] for p in PCODES)
tot_pop = sum(master[p]["pop_total"] for p in PCODES)
tot_pin = sum(master[p]["pin_intersector"] for p in PCODES)
print(f"\nMaster table written: master_governorate_analysis.csv")
print(f"  recon total: {tot_recon:,.0f} M USD (expect ~215,558)")
print(f"  pop total:   {tot_pop:,.0f} (expect ~28,415,514)")
print(f"  PiN total:   {tot_pin:,.0f} (expect ~15,598,267)")

print(f"\n{'Pcode':6} {'Name':15} {'recon/cap':>10} {'ret%':>6} {'PiN%':>6} {'NTL reb':>8}")
for pc in PCODES:
    m = master[pc]
    print(f"{pc:6} {m['name']:15} {m['recon_cost_per_capita_usd']:10,.0f} "
          f"{m['returnee_share_pct']:6.1f} {m['pin_share_pct']:6.1f} {m['ntl_rebound_ratio']:8.2f}")
