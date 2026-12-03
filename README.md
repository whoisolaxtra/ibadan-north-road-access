# Road Accessibility to Settlement Areas in Ibadan North LGA

## Project Overview

This project examines the spatial accessibility of settlement areas to mapped roads in Ibadan North Local Government Area, Oyo State, Nigeria.

The project began with GIS-based road proximity analysis and continues into Python development, reproducible project environments, and spatial data analysis workflows.

## Research Question

Which settlement areas in Ibadan North Local Government Area, Oyo State, are farthest from the nearest mapped road?

## Study Area

Ibadan North Local Government Area, Oyo State, Nigeria.

## Data Sources

- **Ibadan North LGA Boundary:** GRID3 Nigeria Operational LGA Boundaries  
  https://grid3.org/geospatial-data-nigeria

- **Settlement Extents:** GRID3 Nigeria Settlement Extents v4.1  
  https://grid3.org/geospatial-data-nigeria

- **Road Network:** OpenStreetMap data downloaded through Geofabrik  
  https://download.geofabrik.de/africa/nigeria.html

## Analysis

The project examines settlement proximity to the mapped road network using continuous nearest-road distance and a 100 m road-proximity threshold.

The spatial analysis uses:

**EPSG:32631 - WGS 84 / UTM Zone 31N**

Distances are calculated in metres.

### Week 3 - Nearest-Road Distance Analysis

The analysis-ready dataset contains **2,029 settlement features** with a nearest-road distance field.

Observed nearest-mapped-feature distances range from **0 m to approximately 185.05 m**.

- **1,978 settlement blocks** have a distance of 0 m.
- **51 settlement blocks** have a non-zero distance.
- The maximum observed distance is approximately **185.05 m**.

The Week 3 analysis provides a continuous measure of settlement proximity to the mapped road/path network.

**Documentation:** [`docs/03-data-preparation.md`](docs/03-data-preparation.md)

## Week 4 - Spatial Analysis

Week 4 focused on a **100 m road-proximity analysis** to examine the relationship between mapped roads and settlement areas.

### Spatial Operation

A 100 m buffer was created around the mapped OpenStreetMap road network using **EPSG:32631 - WGS 84 / UTM Zone 31N**.

The road dataset was filtered to exclude:

- `path`
- `footway`
- `track`

This left **3,026 mapped road features** for the Week 4 buffer analysis.

The 100 m buffer was dissolved to create a continuous road-proximity zone and then intersected with the settlement areas.

### Week 4 Results

The original settlement dataset contained 2,029 settlement areas.

| Measure | Result |
|---|---:|
| Total settlement areas | 2,029 |
| Settlement areas within/intersecting 100 m | 2,026 |
| Settlement areas outside 100 m | 3 |
| Within 100 m | 99.85% |
| Outside 100 m | 0.15% |

The three settlement areas outside the 100 m road-proximity zone were independently identified using a spatial `disjoint` selection and exported as a separate layer.

### Validation

The 100 m buffer was checked for geometry validity before further analysis.

- **Valid geometries:** 3,026
- **Invalid geometries:** 0
- **Errors:** 0

The settlement result was also independently checked by selecting settlement areas that were disjoint from the dissolved 100 m buffer. This identified the same **3 settlement areas** outside the threshold.

### Interpretation

The analysis identified **2,026 of the 2,029 mapped settlement areas** as intersecting the 100 m road-proximity zone.

Only **3 settlement areas (0.15%)** were identified outside the 100 m threshold.

This result represents proximity to the **mapped OpenStreetMap road dataset** and should not be interpreted as a complete measure of physical road accessibility. The result depends on the completeness, positional accuracy, and classification of the mapped road data.

**Documentation:** [`docs/04-spatial-analysis.md`](docs/04-spatial-analysis.md)

## Analysis-Ready Output

The Week 3 analysis-ready GeoPackage is:

[`data/ibadan_north_analysis_v2.gpkg`](data/ibadan_north_analysis_v2.gpkg)

It contains the settlement features and the calculated nearest-road distance field.

## Week 4 Outputs

The Week 4 spatial analysis outputs are:

- `data/ibadan_north_road_buffer_100m.gpkg`
- `data/ibadan_north_road_buffer_100m_dissolved.gpkg`
- `data/ibadan_north_settlements_within_100m.gpkg`
- `data/ibadan_north_settlements_outside_100m.gpkg`

## Map Output

The final Week 4 map visualising the 100 m road-proximity analysis is available at:

