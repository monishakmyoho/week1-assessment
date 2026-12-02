import csv
import json
import os
import requests
from dotenv import load_dotenv

# 1. Load envinorment variables from .env
load_dotenv()
api_key = os.getenv("API_KEY")

# 2. Read employees.csv with csv.DictReader
employees = []
with open("employees.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

# Filter high eaeners (salary > 50000)
high_earners = [emp for emp in employees if emp["salary"] > 50000]

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")

# Write high earners to high_earner.csv
if high_earners:
    with open("high_earners.csv", mode="w", newline="", encoding="utf-8") as out_csv:
        writer = csv.DictWriter(out_csv, fieldnames=high_earners[0].keys())
        writer.writeheader()
        writer.writerows(high_earners)

# 3. GET / users with timeout=5 and pars nested JSON safely with .get()
base_url = "https://jsonplaceholder.typicode.com"
headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

try:
    response = requests.get(f"{base_url}/users", headers=headers, timeout=5)
    response.raise_for_status()
    users_data = response.json()

    # Print id, name, and, email of the first 3 users
    for user in users_data[:3]:
        uid = user.get("id")
        name = user.get("name")
        email = user.get("email")
        print(f"{uid} - {name} - {email}")

    # Parse nested JSON fields with .get() and  save to users.json
    parsed_users = []
    for user in users_data:
        address = user.get("address", {})
        company = user.get("company", {})
        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": address.get("city"),
            "company_name": company.get("name")
        })

    with open("users.json", mode="w", encoding="utf-8") as users_file:
        json.dump(parsed_users, users_file, indent=4)


except requests.exceptions.Timeout:
    print("Requests timed out while fetching /users")
except requests.exceptions.ConnectionError:
    print("Connection error while fetching /users")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e}")

# 4. Handle 404 on /users/9999
try:
    not_found_res = requests.get(f"{base_url}/users/9999", timeout=5)
    if not_found_res.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        not_found_res.raise_for_status()
except requests.exceptions.Timeout:
    print("Request timed out while fetching /users/9999")
except requests.exceptions.ConnectionError:
    print("Connection error while fetching /users/9999")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e}")