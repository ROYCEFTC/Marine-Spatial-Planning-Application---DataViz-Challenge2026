#!/usr/bin/env python3
"""
Export project data to QGIS format for professional analysis
Creates GeoPackage, Shapefile, and CSV formats
"""

import json
import pandas as pd
import geopandas as gpd
from shapely.geometry import Point
import os

def export_services_to_qgis():
    """Export White Ocean services data to QGIS"""
    
    # Your service data (copy from white_ocean.py)
    services_data = [
        {"lat": -33.9060, "lon": 18.4237, "name": "Cape Town", "service": "shipping", "economic_impact": 95},
        {"lat": -29.8587, "lon": 31.0268, "name": "Durban", "service": "shipping", "economic_impact": 98},
        {"lat": -33.9581, "lon": 25.6420, "name": "Port Elizabeth", "service": "shipping", "economic_impact": 75},
        {"lat": -28.8000, "lon": 32.0830, "name": "Richards Bay", "service": "shipping", "economic_impact": 85},
        {"lat": -34.1500, "lon": 18.5000, "name": "Cape Fisheries", "service": "fisheries", "economic_impact": 85},
        {"lat": -34.4167, "lon": 19.2500, "name": "Hermanus", "service": "tourism", "economic_impact": 90},
        {"lat": -34.5000, "lon": 18.8000, "name": "Cape Offshore Wind", "service": "wind", "economic_impact": 65},
    ]
    
    # Convert to DataFrame
    df = pd.DataFrame(services_data)
    
    # Export to CSV
    csv_file = "south_africa_services.csv"
    df.to_csv(csv_file, index=False)
    print(f"✅ CSV exported: {csv_file}")
    
    # Create GeoDataFrame for QGIS
    geometry = [Point(xy) for xy in zip(df['lon'], df['lat'])]
    gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")
    
    # Export to GeoPackage (QGIS native format)
    gpkg_file = "south_africa_services.gpkg"
    gdf.to_file(gpkg_file, layer='ocean_services', driver='GPKG')
    print(f"✅ GeoPackage exported: {gpkg_file}")
    
    # Export to Shapefile
    shp_file = "south_africa_services.shp"
    gdf.to_file(shp_file)
    print(f"✅ Shapefile exported: {shp_file}")
    
    # Create conflict analysis data
    print("\n📊 Creating Conflict Analysis Data...")
    conflicts = [
        {"location": "Cape Town", "conflict_type": "Shipping vs Fisheries", "severity": "High", "distance_km": 8},
        {"location": "West Coast", "conflict_type": "Wind vs Fisheries", "severity": "High", "distance_km": 12},
        {"location": "Durban", "conflict_type": "Shipping vs Tourism", "severity": "Medium", "distance_km": 5},
    ]
    
    conflict_df = pd.DataFrame(conflicts)
    conflict_file = "msp_conflicts.csv"
    conflict_df.to_csv(conflict_file, index=False)
    print(f"✅ Conflict data exported: {conflict_file}")
    
    return gpkg_file, csv_file

def create_qgis_project_file():
    """Create a QGIS project file (.qgz) with predefined layers"""
    
    qgz_content = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis projectname="South Africa MSP Analysis" version="3.34.0">
  <title>South Africa Marine Spatial Planning</title>
  <layers>
    <layer id="services" src="south_africa_services.gpkg|layername=ocean_services"/>
  </layers>
  <layer-styles>
    <style layer="services">
      <symbols>
        <symbol type="marker" name="shipping">
          <layer class="SimpleMarker" pass="0">
            <prop k="color" v="255,51,51,255"/>
            <prop k="size" v="8"/>
            <prop k="name" v="circle"/>
          </layer>
        </symbol>
        <symbol type="marker" name="fisheries">
          <layer class="SimpleMarker" pass="0">
            <prop k="color" v="51,153,255,255"/>
            <prop k="size" v="6"/>
          </layer>
        </symbol>
      </symbols>
    </style>
  </layer-styles>
</qgis>"""
    
    with open("south_africa_msp.qgz", "w") as f:
        f.write(qgz_content)
    print("✅ QGIS Project file created: south_africa_msp.qgz")

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🗺️ EXPORTING TO QGIS FORMAT")
    print("="*60)
    
    # Install required packages if missing
    try:
        import geopandas
        import shapely
    except ImportError:
        print("📦 Installing required packages...")
        import subprocess
        subprocess.run(["pip", "install", "geopandas", "shapely"])
    
    gpkg_file, csv_file = export_services_to_qgis()
    create_qgis_project_file()
    
    print("\n" + "="*60)
    print("✅ EXPORT COMPLETE!")
    print("="*60)
    print(f"\n📁 Files created:")
    print(f"   • {gpkg_file} - Open in QGIS")
    print(f"   • {csv_file} - Excel/CSV format")
    print(f"   • south_africa_services.shp - Shapefile")
    print(f"   • msp_conflicts.csv - Conflict analysis")
    print(f"   • south_africa_msp.qgz - QGIS project")
    print("\n🎯 Next: Open QGIS and load these files!")