[`maps/week4-road-accessibility-100m.png`](maps/week4-road-accessibility-100m.png)

The map shows the mapped road network, 100 m road-proximity zone, settlement areas and the three settlement areas identified outside the 100 m threshold.

## Month 1 Integration Summary

The complete four-week project story, results, and outputs are summarised in:

[`month-1-summary.md`](month-1-summary.md)

The summary connects the project from:

**Project question → Data acquisition → Data preparation → Spatial analysis → Result**

## Project Status

**Month 1 - Four-week project completed.**

The project progressed from project definition and data acquisition through data preparation, nearest-road distance analysis, threshold-based spatial analysis, validation, and visualisation.

The Week 4 workflow included road filtering, 100 m buffering, geometry validation, buffer dissolution, settlement intersection, and independent validation of settlement areas outside the 100 m threshold.

## Documentation

Detailed Month 1 project documentation is organised by week:

- **Week 1 - Project Brief:** [`docs/01-project-brief.md`](docs/01-project-brief.md)
- **Week 2 - Data Notes:** [`docs/02-data-notes.md`](docs/02-data-notes.md)
- **Week 3 - Data Preparation:** [`docs/03-data-preparation.md`](docs/03-data-preparation.md)
- **Week 4 - Spatial Analysis:** [`docs/04-spatial-analysis.md`](docs/04-spatial-analysis.md)
- **Month 1 - Integration Summary:** [`month-1-summary.md`](month-1-summary.md)

---

# Month 2 - Development Environment and Early Python

## Week 5 - Python Development Environment

Week 5 marked the beginning of the development phase of the project.

A Python development environment was configured using:

- Python 3.14.8
- Visual Studio Code
- `uv`, the Python package and project manager
- The Python extension for Visual Studio Code

The project repository was opened as a trusted workspace in Visual Studio Code.

### Environment Verification

The development environment was verified from the project directory.

```powershell
python --version
```

Output:

```text
Python 3.14.8
```

The following script was also executed:

```powershell
python hello.py
```

Output:

```text
My setup works
```

The `hello.py` script confirmed that Python was installed and executable from the project workspace.

**Week 5 status:** Development environment installed and verified.

**Screenshot:** [`screenshots/week5.png`](screenshots/week5.png)

## Week 6 - Environments and Project Setup with uv

Week 6 focused on creating a reproducible Python project environment, installing a package, and recording the dependencies needed to rebuild the environment.

### Project Environment

The project was initialised using:

```powershell
uv init
```

The environment and project dependencies were synchronised using:

```powershell
uv sync
```

Pandas was installed into the project environment using:

```powershell
uv add pandas
```

This updated the project's dependency configuration and lock file.

### Project Files

The Week 6 project files are:

- **`pyproject.toml`** - describes the project and its declared dependencies.
- **`uv.lock`** - records the resolved versions of the project's dependencies.
- **`check.py`** - imports pandas and prints its installed version.
- **`.venv`** - the local virtual environment used by the project; it is not uploaded to GitHub.

### Verification Script

The `check.py` script contains:

```python
import pandas

print("pandas version:", pandas.__version__)
```

It was executed using:

```powershell
uv run check.py
```

The script completed successfully and printed:

```text
pandas version: 3.0.6
```

The `uv` installation was also verified:

```powershell
uv --version
```

Output:

```text
uv 0.12.23
```

The environment uses Python **3.14.8**.

### Reproducibility

The combination of `pyproject.toml` and `uv.lock` records the project's declared dependencies and their resolved versions. The virtual environment can be rebuilt from the project configuration and lock file rather than uploading the local `.venv` directory.

### Week 6 Deliverables

The following files were added to the same public GitHub repository used for Month 1:

- [`pyproject.toml`](pyproject.toml)
- [`uv.lock`](uv.lock)
- [`check.py`](check.py)
- [`screenshots/week6.png`](screenshots/week6.png)

The screenshot records the VS Code editor and terminal showing the verification commands and the pandas version output.

**Week 6 status:** Pandas installed, verification script executed successfully, and project files uploaded to GitHub.

## Week 7 - Python Data Analysis

Week 7 applies Python fundamentals to a small dataset of settlement wards and their areas. The practical uses variables, data types, loops, conditional statements, list indexing, type conversion, and basic error handling.

### Dataset

The input file, `wards.csv`, contains four wards and their areas in square kilometres.

| Ward | Area (km²) |
|---|---:|
| Agodi | 12.4 |
| Bodija | 8.1 |
| Sabo | 5.7 |
| Mokola | 9.3 |

