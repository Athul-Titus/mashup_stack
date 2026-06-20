#Activity travel tracker

import json
from datetime import datetime
from tracker import create_travel_record

records = [
    create_travel_record("Paris", "Amazing food and art!", "15-06-2023"),
    create_travel_record("Tokyo", "Loved the culture and technology!", "09-03-2022"),
    create_travel_record("New York", "Buzzing with energy!", "25-12-2021")
]

for record in records:
    original_date = datetime.strptime(record["date"], "%d-%m-%Y")
    record["date"] = original_date.strftime("%B %d, %Y")

json_data = json.dumps(records, indent=4)
print("JSON data:\n", json_data)

print("\nParsed Records:")
parsed_data = json.loads(json_data)
for rec in parsed_data:
    print(rec)
