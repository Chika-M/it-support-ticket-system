def main():
    print("IT Support Ticket System")
    print("------------------------")
    print("1. Create a ticket")
    print("2. View all tickets")
    print("3. Exit")

if __name__ == "__main__":
    main()


def main():
    choice = input("Choose menu: ")
    if choice == "1":
        create_ticket()

def create_ticket():
    print("Create Ticket")
    title = input("Ticket title: ")
    priority = input("Priority: ")
    requester = input("Requester: ")
    print("--------------------")
    print(f"Title: {title}")
    print(f"Priority: {priority}")
    print(f"Requester: {requester}")
    print("--------------------")
    print("Ticket created successfully!")


if __name__ == "__main__":
    main()

