#!/usr/bin/env python3
"""
White Ocean Portfolio - QGIS Export Tool
Fixed version - no emoji encoding issues
"""

import json
import csv
from datetime import datetime

# ============================================
# WHITE OCEAN SERVICES DATA
# ============================================

def get_services_data():
    """White Ocean services data with South African coordinates"""
    
    services_data = [
        # MAJOR SHIPPING PORTS
        {"lat": -33.9060, "lon": 18.4237, "name": "Cape Town", "service": "shipping", "value": 92, "zone": "west", "economic_impact": 95,
         "msp_sector": "Transport", "conflict": "High with fisheries", "synergy": "Tourism", "cumulative_impact": 85},
        {"lat": -29.8587, "lon": 31.0268, "name": "Durban", "service": "shipping", "value": 98, "zone": "east", "economic_impact": 98,
         "msp_sector": "Transport", "conflict": "High with tourism", "synergy": "Maritime cluster", "cumulative_impact": 90},
        {"lat": -33.9581, "lon": 25.6420, "name": "Port Elizabeth", "service": "shipping", "value": 75, "zone": "east", "economic_impact": 75,
         "msp_sector": "Transport", "conflict": "Medium", "synergy": "Industrial", "cumulative_impact": 70},
        {"lat": -28.8000, "lon": 32.0830, "name": "Richards Bay", "service": "shipping", "value": 88, "zone": "east", "economic_impact": 85,
         "msp_sector": "Energy", "conflict": "High with environment", "synergy": "Energy corridor", "cumulative_impact": 88},
        {"lat": -33.0167, "lon": 17.9500, "name": "Saldanha Bay", "service": "shipping", "value": 82, "zone": "west", "economic_impact": 80,
         "msp_sector": "Transport", "conflict": "Medium", "synergy": "Iron ore export", "cumulative_impact": 78},
        
        # OFFSHORE WIND ENERGY ZONES
        {"lat": -34.5000, "lon": 18.8000, "name": "Cape Offshore Wind", "service": "wind", "value": 9.2, "zone": "west", "economic_impact": 65,
         "msp_sector": "Renewable", "conflict": "Medium with shipping", "synergy": "Green energy", "cumulative_impact": 60},
        {"lat": -33.5000, "lon": 17.5000, "name": "West Coast Wind", "service": "wind", "value": 9.5, "zone": "west", "economic_impact": 70,
         "msp_sector": "Renewable", "conflict": "High with fisheries", "synergy": "Job creation", "cumulative_impact": 75},
        {"lat": -32.5000, "lon": 29.0000, "name": "Wild Coast Wind", "service": "wind", "value": 8.5, "zone": "east", "economic_impact": 55,
         "msp_sector": "Renewable", "conflict": "Low", "synergy": "Rural development", "cumulative_impact": 50},
        
        # FISHERIES GROUNDS
        {"lat": -34.1500, "lon": 18.5000, "name": "Cape Fisheries", "service": "fisheries", "value": 88, "zone": "west", "economic_impact": 85,
         "msp_sector": "Food", "conflict": "High with wind", "synergy": "Food security", "cumulative_impact": 82},
        {"lat": -34.6500, "lon": 19.4000, "name": "Gansbaai Fisheries", "service": "fisheries", "value": 85, "zone": "west", "economic_impact": 80,
         "msp_sector": "Food", "conflict": "Medium", "synergy": "Local economy", "cumulative_impact": 78},
        {"lat": -33.5000, "lon": 27.5000, "name": "East London Fish", "service": "fisheries", "value": 72, "zone": "east", "economic_impact": 70,
         "msp_sector": "Food", "conflict": "Low", "synergy": "Community", "cumulative_impact": 65},
        
        # AQUACULTURE ZONES
        {"lat": -34.0500, "lon": 23.0500, "name": "Knysna Aquaculture", "service": "aquaculture", "value": 82, "zone": "east", "economic_impact": 72,
         "msp_sector": "Food", "conflict": "Low", "synergy": "Eco-tourism", "cumulative_impact": 70},
        {"lat": -34.1167, "lon": 18.4500, "name": "False Bay Aqua", "service": "aquaculture", "value": 75, "zone": "west", "economic_impact": 68,
         "msp_sector": "Food", "conflict": "Medium", "synergy": "Local jobs", "cumulative_impact": 65},
        
        # MARINE TOURISM
        {"lat": -34.1833, "lon": 18.4333, "name": "Simon's Town", "service": "tourism", "value": 95, "zone": "west", "economic_impact": 92,
         "msp_sector": "Recreation", "conflict": "Medium", "synergy": "Education", "cumulative_impact": 88},
        {"lat": -34.4167, "lon": 19.2500, "name": "Hermanus", "service": "tourism", "value": 96, "zone": "west", "economic_impact": 90,
         "msp_sector": "Recreation", "conflict": "Low", "synergy": "Conservation", "cumulative_impact": 88},
        {"lat": -34.0333, "lon": 23.0500, "name": "Knysna", "service": "tourism", "value": 90, "zone": "east", "economic_impact": 82,
         "msp_sector": "Recreation", "conflict": "Low", "synergy": "Heritage", "cumulative_impact": 85},
    ]
    
    return services_data

