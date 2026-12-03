
"""
Ibadan North Monthly Analysis Pipeline - Week 14.

Run from the repository root:
    uv run month-03/week-14/pipeline.py

The pipeline produces:
- An analysis-ready GeoPackage
- A CSV indicator table
- A thematic NDVI map with legend
- A processing log
"""

import logging
from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd

from ward_tools import (
    load_vector,
    load_population,
    reproject_layer,
    validate_polygons,
    join_population,
    count_facilities,
    nearest_road_distance,
    calculate_mean_ndvi,
)


# ============================================================
# SETTINGS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

WARD_FILE = PROJECT_ROOT / "data/processed/wards.gpkg"
ROAD_FILE = PROJECT_ROOT / "data/processed/roads.gpkg"
FACILITY_FILE = PROJECT_ROOT / "data/processed/facilities.gpkg"
POPULATION_FILE = PROJECT_ROOT / "data/raw/ward_population.csv"
NDVI_FILE = PROJECT_ROOT / "data/processed/ndvi.tif"

OUTPUT_FOLDER = Path(__file__).resolve().parent / "outputs"

OUTPUT_GPKG = OUTPUT_FOLDER / "ibadan_north_indicators.gpkg"
OUTPUT_CSV = OUTPUT_FOLDER / "ibadan_north_indicators.csv"
OUTPUT_MAP = OUTPUT_FOLDER / "ibadan_north_indicators.png"
LOG_FILE = OUTPUT_FOLDER / "pipeline.log"

TARGET_CRS = "EPSG:32631"


# ============================================================
# LOGGING
# ============================================================

def configure_logging():
    """Configure console and file logging for the pipeline."""

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, mode="w", encoding="utf-8"),
            logging.StreamHandler()
        ],
        force=True
    )


# ============================================================
# STAGE 1 - INPUT LOADING
# ============================================================

def stage_one_load_inputs():
    """Load ward polygons, roads, facilities and population data."""

    logging.info("STAGE 1: Loading input datasets")

    wards = load_vector(WARD_FILE)
    roads = load_vector(ROAD_FILE)
    facilities = load_vector(FACILITY_FILE)
    population = load_population(POPULATION_FILE)

    logging.info(
        "Input counts: %d wards, %d roads, %d facilities, %d population records",
        len(wards),
        len(roads),
        len(facilities),
        len(population)
    )

    return wards, roads, facilities, population


# ============================================================
# STAGE 2 - VALIDATION AND CRS HARMONISATION
# ============================================================

def stage_two_prepare_data(wards, roads, facilities):
    """Validate ward polygons and transform vectors to the working CRS."""

    logging.info("STAGE 2: Validating and preparing spatial data")

    invalid, empty = validate_polygons(wards)

    if invalid > 0:
        logging.warning("Found %d invalid ward geometries", invalid)

    if empty > 0:
        logging.warning("Found %d empty ward geometries", empty)

    if wards["ward_name"].isna().any():
        raise ValueError("Ward layer contains missing ward names")

    wards = reproject_layer(wards, TARGET_CRS)
    roads = reproject_layer(roads, TARGET_CRS)
    facilities = reproject_layer(facilities, TARGET_CRS)

    logging.info("All vector layers transformed to %s", TARGET_CRS)

    return wards, roads, facilities


# ============================================================
# STAGE 3 - SPATIAL ACCESSIBILITY ANALYSIS
# ============================================================

def stage_three_spatial_analysis(wards, roads, facilities):
    """Calculate health facility counts and nearest-road distances."""

    logging.info("STAGE 3: Calculating spatial accessibility indicators")

    wards = count_facilities(wards, facilities)

    total_counted = int(wards["facility_count"].sum())

    logging.info("Health facilities counted: %d", total_counted)

    if total_counted != len(facilities):
        logging.warning(
            "%d of %d facilities were assigned to wards",
            total_counted,
            len(facilities)
        )

    wards = nearest_road_distance(wards, roads)

    if wards["nearest_road_m"].isna().any():
        logging.warning("Some wards have missing nearest-road distances")

    logging.info("Nearest-road distance calculated for all wards")

    return wards


