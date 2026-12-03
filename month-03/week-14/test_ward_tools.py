import logging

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

logging.basicConfig(level=logging.INFO)

TARGET_CRS = "EPSG:32631"

print("\n--- LOADING DATA ---")

wards = load_vector("data/processed/wards.gpkg")
roads = load_vector("data/processed/roads.gpkg")
facilities = load_vector("data/processed/facilities.gpkg")
population = load_population("data/raw/ward_population.csv")

print("\n--- VALIDATING WARDS ---")

invalid, empty = validate_polygons(wards)
print("Invalid geometries:", invalid)
print("Empty geometries:", empty)

print("\n--- POPULATION JOIN ---")

wards = join_population(wards, population)
print("Matched population records:", wards["population_2024"].notna().sum())

print("\n--- CRS TRANSFORMATION ---")

wards = reproject_layer(wards, TARGET_CRS)
roads = reproject_layer(roads, TARGET_CRS)
facilities = reproject_layer(facilities, TARGET_CRS)

print("Ward CRS:", wards.crs)

print("\n--- FACILITY COUNT ---")

wards = count_facilities(wards, facilities)
print("Total facilities counted:", wards["facility_count"].sum())

print("\n--- NEAREST ROAD DISTANCE ---")

wards = nearest_road_distance(wards, roads)
print(wards[["ward_name", "nearest_road_m"]].to_string(index=False))

print("\n--- MEAN NDVI ---")

wards = calculate_mean_ndvi(
    wards,
    "data/processed/ndvi.tif"
)

print(wards[["ward_name", "mean_ndvi"]].to_string(index=False))

print("\n--- FINAL INDICATOR CHECK ---")

columns = [
    "ward_name",
    "population_2024",
    "facility_count",
    "nearest_road_m",
    "mean_ndvi",
]

print(wards[columns].to_string(index=False))

print("\nToolbox test completed.")