import openpyxl
from pathlib import Path
from math import radians, sin, cos, asin, sqrt
from distance_table import get_distance

BASE_DIR = Path(__file__).resolve().parent

planet_code = str(input("Provide 3 letter code of planet\n[SHN | SYX | SYT | NLJ | PTX | SVJ | SHZ | ERH]:\n "))
action = input("Action? [1 | 2]\n1: fill distances\n2: fill travel times\n")

# planet_gravity
planet_data = {
    "SHN":10.59,
    "SYX":10,
    "SYT":10.25,
    "NLJ":10.1,
    "PTX":10.35,
    "SVJ":10.45,
    "SHZ":10.31,
    "ERH": 9.81
}

g = planet_data[planet_code] # surface gravity of planet
a = 2*g # acceleration of the train
mach = 333.3333 # constant Speed of Sound in m/s
v = 12 * mach # travel speed of the train
t = v / a # time to reach travel speed
s = (a * (t**2))/2 # distance travelled while accelerating/decelerating in meters

#----------------------------------------------------------------

LTC_lines_path = BASE_DIR/"data"/{planet_code} + "_LTC_Lines.xlsx"

#----------------------------------------------------------------

# returns an h:m:s travel time format
def convert(seconds):
    min, sec = divmod(seconds, 60)
    hour, min = divmod(min, 60)
    return "%d:%02d:%02d" % (hour, min, sec)

def fill_distances():

    #open workbook with all lines in it
    LTC_workbook = openpyxl.load_workbook(LTC_lines_path)

    all_LTC_lines = LTC_workbook.sheetnames

    #this pops off the summary tab at the end
    all_LTC_lines.pop(-1)

    for line in all_LTC_lines:

        test_line = all_LTC_lines[all_LTC_lines.index(line)]

        cities_on_line = LTC_workbook[test_line]

        max_row_num = cities_on_line.max_row

        print(max_row_num)

        cities = []

        for row in cities_on_line:

            city = row[0].value

            cities.append(city)

        #this pops off the header cell
        cities.pop(0)

        for city in cities:

            if int(cities.index(city)) + 1 < len(cities):

                city_1 = city
                city_2 = cities[cities.index(city)+1]

                distance_cell = cities_on_line["B" + str((cities.index(city)+2))]
                distance_cell.value = round(get_distance("Shenssurrja", city_1, city_2),4)
                LTC_workbook.save(LTC_lines_path)

def fill_travel_times():
    
    LTC_workbook = openpyxl.load_workbook(LTC_lines_path)

    all_LTC_lines = LTC_workbook.sheetnames

    all_LTC_lines.pop(-1)
    
    print(all_LTC_lines)
    
    for line in all_LTC_lines:

        working_line = all_LTC_lines[all_LTC_lines.index(line)]

        stop_distances = LTC_workbook[working_line]

        distances = []

        for row in stop_distances:

            distance = row[1].value

            distances.append(distance)

        distances.pop(0)
        distances.pop(-1)
        
        for distance in distances:
            

            leg = distance*1000 #mult 1000 because speed for calculation is in m/s but the stored distance is in km

            if isinstance(leg,float) == False:

                break

            cruise = leg - (2 * s)
            
            travel_time = convert(round(((2 * t) + (cruise / v)),4))
            
            travel_time_cell = stop_distances["C" + str((distances.index(distance)+2))]
            travel_time_cell.value = travel_time
            LTC_workbook.save(LTC_lines_path) 
if action == "1":

    fill_distances()
    
if action == "2":

    fill_travel_times()