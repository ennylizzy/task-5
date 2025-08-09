import json
import os

DATA_FILE = "applications.json"

def load_applications():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_applications(applications):
    with open(DATA_FILE, "w") as f:
        json.dump(applications, f, indent=4)

