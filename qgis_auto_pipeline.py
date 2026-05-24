#!/usr/bin/env python3
"""
Ocean Data Pipeline for Ocean Intelligence Platform
Fetches ocean variables from Copernicus Marine Service and prepares web-ready data
"""

import os
import sys
import numpy as np
import xarray as xr
import copernicusmarine
from datetime import datetime, timedelta
import json
import warnings
warnings.filterwarnings('ignore')

# Configuration
DATA_DIR = "./data"
TILES_DIR = "./web/tiles"
REGION = {
    'min_lon': 14,
    'max_lon': 34,
    'min_lat': -36,
    'max_lat': -26
}

# Ensure directories exist
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(TILES_DIR, exist_ok=True)

# Variable configurations matching the user's specification
VARIABLES = [
    {
        'name': 'nitrates',
        'api_var': 'NO3',
        'dataset': 'cmems_obs-ins_glo_bgc-nut_my_na_irrhistory',
        'color_scale': ['#440154', '#31688e', '#35b779', '#fdcc8a', '#fde725'],  # Blue-Green-Red
        'units': 'μmol/L',
        'value_range': [0, 20]  # Typical nitrate range for visualization
    },
    {
        'name': 'salinity',
        'api_var': 'SO',
        'dataset': 'cmems_mod_glo_phy_my_0.083_P1D-m',
        'color_scale': ['#440154', '#31688e', '#35b779', '#fde725', '#fc8961'],  # Purple-Green-Orange-Red
        'units': 'PSU',
        'value_range': [30, 38]  # Typical ocean salinity range
    },
    {
        'name': 'chlorophyll',
        'api_var': 'CHL',
        'dataset': 'OCEANCOLOUR_GLO_BGC_L4_MY_009_104',
        'color_scale': ['#08306b', '#238b45', '#fed976', '#fd8d3c', '#800026'],  # Dark blue-Green-Yellow-Red
        'units': 'mg/m³',
        'value_range': [0.01, 10],  # Log scale typical for chlorophyll
        'log_scale': True
    },
    {
        'name': 'sst',
        'api_var': 'thetao',
        'dataset': 'cmems_mod_glo_phy_my_0.083_P1D-m',
        'color_scale': ['#08306b', '#238b45', '#fed976', '#fd8d3c', '#800026'],  # Dark blue-Yellow-Orange-Red (cold to hot)
        'units': '°C',
        'value_range': [-2, 30],  # Extended range to capture extremes
        'temp_offset': 273.15  # Convert from Kelvin to Celsius if needed
    },
    {
        'name': 'spm',
        'api_var': 'TSM',  # Total Suspended Matter (often available in ocean colour datasets)
        'dataset': 'OCEANCOLOUR_GLO_BGC_L4_MY_009_104',
        'color_scale': ['#ffffff', '#a6cee3', '#1f78b4', '#b2df8a', '#33a02c'],  # Clear blue to brown/green
        'units': 'mg/L',
        'value_range': [0, 50]  # Typical SPM range
    }
]