### Analysis Workflow

The `analyse.py` script:

1. Opens and reads `wards.csv`.
2. Uses `lines[1:]` to skip the CSV header row.
3. Splits each data row into its ward name and area.
4. Converts the area value from text to a floating-point number using `float()`.
5. Classifies each ward as `large` when its area is greater than 9 km², or `small` otherwise.
6. Prints the classification for each ward.

### Results

The script produces the following output:

```text
Agodi is large
Bodija is small
Sabo is small
Mokola is large
```

The classification uses a threshold of **greater than 9 km²**. An area equal to 9 km² would therefore be classified as small.

### Week 7 Deliverables

- [`analyse.py`](analyse.py) - Python analysis script.
- [`wards.csv`](wards.csv) - input dataset.
- [`screenshots/week7.png`](screenshots/week7.png) - screenshot showing the code and successful terminal output.

**Week 7 status:** The script runs successfully and classifies all four wards.

## Week 8 - Python Data Inspection

Week 8 applies Python to the full settlement analysis dataset from the Month 1 road accessibility project. The exercise reads a CSV file, handles missing or invalid numeric values, and calculates descriptive statistics for two attributes.

### Objective

Use Python to inspect the settlement dataset and summarise nearest-road distance and settlement block area.

### Dataset

- **File:** `ibadan_north_analysis.csv`
- **Source:** The analysis-ready settlement dataset prepared for the Ibadan North road accessibility project.
- **Records analysed:** 2,029 settlement features.
- **Method:** Python's `csv.DictReader` reads the CSV using its column headers.

### Attributes Analysed

1. **`distance`** - nearest mapped-feature distance in metres.
2. **`block_area_sqm`** - settlement block area in square metres.

### Analysis Workflow

The `inspect_data.py` script:

1. Reads the dataset using `csv.DictReader`.
2. Converts the selected numeric fields to floating-point values.
3. Skips empty cells and counts empty or invalid numeric values.
4. Returns a summary dictionary for each selected field.
5. Calculates the valid count, missing or invalid count, minimum, maximum and mean for both attributes.
6. Prints both summary dictionaries in the terminal.

### Results

The script processed **2,029 settlement records**.

| Statistic | Nearest-feature distance (m) | Settlement block area (m²) |
|---|---:|---:|
| Valid records | 2,029 | 2,029 |
| Missing or invalid records | 0 | 0 |
| Minimum | 0.00 | 1,040.32 |
| Maximum | 185.05 | 2,999,664.52 |
| Mean | 0.92 | 21,713.63 |

### How to Run

From the repository root, execute:

```powershell
uv run inspect_data.py
```

The script uses Python's standard library for CSV reading and calculating these summary statistics.

### Interpretation

The nearest-feature distance results range from 0 to approximately 185.05 metres, with a mean of approximately 0.92 metres. The settlement block areas vary considerably, from approximately 1,040.32 m² to 2,999,664.52 m².

The distance distribution is strongly concentrated at zero, consistent with the earlier spatial analysis in which most settlement blocks had a calculated distance of zero to the mapped road/path network. A zero distance indicates that the settlement geometry intersects or touches a mapped feature under the distance calculation; it does not establish direct access for every building.

These statistics describe the supplied settlement polygons and their calculated proximity to mapped features. They should not be interpreted as a complete measure of access for every individual building.

### Week 8 Deliverables

- [`inspect_data.py`](inspect_data.py) - Python data inspection script.
- [`ibadan_north_analysis.csv`](ibadan_north_analysis.csv) - input dataset.
- [`screenshots/week8.png`](screenshots/week8.png) - screenshot showing `uv run inspect_data.py` and the complete summary dictionaries for both selected columns.

**Week 8 status:** The script successfully processed 2,029 records and returned summary dictionaries for `distance` and `block_area_sqm`.

## Week 9 - Consolidation and Refactoring

Week 9 focuses on improving the structure of the Week 8 workflow without changing its purpose. The refactored `summary.py` script uses small, reusable functions to read the Month 1 CSV, clean numeric values, calculate statistics, and summarise multiple columns.

### Refactoring Workflow

The script contains four functions:

- **`read_rows(filename)`** - reads the CSV file into a list of dictionaries.
- **`clean_values(rows, column)`** - extracts valid numeric values from a selected column and skips empty or invalid entries.
- **`summarise(values)`** - returns the count, smallest value, largest value and average, including a safe result for an empty list.
- **`summarise_all(filename, columns)`** - applies the other functions to multiple columns and returns their summaries in a dictionary.

