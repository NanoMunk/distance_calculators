import openpyxl
from pathlib import Path
from math import radians, sin, cos, asin, sqrt

BASE_DIR = Path(__file__).resolve().parent

cities_DB_path = BASE_DIR/"data"/"Cities_DB.xlsx"

# Planet radii (in km)
PLANET_RADIUS_KM = {
    "Shenssurrja": 8148.7330,   
    "Syroxus": 7623.5217,
    "Sytaraks" : 7957.7471,
    "Earth" : 6378.137
}

#Open file
wb_obj = openpyxl.load_workbook(cities_DB_path)

cities_sheet = wb_obj["Cities"]
distance_sheet = wb_obj["Distances"]

def load_city_coords(ws):

    # keys: (planet, city_name)
    # values: (lat_deg, lon_deg)
    
    city_coords = {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        planet, city, lat, lon = row
        if planet is None or city is None:
            continue
        city_coords[(planet, city)] = (lat, lon)
    return city_coords

def load_distance_cache(ws):
    
    # keys: (planet, cityA, cityB)
    # values: distance (float, in km)
    
    distances = {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        planet, city_a, city_b, dist = row
        if planet is None:
            continue
        key = (planet, min(city_a, city_b), max(city_a, city_b))
        distances[key] = dist
    return distances

def great_circle_km(planet, lat1_deg, lon1_deg, lat2_deg, lon2_deg):
    """
    Compute great-circle distance between two points on a given planet.
    Coordinates are in decimal degrees.
    """
    if planet not in PLANET_RADIUS_KM:
        raise ValueError(f"No radius defined for planet: {planet}")

    R = PLANET_RADIUS_KM[planet]

    # Convert decimals to radians
    lat1 = radians(lat1_deg)
    lon1 = radians(lon1_deg)
    lat2 = radians(lat2_deg)
    lon2 = radians(lon2_deg)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    #Haversine
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * asin(sqrt(a))

    return R * c  # distance in km

def get_distance(planet, city1, city2):
    """
    Get distance between two cities on the same planet.
    If not in Excel yet, compute great-circle distance and store it.
    """
    if city1 == city2:
        return 0.0

    #wb = load_workbook(WORKBOOK_PATH)
    #ws_cities = wb["Cities"]
    #ws_dist = wb["Distances"]

    city_coords = load_city_coords(cities_sheet)
    distance_cache = load_distance_cache(distance_sheet)

    key = (planet, min(city1, city2), max(city1, city2))

    # 1) Check cache
    if key in distance_cache:
        return distance_cache[key]

    # 2) Compute from coordinates
    try:
        lat1, lon1 = city_coords[(planet, city1)]
        lat2, lon2 = city_coords[(planet, city2)]
    except KeyError:
        raise ValueError(f"Unknown city/planet combo: {planet}, {city1}, {city2}")
    # "{0:.3f}".format(a)
    dist_km = round(great_circle_km(planet, lat1, lon1, lat2, lon2),4)

    # 3) Write the new distance back into Distances sheet
    # Always store with sorted city names
    planet_name, city_a, city_b = key
    new_row = [planet_name, city_a, city_b, dist_km]
    distance_sheet.append(new_row)

    # 4) Save workbook
    wb_obj.save(cities_DB_path)

    return dist_km

# search_planet, search_city_1, search_city_2 = input("Provide planet, City 1 and City 2: ").split()

# distance = get_distance(search_planet, search_city_1, search_city_2)

# print(f'The distance between {search_city_1} and {search_city_2} is {distance:.2f}km.\n')