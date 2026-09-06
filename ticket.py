from datetime import datetime


class Ticket:
    def __init__(self, title, description, category, priority):
        self.id = None
        self.title = title
        self.description = description
        self.category = category
        self.priority = priority
        self.status = "Open"
        self.technician = "Unassigned"
        self.created_at = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "priority": self.priority,
            "status": self.status,
            "technician": self.technician,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        ticket = cls(
            data["title"],
            data["description"],
            data["category"],
            data["priority"]
        )

        ticket.id = data["id"]
        ticket.status = data["status"]
        ticket.technician = data["technician"]
        ticket.created_at = data["created_at"]

        return ticket