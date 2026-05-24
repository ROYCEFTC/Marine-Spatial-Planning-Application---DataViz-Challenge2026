# ocean-claw Skill

## Purpose
Autonomous daily ocean data processing for OICASA South Africa using Copernicus Marine Service + QGIS 3.40.14 LTR.

## Trigger Phrases
- "Run daily ocean pipeline"
- "Update ocean maps"
- "Fetch latest Copernicus data"
- "Generate HAB risk map"

## Dependencies
- Python: copernicusmarine, xarray, netCDF4, folium, numpy
- QGIS 3.40.14 LTR at `C:\Program Files\QGIS 3.40.14`
- `qgis_process-qgis-ltr.bat` at `C:\Program Files\QGIS 3.40.14\bin\`

## Processing Pipeline

### Step 1: Fetch Data (06:00 UTC)
- Wind: `cmems_obs-wind_glo_phy_nrt_l4_0.125deg_PT1H`
- SST: `cmems_mod_glo_phy_anfc_0.083deg_PT1H-m`
- Nutrients: `cmems_mod_glo_bgc_my_0.25deg_P1D-m`
- Saved as NetCDF with datestamps

### Step 2: Convert & Style (07:00 UTC)
- Convert NetCDF → GeoPackage via GDAL/QGIS
- Apply QML symbology templates: wind arrows, nutrient graduated, SST thermal
- Export as PNG/GeoJSON to `outputs/`

### Step 3: HAB Risk Analysis (07:30 UTC)
- Combine nitrate > 10 umol/L + SST 15-20°C → risk surface 0-100
- Alert if any coastal cell exceeds 80%

### Step 4: Web Update (08:00 UTC)
- Inject new data layers into `green_ocean_complete.html` etc.
- Update copernicus_data_summary.json
- Timestamp all outputs

## Error Handling
- Missing NetCDF variable → log warning, use previous day's cached data
- qgis_process timeout → retry with reduced resolution
- Copernicus API failure → fallback to simulated climatology
- Log all operations to `ocean-claw/logs/pipeline.log`

## Optimization History
- 2026-05-21: Initial pipeline created. qgis_process takes 60-180s to initialize; batch calls into single command where possible.
