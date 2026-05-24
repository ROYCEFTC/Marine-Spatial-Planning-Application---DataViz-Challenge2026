"""Fix generator key names: overall_avg -> avg_sst/avg_nitrate/wind_speed"""
import re

files = ["green_ocean.py", "blue_ocean.py", "white_ocean.py"]

replacements = [
    ("sst_data.get('overall_avg', 'N/A')", "sst_data.get('avg_sst', 'N/A')"),
    ("nutrients_data.get('overall_avg', 'N/A')", "nutrients_data.get('avg_nitrate', 'N/A')"),
    ("wind_data.get('overall_avg', 'N/A')", "wind_data.get('wind_speed', 'N/A')"),
    ("sst.get('overall_avg', 'N/A')", "sst.get('avg_sst', 'N/A')"),
    ("nutrients.get('overall_avg', 'N/A')", "nutrients.get('avg_nitrate', 'N/A')"),
    ("wind.get('overall_avg', 'N/A')", "wind.get('wind_speed', 'N/A')"),
]

for fn in files:
    c = open(fn, encoding="utf-8").read()
    changed = 0
    for old, new in replacements:
        if old in c:
            c = c.replace(old, new)
            changed += 1
            print(f"  {old.split('.get')[0] + '.get(...)':30s} -> OK")
    if changed:
        open(fn, "w", encoding="utf-8").write(c)
        print(f"{fn}: {changed} replacements done")
    else:
        print(f"{fn}: no changes needed")

print("Done")
