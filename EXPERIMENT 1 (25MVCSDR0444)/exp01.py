import csv
import json
import urllib.request
import urllib.error
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "students.csv"
OUTPUT_FILE = BASE_DIR / "combined_output.json"

# Step 1: Create a sample CSV file
data = [
    ["id", "name", "maths", "physics", "chemistry"],
    [1, "Aarav", 88, 92, 79],
    [2, "Bhavana", 67, 74, 70],
    [3, "Charan", 45, 52, 38],
    [4, "Divya", 95, 90, 98],
    [5, "Eshwar", 58, 61, 66],
]
with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(data)

# Step 2: Read the CSV file and calculate total, percentage and grade
students = []
with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        total = int(row["maths"]) + int(row["physics"]) + int(row["chemistry"])
        percentage = round(total / 3, 2)

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 75:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 40:
            grade = "C"
        else:
            grade = "F"

        student = {
            "id": int(row["id"]),
            "name": row["name"],
            "total": total,
            "percentage": percentage,
            "grade": grade,
        }
        students.append(student)

# Step 3: Get JSON data from an API (or use sample JSON if there is no internet)
try:
    url = "https://jsonplaceholder.typicode.com/users?_limit=5"
    request = urllib.request.Request(url, headers={"User-Agent": "FADA-LAB-exp01"})
    with urllib.request.urlopen(request, timeout=5) as response:
        api_data = json.loads(response.read().decode("utf-8"))
    if not isinstance(api_data, list):
        raise ValueError("API response is not a list")
    source = "Live API"
except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError, ValueError):
    api_data = [
        {"id": 1, "email": "Sincere@april.biz", "address": {"city": "Gwenborough"}},
        {"id": 2, "email": "Shanna@melissa.tv", "address": {"city": "Wisokyburgh"}},
        {"id": 3, "email": "Nathan@yesenia.net", "address": {"city": "McKenziehaven"}},
        {"id": 4, "email": "Julianne.OConner@kory.org", "address": {"city": "South Elvis"}},
        {"id": 5, "email": "Lucio_Hettinger@annie.ca", "address": {"city": "Roscoeview"}},
    ]
    source = "Sample JSON"

# Step 4: Combine student data with API data using the id
for student in students:
    student["email"] = ""
    student["city"] = ""
    for user in api_data:
        if student["id"] == user["id"]:
            student["email"] = user.get("email", "")
            student["city"] = user.get("address", {}).get("city", "")
            break

# Step 5: Save the combined data in a JSON file
with OUTPUT_FILE.open("w", encoding="utf-8") as file:
    json.dump(students, file, indent=4)

# Step 6: Display the saved JSON in the terminal like "cat combined_output.json"
print("Data source:", source)
print(f"Saved to {OUTPUT_FILE}")
print("$ cat combined_output.json")
print(OUTPUT_FILE.read_text(encoding="utf-8"))