The main part of the script calls `summarise_all()` for `distance` and `block_area_sqm`, then prints one summary for each column.

### Verification

The script was run using:

```powershell
uv run summary.py
```

The output was compared with the Week 8 inspection results. Both columns returned **2,029 valid values**, with no missing or invalid numeric values.

| Statistic | `distance` | `block_area_sqm` |
|---|---:|---:|
| Count | 2,029 | 2,029 |
| Smallest | 0.00 | 1,040.32 |
| Largest | 185.05 | 2,999,664.52 |
| Average | 0.92 | 21,713.63 |

The count, smallest value, largest value and average remained consistent with the original Week 8 calculations. This verifies that the refactoring preserved the results while making the code easier to follow and reuse.

### Week 9 Deliverables

- [`summary.py`](summary.py) - refactored Python script and multi-column summary workflow.
- [`screenshots/week9.png`](screenshots/week9.png) - screenshot showing the command and full terminal output.

**Week 9 status:** Refactored script runs successfully and produces summaries for two real columns from the Month 1 dataset.

## Month 2 Reflection

Coming from a geospatial background, I was already comfortable using QGIS to prepare spatial data, perform road-accessibility analysis and interpret maps, but Month 2 challenged me to express some of that analytical work through Python code. Working with my own Ibadan North dataset helped me connect Python concepts such as loops, dictionaries, and functions to a real geospatial problem rather than learning them in isolation.

One important lesson was understanding that functions should return results that other parts of a programme can use, and I am still building confidence in writing and organising Python code independently. My capstone is a first step towards making my geospatial workflows more repeatable and applying programming to larger or more complex spatial datasets.

---

# Month 3 - Geospatial Python and Automation

## Week 10 - GeoPandas: Loaded, Checked, Joined and Mapped

Week 10 introduced GeoPandas as a tool for working with geospatial datasets alongside Python and pandas.

The practical exercises focused on inspecting tabular and spatial data, filtering and sorting records, examining geometry properties, converting coordinates into spatial features, joining attributes and producing maps.

### 1. Guided Practical Exercises

Eight scripts were completed:

| Script | Description |
|---|---|
| `explore_pandas.py` | Inspected tabular data using pandas. |
| `filter_sort.py` | Filtered and sorted ward population records. |
| `explore_layer.py` | Inspected GeoPackage layers, feature counts, geometry types, CRS and spatial bounds. |
| `geom_props.py` | Examined geometry properties, validity and centroids. |
| `csv_to_points.py` | Converted health facility coordinates from CSV into point geometries. |
| `join_population.py` | Joined population attributes to ward polygons and standardised inconsistent ward names. |
| `make_map.py` | Produced a map of ward polygons and health facility locations. |
| `save_outputs.py` | Exported spatial data to GeoPackage and tabular attributes to CSV. |

### 2. Independent Challenges

Four additional scripts were completed:

| Script | Description |
|---|---|
| `my_explore.py` | Inspected the ward polygon dataset. |
| `my_points.py` | Converted health facility records into point features and standardised facility categories. |
| `my_join.py` | Joined population data to ward polygons after cleaning inconsistent ward names. |
| `my_map.py` | Produced a thematic map showing ward population distribution and health facility locations. |

### 3. Key Results

- Inspected a ward polygon dataset containing 12 features.
- Converted 41 health facility records into point geometries.
- Improved the ward population join from 9 of 12 matches to 12 of 12 after standardising ward names.
- Generated map outputs for the guided practical and independent challenge.
- Exported processed spatial datasets to GeoPackage and attribute data to CSV.

### 4. Tools and Technologies

- Python 3.14.8
- GeoPandas
- pandas
- Shapely
- Rasterio
- Matplotlib
- Visual Studio Code
- uv

### 5. Data and Methodological Limitations

The supplied training datasets are used for practical learning. Their population values, facility records and ward geometries should not be treated as official statistics or authoritative administrative data without independent validation.

EPSG:4326 is a geographic coordinate reference system. An appropriate projected CRS should be used for distance and area calculations.

### 6. Week 10 Deliverables

Detailed documentation, scripts and outputs are available in:

[`month-03/week-10/README.md`](month-03/week-10/README.md)

**Week 10 status:** Eight guided practical scripts and four independent challenge scripts completed and executed.

## Week 11 - Coordinate Reference Systems and Spatial Operations

