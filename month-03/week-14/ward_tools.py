
"""
Reusable geospatial tools for the Ibadan North Week 14 pipeline.

The functions support vector loading, CRS harmonisation, validation,
population integration, facility counts, road-distance analysis and
NDVI zonal statistics.
"""

import logging
import re
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd
import rasterio
from rasterio.mask import mask
from shapely.ops import unary_union


# ============================================================
# 1. LOAD VECTOR DATA
# ============================================================

def load_vector(path):
    """Load a vector dataset and return it as a GeoDataFrame."""

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Vector dataset not found: {path}")

    layer = gpd.read_file(path)

    if layer.empty:
        raise ValueError(f"Vector dataset is empty: {path}")

    if layer.crs is None:
        raise ValueError(f"Vector dataset has no CRS: {path}")

    logging.info("Loaded %s (%d features)", path.name, len(layer))

    return layer


# ============================================================
# 2. LOAD POPULATION TABLE
# ============================================================

def load_population(path):
    """Load the ward population CSV and validate its required fields."""

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Population table not found: {path}")

    table = pd.read_csv(path)

    required = {"ward", "population_2024"}
    missing = required - set(table.columns)

    if missing:
        raise ValueError(
            f"Population table is missing columns: {sorted(missing)}"
        )

    table["population_2024"] = pd.to_numeric(
        table["population_2024"],
        errors="coerce"
    )

    if table["population_2024"].isna().any():
        raise ValueError(
            "Population table contains missing or invalid values"
        )

    logging.info("Loaded population table (%d records)", len(table))

    return table


# ============================================================
# 3. REPROJECT VECTOR DATA
# ============================================================

def reproject_layer(layer, target_crs):
    """Reproject a GeoDataFrame to the specified target CRS."""

    if layer.crs is None:
        raise ValueError("Cannot reproject a layer without a CRS")

    return layer.to_crs(target_crs)


# ============================================================
# 4. VALIDATE POLYGON GEOMETRIES
# ============================================================

def validate_polygons(layer):
    """Check polygon geometries and report invalid or empty features."""

    if layer.empty:
        raise ValueError("Polygon layer contains no features")

    if not layer.geom_type.isin(["Polygon", "MultiPolygon"]).all():
        raise TypeError("Expected Polygon or MultiPolygon geometries")

    invalid_count = int((~layer.geometry.is_valid).sum())
    empty_count = int(layer.geometry.is_empty.sum())

    if invalid_count > 0:
        logging.warning(
            "Polygon layer contains %d invalid geometries",
            invalid_count
        )

    if empty_count > 0:
        logging.warning(
            "Polygon layer contains %d empty geometries",
            empty_count
        )

    return invalid_count, empty_count


# ============================================================
# 5. JOIN POPULATION TO WARDS
# ============================================================

def join_population(wards, population):
    """Join population records to wards using normalised ward names."""

    def normalise_name(value):
        return re.sub(r"[\s-]+", "", str(value).strip().upper())

    result = wards.copy()
    table = population.copy()

    result["_join_key"] = result["ward_name"].apply(normalise_name)
    table["_join_key"] = table["ward"].apply(normalise_name)

    if table["_join_key"].duplicated().any():
        raise ValueError("Population table contains duplicate ward names")

    result = result.merge(
        table[["_join_key", "population_2024"]],
        on="_join_key",
        how="left",
        validate="one_to_one"
    )

    result = result.drop(columns="_join_key")

    missing_count = int(result["population_2024"].isna().sum())

    if missing_count:
        logging.warning(
            "Population join did not match %d wards",
            missing_count
        )

    return result


# ============================================================
# 6. COUNT HEALTH FACILITIES
# ============================================================

def count_facilities(wards, facilities):
    """Count health facility points falling within each ward."""

    points = facilities.to_crs(wards.crs)

    joined = gpd.sjoin(
        wards[["ward_name", "geometry"]],
        points[["geometry"]],
        how="left",
        predicate="contains"
    )

    counts = (
        joined.groupby("ward_name")["index_right"]
        .count()
        .rename("facility_count")
    )

    result = wards.copy()

    result["facility_count"] = (
        result["ward_name"].map(counts).fillna(0).astype(int)
    )

    return result


# ============================================================
# 7. CALCULATE NEAREST ROAD DISTANCE
# ============================================================

def nearest_road_distance(wards, roads):
    """Calculate representative-point distance to the nearest road in metres."""

    if not wards.crs.is_projected:
        raise ValueError(
            "Ward layer must use a projected CRS for distance"
        )

    road_layer = roads.to_crs(wards.crs)

    road_geometries = [
        geom for geom in road_layer.geometry
        if geom is not None and not geom.is_empty
    ]

    if not road_geometries:
        raise ValueError("Road layer contains no usable geometries")

    road_network = unary_union(road_geometries)

    result = wards.copy()

    representative_points = result.geometry.representative_point()

    result["nearest_road_m"] = representative_points.distance(
        road_network
    )

    return result


# ============================================================
# 8. CALCULATE MEAN NDVI
# ============================================================

def calculate_mean_ndvi(wards, raster_path):
    """Calculate mean valid NDVI pixels within each ward polygon."""

    raster_path = Path(raster_path)

    if not raster_path.exists():
        raise FileNotFoundError(
            f"NDVI raster not found: {raster_path}"
        )

    result = wards.copy()

    with rasterio.open(raster_path) as src:

        if src.crs is None:
            raise ValueError("NDVI raster has no CRS")

        raster_wards = wards.to_crs(src.crs)

        means = []

        for geometry in raster_wards.geometry:

            try:
                clipped, _ = mask(
                    src,
                    [geometry],
                    crop=True,
                    filled=False
                )

                values = clipped[0].compressed()

                values = values[np.isfinite(values)]

                if src.nodata is not None:
                    values = values[values != src.nodata]

                if len(values) == 0:
                    means.append(np.nan)
                else:
                    means.append(float(np.mean(values)))

            except ValueError:
                means.append(np.nan)

        result["mean_ndvi"] = means

    missing_count = int(result["mean_ndvi"].isna().sum())

    if missing_count:
        logging.warning(
            "NDVI could not be calculated for %d wards",
            missing_count
        )

    return result