# ============================================
# EXPORT FUNCTIONS
# ============================================

def export_to_csv(services_data, filename="white_ocean_services.csv"):
    """Export to CSV format"""
    if not services_data:
        print("No data to export")
        return None
    
    fieldnames = list(services_data[0].keys())
    
    with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(services_data)
    
    print(f"[OK] CSV exported: {filename}")
    return filename

def export_to_qgis_csv(services_data, filename="white_ocean_qgis.csv"):
    """Export to QGIS-friendly CSV with coordinates in separate columns"""
    
    with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
        writer = csv.writer(csvfile)
        # Write header
        writer.writerow(['name', 'service', 'value', 'zone', 'economic_impact', 
                        'msp_sector', 'conflict', 'synergy', 'cumulative_impact', 'latitude', 'longitude'])
        
        for point in services_data:
            writer.writerow([
                point['name'],
                point['service'],
                point['value'],
                point['zone'],
                point['economic_impact'],
                point['msp_sector'],
                point['conflict'],
                point['synergy'],
                point['cumulative_impact'],
                point['lat'],
                point['lon']
            ])
    
    print(f"[OK] QGIS CSV exported: {filename}")
    return filename

def export_to_geojson(services_data, filename="white_ocean_services.geojson"):
    """Export to GeoJSON format (no geopandas needed)"""
    
    features = []
    for point in services_data:
        feature = {
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [point['lon'], point['lat']]
            },
            "properties": {
                "name": point['name'],
                "service": point['service'],
                "value": point['value'],
                "zone": point['zone'],
                "economic_impact": point['economic_impact'],
                "msp_sector": point['msp_sector'],
                "conflict": point['conflict'],
                "synergy": point['synergy'],
                "cumulative_impact": point['cumulative_impact']
            }
        }
        features.append(feature)
    
    geojson = {
        "type": "FeatureCollection",
        "name": "White Ocean Services",
        "crs": {
            "type": "name",
            "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}
        },
        "features": features
    }
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(geojson, f, indent=2, ensure_ascii=False)
    print(f"[OK] GeoJSON exported: {filename}")
    return filename

def create_conflict_analysis(services_data):
    """Create conflict analysis data"""
    from math import radians, sin, cos, sqrt, atan2
    
    conflicts = []
    for i, s1 in enumerate(services_data):
        for s2 in services_data[i+1:]:
            # Calculate distance using haversine formula
            lat1, lon1 = radians(s1['lat']), radians(s1['lon'])
            lat2, lon2 = radians(s2['lat']), radians(s2['lon'])
            
            dlon = lon2 - lon1
            dlat = lat2 - lat1
            a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
            distance = 6371 * 2 * atan2(sqrt(a), sqrt(1-a))
            
            if distance < 50:  # Within 50km
                conflicts.append({
                    "service1": s1['name'],
                    "service2": s2['name'],
                    "type1": s1['service'],
                    "type2": s2['service'],
                    "distance_km": round(distance, 1),
                    "lat1": s1['lat'],
                    "lon1": s1['lon'],
                    "lat2": s2['lat'],
                    "lon2": s2['lon'],
                    "severity": "High" if distance < 20 else "Medium"
                })
    
    # Export conflicts to CSV
    if conflicts:
        conflict_file = "white_ocean_conflicts.csv"
        with open(conflict_file, 'w', newline='', encoding='utf-8-sig') as csvfile:
            fieldnames = ['service1', 'service2', 'type1', 'type2', 'distance_km', 
                         'lat1', 'lon1', 'lat2', 'lon2', 'severity']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(conflicts)
        print(f"[OK] Conflict analysis exported: {conflict_file}")
        print(f"     Found {len(conflicts)} potential conflicts within 50km")
    else:
        print("     No conflicts found within 50km")
    
    return conflict_file if conflicts else None

