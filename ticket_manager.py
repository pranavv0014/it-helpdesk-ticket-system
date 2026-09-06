from ticket import Ticket
from storage import Storage


class TicketManager:
    def __init__(self):
        self.storage = Storage()
        self.tickets = []
        self.load_tickets()

    def load_tickets(self):
        data = self.storage.load()

        self.tickets = [
            Ticket.from_dict(item)
            for item in data
        ]

    def save_tickets(self):
        self.storage.save(self.tickets)

    def generate_id(self):
        if not self.tickets:
            return 1001

        return max(
            ticket.id for ticket in self.tickets
        ) + 1

    def create_ticket(
        self,
        title,
        description,
        category,
        priority
    ):
        ticket = Ticket(
            title,
            description,
            category,
            priority
        )

        ticket.id = self.generate_id()

        self.tickets.append(ticket)

        self.save_tickets()

        print("\nTicket created successfully!")
        print(f"Ticket ID: {ticket.id}")

    def view_tickets(self):
        if not self.tickets:
            print("\nNo tickets found.")
            return

        print("\n" + "=" * 100)
        print("ALL TICKETS")
        print("=" * 100)

        for ticket in self.tickets:
            print(f"""
Ticket ID   : {ticket.id}
Title       : {ticket.title}
Description : {ticket.description}
Category    : {ticket.category}
Priority    : {ticket.priority}
Status      : {ticket.status}
Technician  : {ticket.technician}
Created     : {ticket.created_at}
""")

        print("=" * 100)

    def search_ticket(self, keyword):
        keyword = keyword.lower()

        found = []

        for ticket in self.tickets:
            if (
                keyword in ticket.title.lower()
                or keyword in ticket.description.lower()
                or keyword in ticket.category.lower()
            ):
                found.append(ticket)

        if not found:
            print("\nNo matching tickets found.")
            return

        print("\n" + "=" * 80)
        print("SEARCH RESULTS")
        print("=" * 80)

        for ticket in found:
            print(
                f"ID: {ticket.id} | "
                f"{ticket.title} | "
                f"{ticket.category} | "
                f"{ticket.priority} | "
                f"{ticket.status}"
            )

        print("=" * 80)

    def delete_ticket(self, ticket_id):
        for ticket in self.tickets:

            if ticket.id == ticket_id:
                self.tickets.remove(ticket)

                self.save_tickets()

                print("\nTicket deleted successfully!")
                return

        print("\nTicket ID not found.")