Week 11 focused on understanding coordinate reference systems (CRS), performing spatial operations with GeoPandas, and applying geometry validation techniques to real geospatial datasets.

### 1. Guided Practical Exercises

Eight guided scripts were completed:

- `area_wrong_and_right.py` - compared area calculations in geographic and projected coordinate systems.
- `set_vs_to.py` - demonstrated the difference between assigning a CRS and transforming coordinates.
- `one_point.py` - transformed geographic coordinates into UTM coordinates using PyProj.
- `spatial_ops.py` - performed spatial joins and buffer operations.
- `coverage_gap.py` - identified areas outside facility coverage zones.
- `nearest.py` - calculated distances to the nearest facility.
- `clip_dissolve.py` - applied clipping and dissolve operations.
- `fix_geometry.py` - checked and repaired invalid geometries.

### 2. Independent Challenges

Four additional scripts were developed using the Ibadan North project datasets:

- `my_crs.py` - examined CRS compatibility, reprojected datasets and calculated spatial measurements.
- `my_count.py` - counted road-derived representative points within settlement polygons.
- `my_reach.py` - assessed settlement proximity to the mapped road network using a 100 m threshold.
- `my_validity.py` - checked and validated settlement and road geometries.

### 3. Key Results

- Identified EPSG:32631 (WGS 84 / UTM Zone 31N) as the appropriate projected CRS for metric analysis in Ibadan North.
- Calculated a total settlement area of approximately 44.03 km².
- Identified 619 settlement polygons with zero road-derived representative points.
- Achieved 97.63% settlement representative-point coverage within 100 m of the mapped road network.
- Identified 48 settlement blocks outside the 100 m road-proximity threshold.
- Confirmed that the input settlement and road geometries were valid, with no repairs required.

### 4. Tools and Technologies

- Python 3.14.8
- GeoPandas
- Shapely
- PyProj
- pandas
- Visual Studio Code
- uv

### 5. Methodological Considerations

Metric distance and area calculations were performed using EPSG:32631. The road proximity analysis measures geometric distance to mapped roads and does not represent network-based travel distance or actual travel time.

Road-derived representative points are used for the point-in-polygon exercise and should not be interpreted as independent building or facility observations.

### 6. Week 11 Deliverables

Detailed documentation, scripts and GeoPackage outputs are available in:

[`month-03/week-11/README.md`](month-03/week-11/README.md)

**Week 11 status:** Eight guided exercises and four independent challenges completed, documented and published to GitHub.

## Week 12 - Raster Analysis with Rasterio

Week 12 focused on raster inspection, pixel value extraction, coordinate transformations, NDVI computation, raster visualisation and zonal statistics using Rasterio.

- Used the Landsat 9 Surface Reflectance bands B4 and B5 to calculate NDVI for Ibadan North.
- Generated an NDVI raster and visualisation map.
- Computed zonal NDVI statistics for 2,029 settlement polygons.
- Obtained valid NDVI statistics for 1,961 polygons, while 68 polygons had no valid NDVI pixels.
- Recorded an overall mean of polygon NDVI values of 0.584.

**Week 12 status:** Nine guided scripts and independent raster challenges completed and executed using the project's own DEM, Landsat imagery and settlement data.

**Detailed documentation:** [`month-03/week-12/README.md`](month-03/week-12/README.md)

**Raster data notes:** [`data-notes.md`](data-notes.md)

## Week 13 - File Paths, Batch Processing and Error Handling

Week 13 focused on managing file paths, automating repetitive geospatial data processing tasks, and handling errors during batch operations using Python. The practical exercises applied `pathlib`, functions, loops, exception handling, logging and pandas to real project datasets.

### 1. Guided Practical Exercises

Two scripts were completed:

| Script | Description |
|---|---|
| `paths_demo.py` | Demonstrated file and folder management using `pathlib`, including checking directory existence, listing CSV files in a sorted order, inspecting file names and extensions, and creating output directories. |
| `batch_convert.py` | Automated the conversion of multiple LGA facility CSV files into point GeoPackages, including coordinate validation, CRS transformation, output management, error handling and processing summaries. |

### CSV-to-Point Conversion

The batch conversion script processed facility records from `data/raw/lga_facilities/`.

The source CSV files contained inconsistent coordinate column names. Five files used `latitude` and `longitude`, while the Egbeda dataset used `lat` and `lon`. The script was updated to standardise these column names before creating point geometries.

The processing workflow included:

