for fn in ["green_ocean_complete.html","blue_ocean_complete.html","white_ocean_complete.html"]:
    c = open(fn, encoding="utf-8").read()
    sz = len(c) // 1024
    # Extract panel structures
    import re
    panels = re.findall(r'<div (?:class="panel-header"|id="(?:ui-panel|stats-dashboard|legend-panel)")', c)
    bodies = re.findall(r'class="panel-body"', c)
    headers = re.findall(r'class="panel-header"', c)
    print(f"--- {fn} ({sz}KB) ---")
    print(f"  panel-header divs: {len(headers)}")
    print(f"  panel-body divs: {len(bodies)}")
    print(f"  main panels: {len(panels)}")
    
    # Verify each key feature
    features = {
        "addAITypedMessage": "typing",
        "copernicus-badge": "badge",
        "toggleOceanColour": "oc-toggle",
        "panel-ctrl-btn": "collapse-btn",
    }
    for kw, name in features.items():
        print(f"  {name}: {'yes' if kw in c else 'no'}")
    print()
