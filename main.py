import requests
import json
import time

API_URL = "https://jsonplaceholder.typicode.com/posts"

def fetch_data():
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print("Error fetching data:", e)
        return []

def process_data(data):
    processed = []
    for item in data:
        processed.append({
            "id": item["id"],
            "title_word_count": len(item["title"].split()),
            "body_length": len(item["body"]),
            "body_preview": item["body"][:50]
        })
    return processed

def filter_data(data):
    return [d for d in data if d["body_length"] > 100]

def save_json(data, filename):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

def generate_report(data):
    total = len(data)
    avg_length = sum(d["body_length"] for d in data) / total if total else 0

    report = {
        "total_records": total,
        "average_body_length": avg_length
    }

    save_json(report, "report.json")

if __name__ == "__main__":
    print("Fetching data...")
    data = fetch_data()

    print("Processing data...")
    processed = process_data(data)

    print("Filtering data...")
    filtered = filter_data(processed)

    print("Saving processed data...")
    save_json(filtered, "processed_data.json")

    print("Generating report...")
    generate_report(filtered)

    print("Done! Check processed_data.json and report.json")
