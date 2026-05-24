import re
for fn in ["green_ocean.py", "blue_ocean.py", "white_ocean.py"]:
    c = open(fn, encoding="utf-8").read()
    opens = len(re.findall(r'panel-body">', c))
    print(fn)
    print("  panel-body opens:", opens)
    for section in ["ui-panel", "stats-dashboard", "legend-panel"]:
        idx = c.find('id="' + section + '"')
        has = c.find("panel-body", idx, idx + 200) >= 0 if idx >= 0 else False
        print(" ", section + ":", "OK" if has else "MISSING" if idx >= 0 else "NOT FOUND")
    if "blue" in fn:
        has_drag = "makeDraggable(chatPanel, document.getElementById(" in c
        has_min = "ai-minimize').innerHTML" in c
        print("  chat drag handle:", "OK" if has_drag else "MISSING")
        print("  minimize this:", "OK" if has_min else "MISSING")
    print()
