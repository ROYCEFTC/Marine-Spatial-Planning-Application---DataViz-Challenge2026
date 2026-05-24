===========================================================================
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
