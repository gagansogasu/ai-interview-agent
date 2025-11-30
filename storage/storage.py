import json
import os
from datetime import datetime


class Storage:
    def __init__(self, path="interviews.json"):
        self.path = path
        if not os.path.exists(path):
            with open(path, "w") as f:
                json.dump([], f)

    def save_interview(self, record: dict):
        data = self.load_all()
        record["timestamp"] = str(datetime.now())
        data.append(record)
        with open(self.path, "w") as f:
            json.dump(data, f, indent=2)

    def load_all(self):
        with open(self.path, "r") as f:
            return json.load(f)