- Reading CSV files using pandas.
- Standardising inconsistent column names.
- Validating coordinate fields.
- Converting coordinate values to numeric data types.
- Creating point geometries using GeoPandas.
- Assigning the source CRS, EPSG:4326.
- Reprojecting the point datasets to EPSG:32631.
- Exporting the results to GeoPackage.
- Skipping existing outputs unless overwrite is enabled.
- Recording processing outcomes in a CSV summary and log file.

### Guided Processing Results

Six LGA facility datasets were successfully converted:

| Dataset | Features |
|---|---:|
| Akinyele | 29 |
| Egbeda | 15 |
| Ibadan North | 28 |
| Ibadan North-East | 21 |
| Ibadan South-West | 17 |
| Ido | 10 |
| **Total** | **120** |

The Egbeda dataset initially failed because its coordinate fields used different column names. After correcting the field mapping, the dataset was successfully processed. The batch workflow also demonstrated that an individual file error did not prevent the remaining files from being processed.

### 2. Independent Challenge

An additional script, `my_batch.py`, was developed to batch-reproject existing GeoPackage datasets in the project workspace.

The script reads GeoPackages from `data/processed/` and saves reprojected copies in `data/processed/reprojected/`, preserving the original datasets.

The independent workflow implemented:

- Automatic discovery and sorted processing of GeoPackage files.
- CRS validation before reprojection.
- Reprojection from EPSG:4326 to EPSG:32631.
- Output management and skipping existing files.
- Validation of saved GeoPackage outputs.
- Exception handling to allow processing to continue after individual failures.
- Logging and CSV processing summaries.
- A deliberate missing-CRS test to verify the validation function.

### Independent Challenge Results

Five GeoPackages were successfully reprojected:

| Dataset | Features | Source CRS | Output CRS |
|---|---:|---|---|
| facilities.gpkg | 41 | EPSG:4326 | EPSG:32631 |
| my_facilities.gpkg | 41 | EPSG:4326 | EPSG:32631 |
| roads.gpkg | 25 | EPSG:4326 | EPSG:32631 |
| wards.gpkg | 12 | EPSG:4326 | EPSG:32631 |
| week10_outputs.gpkg | 12 | EPSG:4326 | EPSG:32631 |
| **Total** | **131** | | |

All five output GeoPackages were reopened and independently checked. Their feature counts were preserved, and each output was confirmed to have EPSG:32631.

The deliberate missing-CRS test also generated the expected warning:

```text
Deliberate failure test: Missing CRS: deliberate_test_dataset
```

This confirmed that the validation function correctly identifies spatial datasets without an assigned CRS.

### 3. Key Learning Outcomes

- Used `pathlib` to manage file and directory paths.
- Applied sorted file discovery for predictable batch processing.
- Developed reusable functions for geospatial data processing.
- Used exception handling to prevent one failed file from terminating an entire batch.
- Applied logging to record processing events and errors.
- Used pandas to generate structured processing summaries.
- Applied GeoPandas for coordinate transformation and GeoPackage export.
- Implemented output validation and safeguards against unnecessary overwriting.

### 4. Tools and Technologies

- Python
- GeoPandas
- pandas
- pathlib
- logging
- Visual Studio Code
- uv
- GeoPackage

### 5. CRS and Methodological Considerations

The input point and GeoPackage datasets used EPSG:4326 (WGS 84), a geographic coordinate reference system.

EPSG:32631 (WGS 84 / UTM Zone 31N) was selected as the projected CRS for the Ibadan North project area. This provides coordinates in metres and is suitable for metric spatial operations within the study area.

The scripts preserve the original datasets by writing processed outputs to separate directories. The saved GeoPackages were reopened to verify their CRS and feature counts.

### 6. Week 13 Deliverables

**Guided Scripts**

- [`paths_demo.py`](month-03/week-13/paths_demo.py) - file path and directory management.
- [`batch_convert.py`](month-03/week-13/batch_convert.py) - batch conversion of CSV facility records to point GeoPackages.
- [`batch_summary.csv`](month-03/week-13/batch_summary.csv) - guided batch processing summary.
- [`batch_run.log`](month-03/week-13/batch_run.log) - guided batch processing log.

**Independent Challenge**

- [`my_batch.py`](month-03/week-13/my_batch.py) - independent GeoPackage batch reprojection workflow.
- [`my_batch_summary.csv`](month-03/week-13/my_batch_summary.csv) - independent processing summary.
- [`my_batch_run.log`](month-03/week-13/my_batch_run.log) - independent processing log.

The generated spatial outputs are stored under:

- `data/processed/lga_points/`
- `data/processed/reprojected/`

**Week 13 status:** Both guided scripts and the independent batch-reprojection challenge were executed successfully. The five independent GeoPackage outputs were independently verified, and the deliberate missing-CRS test was recorded in the processing log.

## Week 14 - Integrated Geospatial Analysis Pipeline

Week 14 brought together the geospatial Python skills developed throughout Month 3 into a structured and reproducible analysis pipeline.

The workflow integrated five datasets for the 12 wards of Ibadan North LGA:

- Ward boundaries
- Road network
- Health facility locations
- Ward population records
- NDVI raster

### 1. Pipeline Structure

The workflow was organised into five processing stages:

1. Load input datasets.
2. Prepare and validate spatial data.
3. Perform spatial analysis.
4. Integrate the indicators.
5. Generate final outputs.

The pipeline uses two main modules:

- [`pipeline.py`](month-03/week-14/pipeline.py) - manages the complete processing workflow.
- [`ward_tools.py`](month-03/week-14/ward_tools.py) - contains reusable geospatial processing functions.

A separate [`test_ward_tools.py`](month-03/week-14/test_ward_tools.py) script was also developed to test the toolbox functions.

### 2. Indicators Calculated

Four indicators were calculated for each ward:

| Indicator | Description | Method |
|---|---|---|
| `population_2024` | Ward population | Attribute join |
| `facility_count` | Number of mapped health facilities within each ward | Spatial join |
| `nearest_road_m` | Distance from a ward representative point to the nearest mapped road | Nearest-distance calculation |
| `mean_ndvi` | Mean valid NDVI value within each ward | Raster zonal statistics |

All vector datasets were transformed to **EPSG:32631 - WGS 84 / UTM Zone 31N** for metric spatial analysis. The NDVI raster was already in this CRS.

### 3. Key Results

The pipeline successfully processed all 12 wards.

- All 12 population records were matched to the ward polygons.
- All 41 mapped health facility points were processed.
- Nearest-road distances were calculated for all 12 wards.
- Mean NDVI values were calculated for all 12 wards.
- No missing values were recorded in the four final indicators.

Sabo recorded the greatest representative-point distance to the nearest mapped road at approximately **1,615.34 m**, while Agbowo recorded the shortest at approximately **139.81 m**.

Oke-Are recorded the highest mean NDVI value of approximately **0.7952**, while Ashi recorded the lowest at approximately **0.3094**.

Five wards had zero mapped health facility points assigned through the spatial join. This reflects the supplied facility dataset and point-in-polygon method, rather than proving that those wards have no health services.

### 4. Final Outputs

The pipeline generated the following outputs:

- [GeoPackage - Ward indicators](month-03/week-14/outputs/ibadan_north_indicators.gpkg)
- [CSV - Ward indicators](month-03/week-14/outputs/ibadan_north_indicators.csv)
- [Thematic map - Mean NDVI by ward](month-03/week-14/outputs/ibadan_north_indicators.png)
- [Pipeline processing log](month-03/week-14/outputs/pipeline.log)

### 5. Reproducibility

The complete workflow can be executed from the repository root using:

```powershell
uv run month-03/week-14/pipeline.py
```

The pipeline successfully regenerated all four outputs during a reproducibility test.

**Detailed documentation:** [Week 14 README](month-03/week-14/README.md)

**Data documentation:** [Week 14 data notes](data-notes.md)

**Week 14 status:** The integrated geospatial analysis pipeline executed successfully, generated the required outputs and passed independent output validation checks.

## Month 3 Reflection

Month 3 marked a transition from basic Python data inspection to more structured geospatial programming and automation.

The exercises progressed through vector data processing, coordinate reference systems, spatial operations, raster analysis, batch processing and error handling. Working with the Ibadan North datasets helped connect Python programming concepts with practical GIS applications.

The final Week 14 pipeline brought these skills together by integrating vector, tabular and raster datasets into one reproducible workflow.

An important lesson from the month is that geospatial automation requires more than producing a successful script. Proper CRS management, data validation, meaningful logging, reproducibility and clear documentation are equally important.

Month 3: Completed (Weeks 10-14). Progressed from individual geospatial Python exercises to an integrated geospatial analysis pipeline.
---

## Repository Structure

The repository contains the Month 1 spatial analysis documentation and outputs, Month 2 Python development files, and Month 3 geospatial Python workflows covering GeoPandas, coordinate reference systems, spatial operations, raster analysis, file management and batch processing.

