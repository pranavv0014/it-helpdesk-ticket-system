import json
import os


class Storage:
    def __init__(self, filename="tickets.json"):
        self.filename = filename

    def save(self, tickets):
        data = [ticket.to_dict() for ticket in tickets]

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def load(self):
        if not os.path.exists(self.filename):
            return []

        try:
            with open(self.filename, "r") as file:
                return json.load(file)

        except json.JSONDecodeError:
            print("Warning: tickets.json contains invalid data.")
            return []