def fetch_variable_data(var_config, target_date=None):
    """
    Fetch data for a specific variable from Copernicus Marine Service
    """
    if target_date is None:
        target_date = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
    
    print(f"Fetching {var_config['name']} ({var_config['api_var']}) for {target_date}...")
    
    try:
        # Prepare request parameters
        kwargs = {
            'dataset_id': var_config['dataset'],
            'variables': [var_config['api_var']],
            'minimum_longitude': REGION['min_lon'],
            'maximum_longitude': REGION['max_lon'],
            'minimum_latitude': REGION['min_lat'],
            'maximum_latitude': REGION['max_lat'],
            'start_datetime': target_date,
            'end_datetime': target_date
        }
        
        # Handle depth for 3D variables (like temperature/salinity profiles)
        if var_config['name'] in ['salinity', 'sst']:
            kwargs.update({
                'minimum_depth': 0,
                'maximum_depth': 5  # Surface layer only
            })
        
        # Fetch the data
        dataset = copernicusmarine.open_dataset(**kwargs)
        
        # Extract the data variable
        data_var = dataset[var_config['api_var']]
        
        # Apply unit conversions if needed
        if var_config['name'] == 'sst' and 'temp_offset' in var_config:
            # Check if data appears to be in Kelvin (typical ocean values > 100K)
            sample_val = float(data_var.mean())
            if sample_val > 100:  # Likely Kelvin
                data_var = data_var - var_config['temp_offset']
                print(f"  Converted temperature from Kelvin to Celsius")
        
        # Compute temporal mean (average over the day)
        if 'time' in data_var.dims:
            data_var = data_var.mean(dim='time')
        
        # Spatial subset to our region of interest (already done by Copernicus request)
        # But we'll ensure we have the right coordinates
        print(f"  Data shape: {data_var.shape}")
        print(f"  Coordinates: {list(data_var.coords.keys())}")
        
        # Get actual data values
        data_array = data_var.values
        
        # Handle masking for invalid values
        if hasattr(data_array, 'mask'):
            # If it's a masked array, fill masked values with NaN
            data_array = data_array.filled(np.nan)
        
        # Replace fill values with NaN if needed
        if hasattr(dataset, '_FillValue'):
            data_array[data_array == dataset._FillValue] = np.nan
        
        # Basic statistics
        valid_data = data_array[~np.isnan(data_array)]
        if len(valid_data) > 0:
            data_min = np.nanmin(valid_data)
            data_max = np.nanmax(valid_data)
            data_mean = np.nanmean(valid_data)
            print(f"  Data range: {data_min:.3f} to {data_max:.3f} {var_config['units']}")
            print(f"  Data mean: {data_mean:.3f} {var_config['units']}")
        else:
            print(f"  WARNING: No valid data found for {var_config['name']}")
            return None
            
        return {
            'data': data_array,
            'latitude': dataset.latitude.values,
            'longitude': dataset.longitude.values,
            'time': dataset.time.values if 'time' in dataset.dims else None,
            'variable': var_config['api_var'],
            'units': var_config['units'],
            'value_range': var_config['value_range'],
            'color_scale': var_config['color_scale'],
            'log_scale': var_config.get('log_scale', False)
        }
        
    except Exception as e:
        print(f"  ERROR fetching {var_config['name']}: {str(e)}")
        return None

def save_data_as_netcdf(data_dict, var_name, target_date):
    """
    Save fetched data as NetCDF file for archival
    """
    if data_dict is None:
        return False
        
    try:
        # Create xarray Dataset
        ds = xr.Dataset(
            {
                var_name: (['latitude', 'longitude'], data_dict['data'])
            },
            coords={
                'latitude': data_dict['latitude'],
                'longitude': data_dict['longitude']
            },
            attrs={
                'description': f'{var_name} data from Copernicus Marine Service',
                'source': data_dict.get('variable', 'unknown'),
                'units': data_dict['units'],
                'created': datetime.now().isoformat()
            }
        )
        
        # Add time dimension if available
        if data_dict['time'] is not None and len(data_dict['time']) > 0:
            ds = ds.assign_coords({'time': data_dict['time']})
            ds[var_name] = ds[var_name].expand_dims('time') if 'time' not in ds[var_name].dims else ds[var_name]
        
        # Save to file
        filename = f"{DATA_DIR}/{var_name}_{target_date.replace('-', '')}.nc"
        ds.to_netcdf(filename)
        print(f"  Saved NetCDF: {filename}")
        return True
        
    except Exception as e:
        print(f"  ERROR saving NetCDF for {var_name}: {str(e)}")
        return False