```text
ibadan-north-road-access/
│
├── data/
│   ├── raw/
│   │   ├── health_facilities.csv
│   │   ├── ward_population.csv
│   │   ├── dem.tif                         # Local only, not committed
│   │   └── landsat/
│   │       ├── LC09_L2SP_191055_20260115_20260117_02_T1_SR_B4.TIF
│   │       │                                # Local only, not committed
│   │       └── LC09_L2SP_191055_20260115_20260117_02_T1_SR_B5.TIF
│   │                                        # Local only, not committed
│   │
│   └── processed/
│       ├── wards.gpkg
│       ├── roads.gpkg
│       ├── facilities.gpkg
│       ├── my_facilities.gpkg
│       ├── week10_outputs.gpkg
│       ├── lga_points/
│       │   └── [six converted LGA facility GeoPackages]
│       └── reprojected/
│           └── [five reprojected GeoPackages]
│
├── docs/
│   ├── 01-project-brief.md
│   ├── 02-data-notes.md
│   ├── 03-data-preparation.md
│   └── 04-spatial-analysis.md
│
├── maps/
│   └── week4-road-accessibility-100m.png
│
├── month-03/
│   ├── README.md
│   ├── week-10/
│   │   ├── README.md
│   │   ├── explore_pandas.py
│   │   ├── filter_sort.py
│   │   ├── explore_layer.py
│   │   ├── geom_props.py
│   │   ├── csv_to_points.py
│   │   ├── join_population.py
│   │   ├── make_map.py
│   │   ├── save_outputs.py
│   │   ├── my_explore.py
│   │   ├── my_points.py
│   │   ├── my_join.py
│   │   ├── my_map.py
│   │   ├── facilities_map.png
│   │   ├── my_map.png
│   │   └── wards_table.csv
│   │
│   ├── week-11/
│   │   ├── README.md
│   │   ├── area_wrong_and_right.py
│   │   ├── clip_dissolve.py
│   │   ├── coverage_gap.py
│   │   ├── fix_geometry.py
│   │   ├── my_count.py
│   │   ├── my_crs.py
│   │   ├── my_reach.py
│   │   ├── my_validity.py
│   │   ├── nearest.py
│   │   ├── one_point.py
│   │   ├── set_vs_to.py
│   │   ├── spatial_ops.py
│   │   └── outputs/
│   │       ├── my_count_results.gpkg
│   │       ├── my_crs_results.gpkg
│   │       ├── my_reach_results.gpkg
│   │       ├── my_valid_roads.gpkg
│   │       ├── my_valid_settlements.gpkg
│   │       └── wards_fixed.gpkg
│   │
│   ├── week-12/
│   │   ├── README.md
│   │   ├── inspect_raster.py
│   │   ├── read_values.py
│   │   ├── pixel_coords.py
│   │   ├── sample_points.py
│   │   ├── ndvi.py
│   │   ├── plot_raster.py
│   │   ├── clip_raster.py
│   │   ├── zonal_stats.py
│   │   ├── reproject_raster.py
│   │   ├── my_inspect.py
│   │   ├── my_index.py
│   │   ├── my_zonal.py
│   │   ├── my_map.py
│   │   ├── my_map.png
│   │   ├── ndvi_map.png
│   │   └── my_zonal_stats.csv
│   │
│   ├── week-13/
│   │   ├── README.md
│   │   ├── paths_demo.py
│   │   ├── batch_convert.py
│   │   ├── my_batch.py
│   │   ├── batch_run.log
│   │   ├── batch_summary.csv
│   │   ├── my_batch_run.log
│   │   └── my_batch_summary.csv
│   │
│   └── week-14/
│       ├── README.md
│       ├── pipeline.py
│       ├── ward_tools.py
│       ├── test_ward_tools.py
│       └── outputs/
│           ├── ibadan_north_indicators.gpkg
│           ├── ibadan_north_indicators.csv
│           ├── ibadan_north_indicators.png
│           └── pipeline.log
│
├── screenshots/
│   ├── week5.png
│   ├── week6.png
│   ├── week7.png
│   ├── week8.png
│   └── week9.png
│
├── README.md
├── data-notes.md
├── analyse.py
├── check.py
├── hello.py
├── ibadan_north_analysis.csv
├── inspect_data.py
├── month-1-summary.md
├── pyproject.toml
├── summary.py
├── uv.lock
└── wards.csv
```

The `.venv` directory is maintained locally and is not included in the GitHub repository.