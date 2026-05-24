#!/usr/bin/env python3
"""
Test script to verify Copernicus Marine Service connection and data fetching
"""

import copernicusmarine
import xarray as xr
import json
from datetime import datetime, timedelta

def test_nitrates():
    """Test fetching nitrate data"""
    print("Testing nitrate data fetch...")
    try:
        # Fetch recent nitrate data for South Africa region
        dataset = copernicusmarine.open_dataset(
            dataset_id="cmems_obs-ins_glo_bgc-nut_my_na_irrhistory",
            variables=["NO3"],
            minimum_longitude=14,
            maximum_longitude=34,
            minimum_latitude=-36,
            maximum_latitude=-26,
            start_datetime=(datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d'),
            end_datetime=datetime.now().strftime('%Y-%m-%d')
        )
        
        print(f"✓ Nitrate data fetched successfully!")
        print(f"  Dataset shape: {dataset.NO3.shape}")
        print(f"  Variables: {list(dataset.variables.keys())}")
        print(f"  Time range: {dataset.time.min().values} to {dataset.time.max().values}")
        
        # Basic stats
        no3_data = dataset.NO3.values.flatten()
        no3_data = no3_data[~np.isnan(no3_data)]  # Remove NaN values
        if len(no3_data) > 0:
            print(f"  NO3 range: {np.min(no3_data):.3f} to {np.max(no3_data):.3f} μmol/L")
            print(f"  NO3 mean: {np.mean(no3_data):.3f} μmol/L")
        
        return True
    except Exception as e:
        print(f"✗ Error fetching nitrate data: {e}")
        return False

def test_salinity():
    """Test fetching salinity data"""
    print("\nTesting salinity data fetch...")
    try:
        # Fetch salinity data
        dataset = copernicusmarine.open_dataset(
            dataset_id="cmems_mod_glo_phy_my_0.083_P1D-m",
            variables=["SO"],  # Salinity
            minimum_longitude=14,
            maximum_longitude=34,
            minimum_latitude=-36,
            maximum_latitude=-26,
            start_datetime=(datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d'),
            end_datetime=datetime.now().strftime('%Y-%m-%d')
        )
        
        print(f"✓ Salinity data fetched successfully!")
        print(f"  Dataset shape: {dataset.SO.shape}")
        print(f"  Variables: {list(dataset.variables.keys())}")
        
        # Basic stats
        so_data = dataset.SO.values.flatten()
        so_data = so_data[~np.isnan(so_data)]
        if len(so_data) > 0:
            print(f"  Salinity range: {np.min(so_data):.2f} to {np.max(so_data):.2f} PSU")
            print(f"  Salinity mean: {np.mean(so_data):.2f} PSU")
        
        return True
    except Exception as e:
        print(f"✗ Error fetching salinity data: {e}")
        return False

def test_chlorophyll():
    """Test fetching chlorophyll data"""
    print("\nTesting chlorophyll data fetch...")
    try:
        # Fetch chlorophyll data
        dataset = copernicusmarine.open_dataset(
            dataset_id="OCEANCOLOUR_GLO_BGC_L4_MY_009_104",
            variables=["CHL"],  # Chlorophyll
            minimum_longitude=14,
            maximum_longitude=34,
            minimum_latitude=-36,
            maximum_latitude=-26,
            start_datetime=(datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d'),
            end_datetime=datetime.now().strftime('%Y-%m-%d')
        )
        
        print(f"✓ Chlorophyll data fetched successfully!")
        print(f"  Dataset shape: {dataset.CHL.shape}")
        print(f"  Variables: {list(dataset.variables.keys())}")
        
        # Basic stats
        chl_data = dataset.CHL.values.flatten()
        chl_data = chl_data[~np.isnan(chl_data)]
        if len(chl_data) > 0:
            print(f"  Chlorophyll range: {np.min(chl_data):.4f} to {np.max(chl_data):.4f} mg/m³")
            print(f"  Chlorophyll mean: {np.mean(chl_data):.4f} mg/m³")
        
        return True
    except Exception as e:
        print(f"✗ Error fetching chlorophyll data: {e}")
        return False

def test_sst():
    """Test fetching sea surface temperature data"""
    print("\nTesting SST data fetch...")
    try:
        # Fetch SST data (thetao is potential temperature, often used for SST)
        dataset = copernicusmarine.open_dataset(
            dataset_id="cmems_mod_glo_phy_my_0.083_P1D-m",
            variables=["THETAO"],  # Potential temperature at surface
            minimum_longitude=14,
            maximum_longitude=34,
            minimum_latitude=-36,
            maximum_latitude=-26,
            start_datetime=(datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d'),
            end_datetime=datetime.now().strftime('%Y-%m-%d')
        )
        
        print(f"✓ SST data fetched successfully!")
        print(f"  Dataset shape: {dataset.THETAO.shape}")
        print(f"  Variables: {list(dataset.variables.keys())}")
        
        # Convert from Kelvin to Celsius if needed
        sst_data = dataset.THETAO.values.flatten()
        sst_data = sst_data[~np.isnan(sst_data)]
        if len(sst_data) > 0:
            # If data is in Kelvin, convert to Celsius
            if np.mean(sst_data) > 100:  # Likely Kelvin
                sst_data_c = sst_data - 273.15
                print(f"  SST range: {np.min(sst_data_c):.1f} to {np.max(sst_data_c):.1f} °C")
                print(f"  SST mean: {np.mean(sst_data_c):.1f} °C")
            else:
                print(f"  SST range: {np.min(sst_data):.1f} to {np.max(sst_data):.1f} (units)")
                print(f"  SST mean: {np.mean(sst_data):.1f} (units)")
        
        return True
    except Exception as e:
        print(f"✗ Error fetching SST data: {e}")
        return False

def test_spm():
    """Test fetching suspended particulate matter data"""
    print("\nTesting SPM data fetch...")
    try:
        # Try to get SPM from the same chlorophyll dataset or look for specific SPM dataset
        dataset = copernicusmarine.open_dataset(
            dataset_id="OCEANCOLOUR_GLO_BGC_L4_MY_009_104",
            variables=["TSM"],  # Total Suspended Matter (sometimes available)
            minimum_longitude=14,
            maximum_longitude=34,
            minimum_latitude=-36,
            maximum_latitude=-26,
            start_datetime=(datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d'),
            end_datetime=datetime.now().strftime('%Y-%m-%d')
        )
        
        print(f"✓ SPM/TSM data fetched successfully!")
        print(f"  Dataset shape: {dataset.TSM.shape}")
        print(f"  Variables: {list(dataset.variables.keys())}")
        
        # Basic stats
        tsm_data = dataset.TSM.values.flatten()
        tsm_data = tsm_data[~np.isnan(tsm_data)]
        if len(tsm_data) > 0:
            print(f"  TSM range: {np.min(tsm_data):.2f} to {np.max(tsm_data):.2f} g/m³")
            print(f"  TSM mean: {np.mean(tsm_data):.2f} g/m³")
        
        return True
    except Exception as e:
        print(f"✗ Error fetching SPM/TSM data: {e}")
        # Try alternative variable name
        try:
            dataset = copernicusmarine.open_dataset(
                dataset_id="OCEANCOLOUR_GLO_BGC_L4_MY_009_104",
                variables=["SPM"],  # Suspended Particulate Matter
                minimum_longitude=14,
                maximum_longitude=34,
                minimum_latitude=-36,
                maximum_latitude=-26,
                start_datetime=(datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d'),
                end_datetime=datetime.now().strftime('%Y-%m-%d')
            )
            
            print(f"✓ SPM data fetched successfully with SPM variable!")
            print(f"  Dataset shape: {dataset.SPM.shape}")
            
            spm_data = dataset.SPM.values.flatten()
            spm_data = spm_data[~np.isnan(spm_data)]
            if len(spm_data) > 0:
                print(f"  SPM range: {np.min(spm_data):.2f} to {np.max(spm_data):.2f}")
                print(f"  SPM mean: {np.mean(spm_data):.2f}")
            
            return True
        except Exception as e2:
            print(f"✗ Also failed with SPM variable: {e2}")
            return False

if __name__ == "__main__":
    import numpy as np
    
    print("=" * 60)
    print("OCEAN INTELLIGENCE PLATFORM - Copernicus Data Test")
    print("=" * 60)
    print(f"Test time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Run all tests
    results = {}
    results['nitrates'] = test_nitrates()
    results['salinity'] = test_salinity()
    results['chlorophyll'] = test_chlorophyll()
    results['sst'] = test_sst()
    results['spm'] = test_spm()
    
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    for test, passed in results.items():
        status = "PASS" if passed else "FAIL"
        print(f"{test.upper():<12}: {status}")
    
    total_passed = sum(results.values())
    print(f"\nPassed: {total_passed}/5 tests")
    
    if total_passed == 5:
        print("🎉 All tests passed! Ready to build the Ocean Intelligence Platform.")
    else:
        print("⚠️  Some tests failed. Check network connection and dataset availability.")