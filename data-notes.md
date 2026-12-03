# Week 12 Raster Data Notes

## 1. Digital Elevation Model (DEM)

- File: `data/raw/dem.tif`
- Dataset: SRTM DEM
- CRS: EPSG:32631
- Pixel size: 30 m
- Dimensions: 241 columns x 315 rows
- NoData value: -9999
- Valid elevation range: 138.92 m to 302.31 m
- Mean elevation: 228.22 m

## 2. Landsat Imagery

- Data location: `data/raw/landsat/`
- Satellite: Landsat 9
- Product: Landsat Collection 2 Level-2 Surface Reflectance
- Scene ID: `LC09_L2SP_191055_20260115_20260117_02_T1`
- Acquisition date: 15 January 2026
- Processing date: 17 January 2026
- Bands used:
  - Band 4 (Red): `_SR_B4.TIF`
  - Band 5 (Near Infrared): `_SR_B5.TIF`
- Scale factor: 0.0000275
- Offset: -0.2
- Cloud cover: Not recorded in the available local metadata.
- Source: Existing raw data supplied in the project repository.

## 3. Processing Summary

The Landsat 9 surface reflectance bands were converted to float32 and scaled using the USGS scale factor and offset. NDVI was calculated using:

NDVI = (NIR - Red) / (NIR + Red)

The resulting NDVI raster was saved as `data/processed/my_ndvi.tif`.

The calculated NDVI values ranged from 0.0 to 0.905, with a mean of 0.533.

Zonal statistics were calculated for 2,029 settlement polygons in Ibadan North. Valid NDVI statistics were obtained for 1,961 polygons, while 68 polygons had no valid NDVI pixels.

The zonal statistics were exported to `month-03/week-12/my_zonal_stats.csv`.

---

# Week 14 - Integrated Analysis Data Notes

## 1. Ward Boundaries

- **File:** [`data/processed/wards.gpkg`](data/processed/wards.gpkg)
- **Format:** GeoPackage
- **Geometry:** Polygon
- **Feature count:** 12
- **Source CRS:** EPSG:4326
- **Analysis CRS:** EPSG:32631
- **Attributes:** `ward_name`, `lga_name`, `state`

The ward boundaries provided the spatial units for integrating the population, health facility, road proximity and NDVI indicators.

## 2. Road Network

- **File:** [`data/processed/roads.gpkg`](data/processed/roads.gpkg)
- **Format:** GeoPackage
- **Geometry:** LineString
- **Feature count:** 25
- **Source CRS:** EPSG:4326
- **Analysis CRS:** EPSG:32631
- **Attribute:** `highway`

The road network was reprojected to EPSG:32631 and used to calculate the distance from each ward's representative point to the nearest mapped road feature.

## 3. Health Facility Locations

- **File:** [`data/processed/facilities.gpkg`](data/processed/facilities.gpkg)
- **Format:** GeoPackage
- **Geometry:** Point
- **Feature count:** 41
- **Source CRS:** EPSG:4326
- **Analysis CRS:** EPSG:32631
- **Attributes:** `name`, `type`, `latitude`, `longitude`

The facility points were spatially joined to the ward polygons to calculate the number of mapped health facilities within each ward.

## 4. Ward Population Data

- **File:** [`data/raw/ward_population.csv`](data/raw/ward_population.csv)
- **Format:** CSV
- **Records:** 12
- **Attributes:** `ward`, `population_2024`

Population records were joined to ward polygons using ward names. Inconsistent spacing and hyphenation were standardised before matching.

All 12 ward population records were successfully matched to their corresponding polygons.

## 5. NDVI Raster

- **File:** [`data/processed/ndvi.tif`](data/processed/ndvi.tif)
- **Format:** GeoTIFF
- **CRS:** EPSG:32631
- **Pixel size:** 30 m
- **Dimensions:** 241 columns x 315 rows
- **NoData value:** -9999

The raster was used to calculate mean NDVI values within each ward polygon using Rasterio and masked raster extraction.

All 12 wards returned valid mean NDVI values.

## 6. Integrated Analysis Summary

The five input datasets were integrated to produce four indicators for each of the 12 wards.

| Indicator | Source dataset | Processing method |
|---|---|---|
| `population_2024` | Ward population CSV | Attribute join |
| `facility_count` | Health facility points | Point-in-polygon spatial join |
| `nearest_road_m` | Road network | Representative-point nearest-distance calculation |
| `mean_ndvi` | NDVI raster | Zonal mean calculation |

### Coordinate Reference System

The original vector datasets were supplied in EPSG:4326 (WGS 84). They were transformed to:

**EPSG:32631 - WGS 84 / UTM Zone 31N**

This projected coordinate reference system was used for metric distance calculations and compatibility with the NDVI raster.

### Data Quality and Limitations

- All 12 ward population records were matched successfully.
- All 41 mapped health facility points were processed.
- All 12 wards received nearest-road distance values.
- All 12 wards received valid mean NDVI values.
- Five wards recorded zero mapped health facility points within their boundaries.

The facility counts describe the supplied point dataset and do not independently confirm the absence of health services in wards with zero assigned points.

Nearest-road distance represents the distance from a ward representative point, not the average distance of residents to roads or network travel distance.

The analysis is dependent on the completeness, positional accuracy and temporal consistency of the supplied datasets.