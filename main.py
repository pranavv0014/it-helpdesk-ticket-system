from ticket_manager import TicketManager


def display_menu():
    print("\n")
    print("=" * 50)
    print("        IT HELP DESK TICKET SYSTEM")
    print("=" * 50)

    print("1. Create Ticket")
    print("2. View All Tickets")
    print("3. Search Ticket")
    print("4. Delete Ticket")
    print("5. Exit")

    print("=" * 50)


def get_priority():
    while True:
        print("\nPriority:")
        print("1. Low")
        print("2. Medium")
        print("3. High")
        print("4. Critical")

        choice = input("Choose priority: ")

        priorities = {
            "1": "Low",
            "2": "Medium",
            "3": "High",
            "4": "Critical"
        }

        if choice in priorities:
            return priorities[choice]

        print("Invalid priority. Please try again.")


def create_ticket(manager):
    print("\n" + "=" * 40)
    print("CREATE NEW TICKET")
    print("=" * 40)

    title = input("Enter ticket title: ").strip()

    if not title:
        print("Title cannot be empty.")
        return

    description = input(
        "Enter problem description: "
    ).strip()

    if not description:
        print("Description cannot be empty.")
        return

    category = input(
        "Enter category "
        "(Network/Hardware/Software/Access/Other): "
    ).strip()

    if not category:
        print("Category cannot be empty.")
        return

    priority = get_priority()

    manager.create_ticket(
        title,
        description,
        category,
        priority
    )


def search_ticket(manager):
    keyword = input(
        "\nEnter keyword to search: "
    ).strip()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    manager.search_ticket(keyword)


def delete_ticket(manager):
    try:
        ticket_id = int(
            input("\nEnter Ticket ID to delete: ")
        )

        manager.delete_ticket(ticket_id)

    except ValueError:
        print("Please enter a valid Ticket ID.")


def main():
    manager = TicketManager()

    while True:

        display_menu()

        choice = input(
            "Enter your choice: "
        ).strip()

        if choice == "1":
            create_ticket(manager)

        elif choice == "2":
            manager.view_tickets()

        elif choice == "3":
            search_ticket(manager)

        elif choice == "4":
            delete_ticket(manager)

        elif choice == "5":
            print(
                "\nThank you for using "
                "IT Help Desk Ticket System!"
            )
            break

        else:
            print(
                "\nInvalid choice. "
                "Please select 1-5."
            )


if __name__ == "__main__":
    main()