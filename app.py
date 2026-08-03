def main():
    while True:
        print()
        print("IT Support Ticket System")
        print("------------------------")
        print("1. Create a ticket")
        print("2. View all tickets")
        print("3. Exit")

        choice = input("Choose menu: ")

        if choice == "1":
            create_ticket()
        elif choice == "2":
            print("View all tickets is not available yet.")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

def create_ticket():
    print()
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

