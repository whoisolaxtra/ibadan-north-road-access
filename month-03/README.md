# Week 14 - Integrated Geospatial Analysis Pipeline

## 1. Overview

Week 14 brings together the geospatial Python skills developed throughout Month 3 into a single, reproducible analysis workflow.

The task was to develop a Python pipeline that integrates vector and raster datasets, calculates multiple indicators for ward polygons, validates the results and generates final spatial and tabular outputs.

The analysis focuses on the relationship between population, mapped health facilities, road proximity and vegetation conditions across the 12 wards of Ibadan North Local Government Area, Oyo State, Nigeria.

## 2. Objectives

The workflow was designed to:

- Load and inspect the required vector, tabular and raster datasets.
- Harmonise vector datasets into a common projected coordinate reference system.
- Validate ward polygon geometries.
- Calculate four indicators for each ward.
- Integrate the results into a single GeoDataFrame.
- Export the final results to GeoPackage and CSV.
- Generate a thematic map and maintain a processing log.

## 3. Input Datasets

| Dataset | Input file | Geometry / Format |
|---|---|---|
| Ward boundaries | [`wards.gpkg`](../../data/processed/wards.gpkg) | Polygon |
| Road network | [`roads.gpkg`](../../data/processed/roads.gpkg) | LineString |
| Health facilities | [`facilities.gpkg`](../../data/processed/facilities.gpkg) | Point |
| Ward population | [`ward_population.csv`](../../data/raw/ward_population.csv) | CSV |
| NDVI raster | [`ndvi.tif`](../../data/processed/ndvi.tif) | GeoTIFF |

The vector datasets contain 12 wards, 25 road features and 41 health facility points. The population table contains 12 ward records.

## 4. Coordinate Reference System

The analysis uses:

**EPSG:32631 - WGS 84 / UTM Zone 31N**

The original vector datasets use EPSG:4326, while the NDVI raster is already in EPSG:32631.

The vector layers were reprojected to EPSG:32631 before metric distance calculations and raster-based zonal analysis. This projected CRS provides coordinates in metres and is suitable for the study area.

## 5. Pipeline Structure

The workflow is implemented through two Python modules:

- [`pipeline.py`](pipeline.py) - controls the complete processing sequence.
- [`ward_tools.py`](ward_tools.py) - contains reusable functions for loading, transforming, validating and analysing spatial datasets.

The pipeline is organised into five stages.

### Stage 1 - Load Inputs

Loads the ward boundaries, road network, health facility points and population records.

### Stage 2 - Prepare and Validate Data

Reprojects the vector datasets to EPSG:32631 and checks ward polygon geometries for invalid or empty features.

### Stage 3 - Spatial Analysis

Calculates:

- Health facility counts within each ward using a spatial join.
- Nearest-road distance from a representative point inside each ward to the mapped road network.

### Stage 4 - Integrate Indicators

Joins ward population records to the ward polygons after standardising inconsistent ward names and calculates mean NDVI within each ward polygon using Rasterio.

### Stage 5 - Generate Outputs

Exports the integrated results to GeoPackage and CSV and generates a thematic map of mean NDVI by ward.

## 6. Indicators

Four indicators were calculated for each ward.

| Indicator | Description | Method |
|---|---|---|
| `population_2024` | Ward population for 2024 | Attribute join |
| `facility_count` | Number of mapped health facility points within the ward | Spatial join |
| `nearest_road_m` | Distance in metres from a ward representative point to the nearest mapped road | Nearest-distance calculation |
| `mean_ndvi` | Mean valid NDVI pixel value within the ward | Raster zonal statistics |

The population join used standardised ward names to resolve differences in spacing and hyphenation. All 12 ward records were successfully matched.

## 7. Results

The pipeline successfully processed all 12 wards.

Key results include:

- 12 of 12 ward population records matched.
- All 41 mapped health facility points were included in the facility-count analysis.
- Nearest-road distances were calculated for all 12 wards.
- Mean NDVI values were calculated for all 12 wards.
- No missing values were recorded in the four final indicators.

### Selected Findings