def create_color_lookup_table(color_scale, value_range, log_scale=False, size=256):
    """
    Create a color lookup table for visualization
    """
    if log_scale:
        # Create logarithmic spacing for values like chlorophyll
        vmin, vmax = value_range
        if vmin <= 0:
            vmin = 0.001  # Avoid log(0)
        values = np.logspace(np.log10(vmin), np.log10(vmax), size)
    else:
        # Linear spacing
        values = np.linspace(value_range[0], value_range[1], size)
    
    # Normalize values to 0-1 range for color interpolation
    if log_scale:
        norm_values = (np.log(values) - np.log(value_range[0])) / (np.log(value_range[1]) - np.log(value_range[0]))
    else:
        norm_values = (values - value_range[0]) / (value_range[1] - value_range[0])
    
    # Clip to valid range
    norm_values = np.clip(norm_values, 0, 1)
    
    # Create RGB colors by interpolating between color scale points
    colors = []
    for norm_val in norm_values:
        # Find which color segment we're in
        segment_size = 1.0 / (len(color_scale) - 1)
        segment_index = int(norm_val / segment_size)
        segment_index = min(segment_index, len(color_scale) - 2)  # Clamp to valid range
        
        # Interpolate within the segment
        segment_offset = (norm_val - segment_index * segment_size) / segment_size
        
        # Convert hex to RGB
        def hex_to_rgb(hex_color):
            hex_color = hex_color.lstrip('#')
            return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        
        rgb_start = hex_to_rgb(color_scale[segment_index])
        rgb_end = hex_to_rgb(color_scale[segment_index + 1])
        
        # Linear interpolation
        rgb = tuple(
            int(rgb_start[i] + (rgb_end[i] - rgb_start[i]) * segment_offset)
            for i in range(3)
        )
        
        colors.append(f"rgb({rgb[0]},{rgb[1]},{rgb[2]})")
    
    return colors

def save_color_scale_as_json(var_config, output_path):
    """
    Save color scale information as JSON for web use
    """
    color_info = {
        'name': var_config['name'],
        'variable': var_config['api_var'],
        'units': var_config['units'],
        'value_range': var_config['value_range'],
        'color_scale': var_config['color_scale'],
        'log_scale': var_config.get('log_scale', False),
        'description': f"{var_config['name'].capitalize()} concentration ({var_config['units']})"
    }
    
    try:
        with open(output_path, 'w') as f:
            json.dump(color_info, f, indent=2)
        print(f"  Saved color scale: {output_path}")
        return True
    except Exception as e:
        print(f"  ERROR saving color scale for {var_config['name']}: {str(e)}")
        return False

def create_sample_tile_structure():
    """
    Create sample tile directory structure and placeholder files
    In a full implementation, this would generate actual map tiles
    For now, we'll create the directory structure and placeholder metadata
    """
    print("Creating tile directory structure...")
    
    for var_config in VARIABLES:
        var_name = var_config['name']
        tile_dir = os.path.join(TILES_DIR, var_name)
        os.makedirs(tile_dir, exist_ok=True)
        
        # Create a simple metadata file for the tile layer
        metadata = {
            'name': var_config['name'],
            'description': f"{var_config['name'].capitalize()} concentration tiles",
            'format': 'PNG',
            'tile_size': 256,
            'min_zoom': 0,
            'max_zoom': 8,
            'bounds': [
                REGION['min_lon'], 
                REGION['min_lat'], 
                REGION['max_lon'], 
                REGION['max_lat']
            ],
            'color_scale': var_config['color_scale'],
            'units': var_config['units'],
            'value_range': var_config['value_range'],
            'generated': datetime.now().isoformat()
        }
        
        metadata_file = os.path.join(tile_dir, 'metadata.json')
        try:
            with open(metadata_file, 'w') as f:
                json.dump(metadata, f, indent=2)
            print(f"  Created tile metadata: {metadata_file}")
        except Exception as e:
            print(f"  ERROR creating tile metadata for {var_name}: {str(e)}")

def generate_legend_images():
    """
    Generate CSS-based legend definitions for web use
    """
    print("Generating web legend definitions...")
    
    legends_dir = os.path.join(TILES_DIR, 'legends')
    os.makedirs(legends_dir, exist_ok=True)
    
    for var_config in VARIABLES:
        var_name = var_config['name']
        
        # Create CSS snippet for this variable's legend
        css_content = f"""
/* Legend for {var_config['name'].capitalize()} */
.legend-{var_name} {{
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    font-size: 12px;
    color: #2c3e50;
}}

.legend-{var_name} .color-bar {{
    height: 18px;
    border-radius: 4px;
    margin: 8px 0;
    background: linear-gradient(to right, {', '.join(var_config['color_scale'])});
    box-shadow: inset 0 1px 3px rgba(0,0,0,0.1);
}}

.legend-{var_name} .color-bar .labels {{
    position: absolute;
    top: -20px;
    left: 0;
    right: 0;
    font-size: 10px;
    color: #666;
    display: flex;
    justify-content: space-between;
}}

.legend-{var_name} .title {{
    font-weight: bold;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 8px;
}}

.legend-{var_name} .value-range {{
    font-size: 10px;
    color: #7f8c8d;
    margin-top: 4px;
}}
"""
        
        css_file = os.path.join(legends_dir, f'{var_name}.css')
        try:
            with open(css_file, 'w') as f:
                f.write(css_content)
            print(f"  Created legend CSS: {css_file}")
        except Exception as e:
            print(f"  ERROR creating legend CSS for {var_name}: {str(e)}")

