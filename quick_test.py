print("Quick test - checking if we can import modules")
try:
    import copernicusmarine
    print("copernicusmarine imported successfully")
except Exception as e:
    print(f"Failed to import copernicusmarine: {e}")

try:
    import xarray as xr
    print("xarray imported successfully")
except Exception as e:
    print(f"Failed to import xarray: {e}")

print("Done")