def create_qgis_readme():
    """Create instructions for loading data in QGIS"""
    
    readme_content = """===========================================================================
QGIS INSTRUCTIONS FOR WHITE OCEAN PORTFOLIO
===========================================================================

Method 1: Load GeoJSON (Recommended - Easiest)
---------------------------------------------------------------------------
1. Open QGIS Desktop
2. Layer > Add Layer > Add Vector Layer
3. Source type: File
4. Format: GeoJSON
5. File name: white_ocean_services.geojson
6. Click Add
7. OR simply drag and drop the file into QGIS


Method 2: Load CSV (Alternative)
---------------------------------------------------------------------------
1. Layer > Add Layer > Add Delimited Text Layer
2. File name: white_ocean_qgis.csv
3. File format: CSV (comma separated values)
4. Check: First record has field names
5. Geometry definition: Point coordinates
6. X field: longitude
7. Y field: latitude
8. Geometry CRS: EPSG:4326 - WGS 84
9. Click Add


Method 3: Load Conflict Analysis Data
---------------------------------------------------------------------------
1. The white_ocean_conflicts.csv file contains identified conflicts
2. Load it as a table (no geometry) via Layer > Add Layer > Add Delimited Text Layer
3. Uncheck geometry definition to load as attribute table


Styling the Data (Categorized by Service Type)
---------------------------------------------------------------------------
1. Right-click the layer > Properties
2. Symbology > Categorized
3. Column: service
4. Click Classify
5. Customize colors:

   Service        | Color        | Hex Code
   ---------------|--------------|-----------
   shipping       | Red          | #ff3333
   wind           | Green        | #44ff44
   fisheries      | Blue         | #3399ff
   aquaculture    | Purple       | #9966ff
   tourism        | Pink         | #ff66cc


Adding Labels
---------------------------------------------------------------------------
1. Layer Properties > Labels
2. Single labels
3. Value: name
4. Font size: 10pt
5. Placement: Offset from point


Buffer Analysis (Conflict Zones)
---------------------------------------------------------------------------
1. Vector > Geoprocessing Tools > Buffer
2. Input layer: your layer
3. Distance: 10 kilometers
4. Segments: 20
5. Run


Exporting Professional Map
---------------------------------------------------------------------------
1. Project > New Print Layout
2. Add Map, Legend, Scale Bar, North Arrow
3. Layout > Export as Image/PDF (300 DPI recommended)

===========================================================================
"""
    
    with open("QGIS_WHITE_OCEAN_README.txt", "w", encoding='utf-8') as f:
        f.write(readme_content)
    print("[OK] QGIS instructions created: QGIS_WHITE_OCEAN_README.txt")

# ============================================
# MAIN EXECUTION
# ============================================

def main():
    print("\n" + "="*60)
    print("WHITE OCEAN - QGIS EXPORT TOOL")
    print("="*60)
    print("   Exporting data for professional spatial analysis")
    print("="*60)
    
    # Load data
    services_data = get_services_data()
    print(f"\n[OK] Loaded {len(services_data)} service locations")
    
    # Create exports
    print("\nExporting files:")
    print("-" * 40)
    
    # Export CSV (basic)
    csv_file = export_to_csv(services_data)
    
    # Export QGIS-friendly CSV
    qgis_csv = export_to_qgis_csv(services_data)
    
    # Export GeoJSON
    geojson_file = export_to_geojson(services_data)
    
    # Create conflict analysis
    conflict_file = create_conflict_analysis(services_data)
    
    # Create instructions
    create_qgis_readme()
    
    print("\n" + "="*60)
    print("EXPORT COMPLETE!")
    print("="*60)
    print("\nFiles created:")
    print(f"   [1] {csv_file}")
    print(f"   [2] {qgis_csv}")
    print(f"   [3] {geojson_file}")
    if conflict_file:
        print(f"   [4] {conflict_file}")
    print(f"   [5] QGIS_WHITE_OCEAN_README.txt")
    
    print("\n" + "="*60)
    print("NEXT STEPS IN QGIS:")
    print("="*60)
    print("\n   1. Open QGIS Desktop")
    print("   2. Drag and drop white_ocean_services.geojson into QGIS")
    print("   3. Or use Layer > Add Layer > Add Vector Layer")
    print("   4. Follow styling instructions in QGIS_WHITE_OCEAN_README.txt")
    
    print("\nPress Enter to exit...")
    input()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")