def main():
    """
    Main pipeline function
    """
    print("=" * 60)
    print("OCEAN INTELLIGENCE PLATFORM - DATA PIPELINE")
    print("=" * 60)
    print(f"Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Target region: Longitude [{REGION['min_lon']}, {REGION['max_lon']}], Latitude [{REGION['min_lat']}, {REGION['max_lat']}]")
    print()
    
    # Test Copernicus connection first
    print("Testing Copernicus Marine Service connection...")
    try:
        # Simple test request
        test_dataset = copernicusmarine.open_dataset(
            dataset_id="cmems_mod_glo_phy_my_0.083deg_P1D-m",
            variables=["thetao"],
            minimum_longitude=REGION['min_lon'],
            maximum_longitude=REGION['max_lon'],
            minimum_latitude=REGION['min_lat'],
            maximum_latitude=REGION['max_lat'],
            start_datetime="2026-04-20",
            end_datetime="2026-04-20"
        )
        print("✓ Copernicus connection successful")
        print(f"  Dataset: {test_dataset.dataset_id if hasattr(test_dataset, 'dataset_id') else 'Unknown'}")
    except Exception as e:
        print(f"✗ Copernicus connection failed: {str(e)}")
        print("  Please check your internet connection and try again later")
        return False
    
    print()
    
    # Process each variable
    successful_vars = []
    failed_vars = []
    
    # Use yesterday's date to ensure data availability
    target_date = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
    print(f"Processing data for date: {target_date}")
    print()
    
    for var_config in VARIABLES:
        print(f"Processing {var_config['name'].upper()}...")
        
        # Fetch data
        data_dict = fetch_variable_data(var_config, target_date)
        
        if data_dict is not None:
            # Save as NetCDF for archival
            if save_data_as_netcdf(data_dict, var_config['name'], target_date.replace('-', '')):
                # Save color scale info
                color_json_path = os.path.join(DATA_DIR, f"{var_config['name']}_color_scale.json")
                save_color_scale_as_json(var_config, color_json_path)
                
                successful_vars.append(var_config['name'])
                print(f"✓ {var_config['name']} processed successfully")
            else:
                failed_vars.append(var_config['name'])
                print(f"✗ {var_config['name']} failed during NetCDF saving")
        else:
            failed_vars.append(var_config['name'])
            print(f"✗ {var_config['name']} failed during data fetching")
        
        print()
    
    # Create tile directory structure
    create_sample_tile_structure()
    
    # Generate legend definitions for web
    generate_legend_images()
    
    # Summary
    print("=" * 60)
    print("PIPELINE SUMMARY")
    print("=" * 60)
    print(f"Successful variables: {len(successful_vars)}/{len(VARIABLES)}")
    if successful_vars:
        print(f"  ✓ {', '.join(successful_vars)}")
    if failed_vars:
        print(f"  ✗ {', '.join(failed_vars)}")
    
    print()
    print(f"Data saved to: {os.path.abspath(DATA_DIR)}")
    print(f"Tile structure: {os.path.abspath(TILES_DIR)}")
    print()
    
    if len(successful_vars) > 0:
        print("🎉 Pipeline completed successfully!")
        print("Next steps:")
        print("1. The fetched data is available as NetCDF files in the data/ directory")
        print("2. Tile directory structure has been created in web/tiles/")
        print("3. To create actual map tiles, you would need to:")
        print("   - Convert NetCDF to GeoTIFF format")
        print("   - Use gdal2tiles.py or similar to generate XYZ tiles")
        print("   - Or serve the data via a WMS/WTS service like GeoServer")
        print("4. Open ocean_globe.html to view the interactive platform")
    else:
        print("⚠️  Pipeline completed with errors - no data was successfully fetched")
        print("   Please check your Copernicus Marine Service credentials and internet connection")
    
    print("=" * 60)
    
    return len(successful_vars) > 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)