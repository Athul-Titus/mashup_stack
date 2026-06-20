from tripdata import trip
from datetime import datetime
import json

trip_list = [
    trip("Paris", "2023-10-01", "A wonderful trip to Paris!"),
    trip("New York", "2023-10-05", "Exploring the Big Apple!"),
    trip("Tokyo", "2023-10-10", "Experiencing the culture of Japan!")
]

for t in trip_list:
    date_obj = datetime.strptime(t["date"], "%Y-%m-%d")
    t["date"] = date_obj.strftime("%B %d, %Y") 

trip_json = json.dumps(trip_list, indent=2)
print(trip_json)
