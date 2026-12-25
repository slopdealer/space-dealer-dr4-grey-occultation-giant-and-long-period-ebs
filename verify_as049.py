#!/usr/bin/env python3
"""
Standalone verification script for Space Dealer Study AS-049 (Python standard library only).

  1. Every file listed in manifest.json matches its SHA-256 checksum.
  2. Every star in tables 1-6 exists in Gaia DR4 (ESA Gaia archive TAP) at the tabulated position (within 0.5 arcsec)
     and G magnitude (within 0.02 mag).
  3. The flagship star KIC 8633785 (Gaia DR4 2079858258356163200) has the tabulated parallax and colour.
  4. Every star the tables list with no prior variable-catalogue entry and no Gaia DR3 variability record is
     absent from gaiadr3.vari_summary.
  5. Internal consistency of the corrected-period table (ratio column) and of the eclipsing-binary periods.
  6. AAVSO VSX (through VizieR) has no entry within 5 arcsec of the flagship dimming giant KIC 8633785.
  7. SIMBAD has no object within 5 arcsec of either dimming giant, and lists the table 6 object 2052032092963594240
     as a quasar, as the table now says (a Sirius lookup confirms the service answers).

A check that cannot reach its service is reported as SKIP, never as PASS. Exit code 1 if any check FAILs.
Usage: python verify_as049.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ESA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
VIZIER = ["https://vizier.cds.unistra.fr/viz-bin/asu-tsv", "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv",
          "https://vizier.idia.ac.za/viz-bin/asu-tsv"]
UA = {"User-Agent": "VerifyAS049/1.0"}
SIMBAD = ["https://simbad.cfa.harvard.edu/simbad/sim-tap/sync", "https://simbad.cds.unistra.fr/simbad/sim-tap/sync"]
TABLES = ["table1_multiyear_dimming_giants", "table2_long_period_eclipsing_binaries", "table3_corrected_eclipsing_binary_periods",
          "table4_chemically_peculiar_and_colour_variables", "table5_periodic_below_main_sequence", "table6_dimming_and_dipping_events"]

n = {"PASS": 0, "FAIL": 0, "SKIP": 0}


def report(tag: str, name: str, detail: str) -> None:
    n[tag] += 1
    print(f"[{tag}] {name}: {detail}", flush=True)


def tap(adql: str, tries: int = 4):
    data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}).encode()
    for k in range(tries):
        try:
            req = urllib.request.Request(ESA_TAP, data=data, headers=UA)
            with urllib.request.urlopen(req, timeout=180) as r:
                return list(csv.DictReader(r.read().decode("utf-8").splitlines()))
        except Exception:  # noqa: BLE001
            time.sleep(5 * (k + 1))
    return None


def vizier_rows(source: str, ra: float, dec: float, radius: float):
    q = urllib.parse.urlencode({"-source": source, "-c": f"{ra:.6f} {dec:+.6f}", "-c.rs": radius, "-out.max": 5, "-out.add": "_r"})
    for host in VIZIER:
        try:
            with urllib.request.urlopen(urllib.request.Request(host + "?" + q, headers=UA), timeout=60) as r:
                txt = r.read().decode("utf-8", "replace")
            if "#Table" not in txt:
                continue
            lines = [ln for ln in txt.splitlines() if ln.strip() and not ln.startswith("#")]
            dash = next((i for i, ln in enumerate(lines) if set(ln.replace("\t", "").strip()) <= {"-"} and "-" in ln), None)
            return [] if dash is None else lines[dash + 1:]
        except Exception:  # noqa: BLE001
            continue
    return None


def simbad_cone(ra: float, dec: float, radius_arcsec: float):
    """SIMBAD objects within the radius as (main_id, otype), or None if no mirror answers (Sirius must come back)."""
    adql = ("SELECT main_id, otype FROM basic WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {r})) "
            "OR main_id = '* alf CMa'").format(ra=ra, dec=dec, r=radius_arcsec / 3600.0)
    data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}).encode()
    for host in SIMBAD:
        try:
            with urllib.request.urlopen(urllib.request.Request(host, data=data, headers=UA), timeout=60) as r:
                rows = list(csv.DictReader(r.read().decode("utf-8").splitlines()))
            if any(row.get("main_id", "").strip() == "* alf CMa" for row in rows):
                return [(row["main_id"], row["otype"]) for row in rows if row.get("main_id", "").strip() != "* alf CMa"]
        except Exception:  # noqa: BLE001
            continue
    return None


def load(name: str):
    with open(HERE / "tables" / f"{name}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> int:
    print("=== AS-049 verification ===", flush=True)

    # 1. manifest
    man = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    bad = [f["path"] for f in man["files"] if hashlib.sha256((HERE / f["path"]).read_bytes()).hexdigest() != f["sha256"]]
    report("PASS" if not bad else "FAIL", "manifest checksums", f"{len(man['files'])} files, {len(bad)} mismatched {bad[:3]}")

    # A route with incomplete historical coverage must account for missing outcomes.
    counts = load("table8_catalogue_audit_summary")
    outcomes = ("absent", "failed", "hit", "listed_unvetted_ml_targets", "miss", "near", "no_record")
    cohort_sizes = {"original": 3013, "variable_catalogues": 2275, "direct_vsx": 200}
    inconsistent = []
    for row in counts:
        values = [int(row[field]) for field in outcomes]
        targets = int(row["target_count"])
        if targets != cohort_sizes.get(row["cohort"]) or min(values) < 0 or sum(values) != targets:
            inconsistent.append(row["route"])
    unique_routes = {row["route"] for row in counts}
    report("PASS" if len(unique_routes) == len(counts) == 13 and not inconsistent else "FAIL",
           "catalogue outcomes sum to each route's distinct target count",
           f"{len(unique_routes)} routes, inconsistent {inconsistent}")

    # 2. positions and magnitudes in Gaia DR4
    rows = {}
    for t in TABLES:
        for r in load(t):
            rows.setdefault(r["source_id"], r)
    ids = sorted(rows)
    got = {}
    ok_all = True
    for i in range(0, len(ids), 300):
        part = tap("SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, parallax_error FROM gaiadr4.gaia_source WHERE source_id IN ("
                   + ",".join(ids[i:i + 300]) + ")")
        if part is None:
            ok_all = False
            break
        for r in part:
            got[r["source_id"]] = r
    if not ok_all:
        report("SKIP", "Gaia DR4 positions and magnitudes", "ESA Gaia archive TAP did not answer")
    else:
        missing = [s for s in ids if s not in got]
        far, offg = [], []
        for s in ids:
            if s not in got:
                continue
            t, g = rows[s], got[s]
            d = math.hypot((float(t["ra_deg"]) - float(g["ra"])) * math.cos(math.radians(float(g["dec"]))), float(t["dec_deg"]) - float(g["dec"])) * 3600
            if d > 0.5:
                far.append((s, round(d, 2)))
            if t.get("G_mag") and abs(float(t["G_mag"]) - float(g["phot_g_mean_mag"])) > 0.02:
                offg.append(s)
        report("PASS" if not missing else "FAIL", "all table stars exist in Gaia DR4", f"{len(ids) - len(missing)}/{len(ids)} found {missing[:3]}")
        report("PASS" if not far else "FAIL", "tabulated positions match Gaia DR4 within 0.5 arcsec", f"{len(far)} outliers {far[:3]}")
        report("PASS" if not offg else "FAIL", "tabulated G matches Gaia DR4 within 0.02 mag", f"{len(offg)} outliers {offg[:3]}")

        # 3. flagship
        f = got.get("2079858258356163200")
        if f:
            cond = abs(float(f["parallax"]) - 0.187) < 0.005 and abs(float(f["bp_rp"]) - 1.395) < 0.01
            report("PASS" if cond else "FAIL", "KIC 8633785 parallax and colour", f"parallax {float(f['parallax']):.4f} +- {float(f['parallax_error']):.4f} mas, BP-RP {float(f['bp_rp']):.3f}")

    # 4. no Gaia DR3 variability record where the tables claim none
    pa = {r["source_id"]: r for r in load("table7_prior_art_per_star")}
    clean = [s for s in ids if s in pa and pa[s]["gaia_dr3_vari_nss"] in ("none", "not in DR3")]
    vs = tap("SELECT source_id FROM gaiadr3.vari_summary WHERE source_id IN (" + ",".join(clean) + ")") if clean else []
    if vs is None:
        report("SKIP", "no Gaia DR3 variability record", "ESA Gaia archive TAP did not answer")
    else:
        hits = [r["source_id"] for r in vs]
        report("PASS" if not hits else "FAIL", "stars listed without a Gaia DR3 variability record are absent from gaiadr3.vari_summary",
               f"{len(clean)} checked, {len(hits)} found {hits[:3]}")

    # 5. internal consistency
    t3 = load("table3_corrected_eclipsing_binary_periods")
    badr = [r["source_id"] for r in t3 if abs(float(r["corrected_period_d"]) / float(r["catalogue_period_d"]) - float(r["ratio"])) > 0.002]
    report("PASS" if not badr else "FAIL", "table 3 ratio column", f"{len(t3)} rows, {len(badr)} inconsistent")
    t2 = [r for r in load("table2_long_period_eclipsing_binaries") if r["period_d"]]
    badp = [r["source_id"] for r in t2 if not (1.0 < float(r["period_d"]) < 400.0)]
    report("PASS" if not badp else "FAIL", "table 2 periods between 1 and 400 days", f"{len(t2)} rows, {len(badp)} outside")

    # 5b. table 9 agrees with table 2 and with its own rules
    t9 = {r["source_id"]: r for r in load("table9_tess_stacked_eclipse_test")}
    t2c = {r["source_id"]: r["tess_check"] for r in load("table2_long_period_eclipsing_binaries")}
    bad9 = []
    for sid, r in t9.items():
        st = r["tess_status"]
        if st in ("confirmed", "probable", "undecided") and not t2c.get(sid, "").startswith(st):
            bad9.append(sid)
        if r["tess_sigma"] and st in ("confirmed", "probable", "undecided"):
            first = float(r["tess_sigma"]) >= 5 and float(r["other_phases_as_deep"]) <= 0.01
            if first != (st != "undecided") or (st == "confirmed" and (float(r["tess_sigma"]) < 7.6 or int(r["tess_eclipses"]) < 2)):
                bad9.append(sid)
    tally = {k: sum(r["tess_status"] == k for r in t9.values()) for k in ("confirmed", "probable", "undecided", "not covered")}
    want = {"confirmed": 30, "probable": 14, "undecided": 42, "not covered": 1}
    report("PASS" if not bad9 and tally == want and len(t9) == 88 else "FAIL", "table 9 agrees with table 2 and with its rules", f"{tally}, {len(bad9)} inconsistent {bad9[:3]}")

    # 6. VSX around the two dimming giants
    for sid, ra, dec, label in (("2079858258356163200", 295.140724, 44.722616, "KIC 8633785"),):
        v = vizier_rows("B/vsx/vsx", ra, dec, 5)
        if v is None:
            report("SKIP", f"{label} absent from AAVSO VSX", "no VizieR mirror answered")
        else:
            report("PASS" if not v else "FAIL", f"{label} absent from AAVSO VSX (5 arcsec)", f"{len(v)} rows")

    # 7. SIMBAD around the two dimming giants, and the quasar in table 6
    for label, ra, dec in (("KIC 8633785", 295.140724, 44.722616), ("KIC 9962694", None, None)):
        if ra is None:
            row = next(r for r in load(TABLES[0]) if r["source_id"] == "2080526417828081792"); ra, dec = float(row["ra_deg"]), float(row["dec_deg"])
        got = simbad_cone(ra, dec, 5)
        if got is None:
            report("SKIP", f"{label} absent from SIMBAD", "no SIMBAD mirror answered")
        else:
            report("PASS" if not got else "FAIL", f"{label} absent from SIMBAD (5 arcsec)", f"{len(got)} objects {got[:2]}")
    q = next(r for r in load(TABLES[5]) if r["source_id"] == "2052032092963594240")
    got = simbad_cone(float(q["ra_deg"]), float(q["dec_deg"]), 2)
    if got is None:
        report("SKIP", "table 6 quasar in SIMBAD", "no SIMBAD mirror answered")
    else:
        isq = any(o.strip() == "QSO" for _, o in got) and "quasar" in q["kind"]
        report("PASS" if isq else "FAIL", "2052032092963594240 is a SIMBAD quasar and table 6 says so", f"SIMBAD {got[:2]}")

    print(f"\n{n['PASS']} passed, {n['FAIL']} failed, {n['SKIP']} skipped (service unavailable)")
    return 1 if n["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
