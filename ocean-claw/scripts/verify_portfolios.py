"""Verify all features across all 3 portfolios"""
files = ["green_ocean_complete.html", "blue_ocean_complete.html", "white_ocean_complete.html"]
checks = [
    "addAITypedMessage", "copernicus-badge", "Nirvana",
    "toggleOceanColour", "ocLayers", "ocVisible",
    "od_spm", "od_chl", "og_spm", "og_chl",
    "SPM", "CHL", "animate()",
]

for fn in files:
    c = open(fn, encoding="utf-8").read()
    sz = len(c) // 1024
    print(f"--- {fn} ({sz}KB) ---")
    for k in checks:
        ok = "OK" if k in c else "--"
        print(f"  {k:25s} {ok}")
    print()
