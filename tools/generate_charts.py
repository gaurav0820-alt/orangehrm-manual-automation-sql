"""Rebuilds docs/charts/*.png from the manual test case workbook and the automated suite.

    python tools/generate_charts.py
"""
import json
import os
import sys
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)

from chart_style import hbar, stacked_hbar  # noqa: E402
from collect_inventory import collect  # noqa: E402

out = ROOT / "docs" / "charts"
out.mkdir(parents=True, exist_ok=True)

sheet = load_workbook(ROOT / "manual-testing" / "OrangeHRM_Test_Cases.xlsx", read_only=True)["Test Cases"]
rows = list(sheet.iter_rows(values_only=True))
header, cases = rows[0], [dict(zip(rows[0], r)) for r in rows[1:] if r[0]]

modules = list(dict.fromkeys(c["Module"] for c in cases))
automated = [sum(1 for c in cases if c["Module"] == m and c["Automated"] == "Yes") for m in modules]
manual = [sum(1 for c in cases if c["Module"] == m and c["Automated"] != "Yes") for m in modules]
stacked_hbar(out / "manual_cases_by_module.png", modules, automated, manual,
             ["Automated", "Manual only"], "Test cases by module",
             f"{len(cases)} manual test cases, {sum(automated)} of them also automated")

by_type = Counter(c["Test Type"] for c in cases)
hbar(out / "cases_by_type.png", list(by_type), list(by_type.values()),
     "Test cases by test type", "Positive, negative, boundary, security, UI and database checks",
     xlabel="Number of test cases")

by_technique = Counter(c["Technique"] for c in cases if c["Technique"] not in (None, "-"))
hbar(out / "cases_by_technique.png", list(by_technique), list(by_technique.values()),
     "Test design techniques used", "Cases designed with a named technique",
     xlabel="Number of test cases")

items = collect()
by_feature = Counter(i["feature"] for i in items)
hbar(out / "automated_by_feature.png", list(by_feature), list(by_feature.values()),
     "Automated tests by feature", f"{len(items)} PyTest test cases (database checks need local OrangeHRM)")

json.dump({"manual_total": len(cases), "automated_flagged": sum(automated), "by_type": by_type,
           "by_technique": by_technique, "by_priority": Counter(c["Priority"] for c in cases),
           "automated_tests": len(items), "automated_by_feature": by_feature},
          open(out / "inventory.json", "w"), indent=2)
print(f"{len(cases)} manual cases, {len(items)} automated tests -> charts written to {out}")