# ============================================================
# STAGE 4 - ATTRIBUTE AND RASTER INTEGRATION
# ============================================================

def stage_four_integrate_indicators(wards, population):
    """Join population data and calculate mean NDVI for each ward."""

    logging.info("STAGE 4: Integrating population and raster indicators")

    wards = join_population(wards, population)

    missing_population = int(
        wards["population_2024"].isna().sum()
    )

    if missing_population > 0:
        logging.warning(
            "Population is missing for %d wards",
            missing_population
        )

    wards = calculate_mean_ndvi(wards, NDVI_FILE)

    missing_ndvi = int(wards["mean_ndvi"].isna().sum())

    if missing_ndvi > 0:
        logging.warning(
            "NDVI values are missing for %d wards",
            missing_ndvi
        )

    logging.info("Population and NDVI indicators integrated")

    return wards


# ============================================================
# STAGE 5 - OUTPUT GENERATION
# ============================================================

def stage_five_generate_outputs(wards):
    """Export the analysis-ready dataset, CSV table and thematic map."""

    logging.info("STAGE 5: Generating final outputs")

    output_columns = [
        "ward_name",
        "population_2024",
        "facility_count",
        "nearest_road_m",
        "mean_ndvi",
    ]

    results = wards[output_columns + ["geometry"]].copy()

    # Replace previous GeoPackage to ensure reproducible output.
    if OUTPUT_GPKG.exists():
        OUTPUT_GPKG.unlink()

    results.to_file(
        OUTPUT_GPKG,
        layer="ward_indicators",
        driver="GPKG"
    )

    results.drop(columns="geometry").to_csv(
        OUTPUT_CSV,
        index=False
    )

    # Create thematic map with a legend.
    fig, ax = plt.subplots(figsize=(10, 9))

    results.plot(
        column="mean_ndvi",
        cmap="YlGn",
        linewidth=0.7,
        edgecolor="black",
        legend=True,
        legend_kwds={"label": "Mean NDVI"},
        ax=ax,
        missing_kwds={
            "color": "lightgrey",
            "label": "No valid NDVI data"
        }
    )

    ax.set_title(
        "Mean NDVI by Ward - Ibadan North LGA",
        fontsize=14,
        pad=15
    )

    ax.set_axis_off()

    fig.savefig(
        OUTPUT_MAP,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    logging.info("GeoPackage saved: %s", OUTPUT_GPKG)
    logging.info("CSV saved: %s", OUTPUT_CSV)
    logging.info("Map saved: %s", OUTPUT_MAP)


# ============================================================
# MAIN PIPELINE
# ============================================================

def main():
    """Execute all five stages of the Ibadan North analysis pipeline."""

    configure_logging()

    logging.info("========================================")
    logging.info("IBADAN NORTH ANALYSIS PIPELINE STARTED")
    logging.info("========================================")

    try:
        # Stage 1
        wards, roads, facilities, population = stage_one_load_inputs()

        # Stage 2
        wards, roads, facilities = stage_two_prepare_data(
            wards,
            roads,
            facilities
        )

        # Stage 3
        wards = stage_three_spatial_analysis(
            wards,
            roads,
            facilities
        )

        # Stage 4
        wards = stage_four_integrate_indicators(
            wards,
            population
        )

        # Stage 5
        stage_five_generate_outputs(wards)

        logging.info("========================================")
        logging.info("PIPELINE COMPLETED SUCCESSFULLY")
        logging.info("========================================")

        print("\nPIPELINE COMPLETED SUCCESSFULLY")
        print("Output folder:", OUTPUT_FOLDER)

    except Exception:
        logging.exception("PIPELINE FAILED")
        raise


if __name__ == "__main__":
    main()
