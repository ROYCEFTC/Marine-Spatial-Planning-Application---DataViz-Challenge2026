#!/usr/bin/env python3
"""
Simple test script to verify Copernicus Marine Service connection
"""

import copernicusmarine
import sys
from datetime import datetime, timedelta

def test_connection():
    """Test basic connection and dataset listing"""
    print("Testing Copernicus Marine Service connection...")
    try:
        # Use a date we know exists from existing files
        print("Attempting to access global ocean physics data for 2026-05-20...")
        ds = copernicusmarine.open_dataset(
            dataset_id="cmems_mod_glo_phy_my_0.083deg_P1D-m",
            variables=["thetao", "so"],  # temperature and salinity
            minimum_longitude=14,
            maximum_longitude=34,
            minimum_latitude=-36,
            maximum_latitude=-26,
            start_datetime="2026-05-20",
            end_datetime="2026-05-20",
            minimum_depth=0,
            maximum_depth=5  # Surface layer only
        )
        
        print("SUCCESS: Connected to Copernicus Marine Service")
        print(f"Dataset loaded: {ds.dataset_id}")
        print(f"Available variables: {list(ds.variables.keys())}")
        print(f"Shape of temperature data: {ds.thetao.shape}")
        print(f"Shape of salinity data: {ds.so.shape}")
        
        # Show some basic info
        temp_mean = float(ds.thetao.mean())
        salt_mean = float(ds.so.mean())
        print(f"Mean temperature: {temp_mean:.2f} degrees_C")
        print(f"Mean salinity: {salt_mean:.2f} PSU")
        
        return True
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("Copernicus Connection Test")
    print("=" * 50)
    
    success = test_connection()
    
    print("=" * 50)
    if success:
        print("RESULT: Connection test PASSED")
        print("You can proceed with building the Ocean Intelligence Platform")
    else:
        print("RESULT: Connection test FAILED")
        print("Please check your internet connection and Copernicus credentials")
    print("=" * 50)