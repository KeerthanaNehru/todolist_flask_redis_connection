import redis
import json
import csv
import os

# Connect to Redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

# Show current directory
print("📂 Current directory:", os.getcwd())

# Fetch the tasks from Redis
print("🔍 Fetching key 'tasks' from Redis...")
tasks_data = r.get("tasks")
print("📦 Raw Redis data:", tasks_data)

if tasks_data:
    tasks = json.loads(tasks_data)

    # File paths
    json_path = os.path.join(os.getcwd(), "tasks.json")
    txt_path = os.path.join(os.getcwd(), "tasks.txt")
    csv_path = os.path.join(os.getcwd(), "tasks.csv")

    # Export to JSON
    with open(json_path, "w") as json_file:
        json.dump(tasks, json_file, indent=4)
    print(f"✅ Exported tasks to: {json_path}")

    # Export to TXT
    with open(txt_path, "w") as txt_file:
        for task in tasks:
            txt_file.write(task + "\n")
    print(f"✅ Exported tasks to: {txt_path}")

    # Export to CSV
    with open(csv_path, "w", newline='') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Task"])  # header
        for task in tasks:
            writer.writerow([task])
    print(f"✅ Exported tasks to: {csv_path}")

else:
    print("❌ No data found in Redis for key 'tasks'")