| Ward | Population | Facilities | Nearest road (m) | Mean NDVI |
|---|---:|---:|---:|---:|
| Agodi | 31,200 | 5 | 1,002.18 | 0.3972 |
| Bodija | 45,500 | 7 | 845.61 | 0.6196 |
| Sabo | 28,800 | 9 | 1,615.34 | 0.3713 |
| Mokola | 39,100 | 5 | 337.87 | 0.4565 |
| Oke-Aremo | 22,400 | 8 | 234.48 | 0.6599 |
| Agbowo | 52,300 | 0 | 139.81 | 0.2795 |

Sabo recorded the greatest representative-point distance to the mapped road network, approximately 1,615.34 m. Agbowo recorded the shortest distance, approximately 139.81 m.

Oke-Are recorded the highest mean NDVI value, approximately 0.7952, while Ashi recorded the lowest, approximately 0.3094.

Five wards had zero mapped health facility points assigned through the point-in-polygon operation. This describes the supplied facility dataset and spatial assignment method. It does not establish that these wards have no health services.

## 8. Validation and Logging

The workflow includes geometry validation and processing logs.

The final outputs were independently checked to confirm:

- The GeoPackage contains 12 polygon features.
- The CSV contains 12 records.
- The GeoPackage uses EPSG:32631.
- All four indicators have zero missing values.
- The pipeline successfully regenerates its outputs when executed again.

The pipeline log records the processing stages and their outcomes.

## 9. Methodological Limitations

The indicators describe the supplied datasets and should be interpreted within their limitations.

1. **Population:** The population figures are ward-level attributes for 2024. They do not represent a building-level or household-level population distribution.

2. **Health facilities:** Facility counts depend on the completeness and positional accuracy of the supplied point dataset. Points are assigned using a point-in-polygon spatial join.

3. **Road proximity:** The distance is measured from a representative point within each ward to the nearest mapped road. It is not the average distance of residents to roads, nor does it represent network travel distance or travel time.

4. **NDVI:** Mean NDVI represents the average of valid raster pixels within each ward. It is an indicator of vegetation conditions and does not independently establish vegetation quality or land-use suitability.

5. **Spatial accuracy:** The outputs depend on the accuracy, completeness and temporal consistency of the input datasets.

## 10. How to Run the Pipeline

From the repository root, execute:

```powershell
uv run month-03/week-14/pipeline.py
```

The pipeline runs all five stages and generates the final outputs.

## 11. Outputs

Generated files are saved in the [`outputs/`](outputs/) directory.

| Output | Description |
|---|---|
| [ibadan_north_indicators.gpkg](outputs/ibadan_north_indicators.gpkg) | Final ward polygons with all four indicators |
| [ibadan_north_indicators.csv](outputs/ibadan_north_indicators.csv) | Tabular version of the ward indicators |
| [ibadan_north_indicators.png](outputs/ibadan_north_indicators.png) | Thematic map showing mean NDVI by ward, with legend |
| [pipeline.log](outputs/pipeline.log) | Processing log for the complete workflow |

## 12. Python Modules and Testing

### Pipeline

[`pipeline.py`](pipeline.py) contains the main pipeline configuration, logging setup, five processing stages and the main execution function.

### Reusable Toolbox

[`ward_tools.py`](ward_tools.py) contains reusable functions for:

- Loading vector datasets.
- Loading population records.
- Reprojecting spatial layers.
- Validating polygon geometries.
- Joining population attributes.
- Counting health facility points.
- Calculating nearest-road distances.
- Calculating mean NDVI.

### Testing

[`test_ward_tools.py`](test_ward_tools.py) provides a separate test workflow for checking the reusable spatial analysis functions.

## 13. Week 14 Deliverables

- [pipeline.py](pipeline.py)
- [ward_tools.py](ward_tools.py)
- [test_ward_tools.py](test_ward_tools.py)
- [GeoPackage output](outputs/ibadan_north_indicators.gpkg)
- [CSV output](outputs/ibadan_north_indicators.csv)
- [Map output](outputs/ibadan_north_indicators.png)
- [Pipeline log](outputs/pipeline.log)

**Week 14 status:** The integrated geospatial analysis pipeline executed successfully, generated all required outputs and passed the output validation checks.