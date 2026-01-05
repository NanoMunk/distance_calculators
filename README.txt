DESCRIPTION

In essence, this is a distance calculator used for worldbuilding projects. It calculates distances between fictional cities on fictional planets and stores them for retrieval. 

Additionally, travel_time_calculator.py uses the distance calculator in distance_table.py to fill out travel times on a fictional transport system called the LTC (Vacuum maglevs travelling in the planet's crust).
I use the travel times for schedule making.

Currently only one planet is created when this would be needed, but I built this tool to make it much easier to do the same in the future.

manual_distance_table.py is the same as distance_table.py, but for manual single searches.

FUNCTION

distance_table.py checks data/Cities_DB.xlsx for a given pair of cities. If a distance is already stored in the "Distances" tab it returns that.
If not, it uses the decimal coordinates under the "Cities" tab, calculates the distance, and stores it in "Distances".

traveL_time_calcularor.py looks at the LTC lines files in data, named [PLANET_CODE]_LTC_Lines.xlsx, fills the distances between each city on the line, and fills the travel times.
The filling of distances and travel times are initiated separately.

-------------------------------------------

For a more real life demonstration, I included the 20 largest cities on Earth, along with their coordinates, in the Cities_DB.xlsx file's "Cities" tab. I also created the ERH_LTC_Lines.xlsx file with 4 sample lines on Earth that can be filled out.
