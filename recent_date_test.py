#!/usr/bin/env python3
"""
Test accessing recent data that should exist
"""

import copernicusmarine
from datetime import datetime, timedelta

def test_recent_data():
    """Test with a date we know should exist based on existing files"""
    print("Testing with date from existing NetCDF files...")
    
    # From the error, the dataset goes up to 2026-04-28
    test_date = "2026-04-28"
    
    try:
        print(f"Accessing data for {test_date}...")
        ds = copernicusmarine.open_dataset(
            dataset_id="cmems_mod_glo_phy_my_0.083deg_P1D-m",
            variables=["thetao"],  # Just temperature to keep it simple
            minimum_longitude=14,
            maximum_longitude=34,
            minimum_latitude=-36,
            maximum_latitude=-26,
            start_datetime=test_date,
            end_datetime=test_date
            # Note: Not specifying depth to avoid coordinate issues
        )
        
        print("SUCCESS!")
        print(f"Dataset type: {type(ds)}")
        print(f"Dataset keys: {list(ds.keys()) if hasattr(ds, 'keys') else 'N/A'}")
        print(f"Temperature variable: {'thetao' in ds}")
        if 'thetao' in ds:
            print(f"Temperature shape: {ds.thetao.shape}")
            # Calculate mean over all dimensions for a quick check
            temp_mean = float(ds.thetao.mean())
            print(f"Mean temperature: {temp_mean:.2f} °C")
        print(f"Other variables: {[v for v in ds.variables if v not in ['thetao', 'time', 'latitude', 'longitude']]}")
        return True
        
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("Recent Date Access Test")
    print("=" * 50)
    
    success = test_recent_data()
    
    print("=" * 50)
    if success:
        print("RESULT: Test PASSED")
        print("Can access Copernicus data for recent dates")
    else:
        print("RESULT: Test FAILED") 
    print("=" * 50)