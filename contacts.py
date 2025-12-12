contacts = {}  # Dictionary to store contacts

def add_contact():
    print("\n--- Add New Contact ---")
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }
    print("Contact added successfully!\n")

def view_contacts():
    print("\n--- Contact List ---")
    if not contacts:
        print("No contacts available.\n")
        return

    for name, details in contacts.items():
        print(f"Name: {name}, Phone: {details['phone']}")
    print()

def search_contact():
    print("\n--- Search Contact ---")
    search = input("Enter name or phone number to search: ")

    found = False
    for name, details in contacts.items():
        if search.lower() in name.lower() or search in details['phone']:
            print("\nContact Found:")
            print(f"Name: {name}")
            print(f"Phone: {details['phone']}")
            print(f"Email: {details['email']}")
            print(f"Address: {details['address']}\n")
            found = True

    if not found:
        print("No matching contact found.\n")

def update_contact():
    print("\n--- Update Contact ---")
    name = input("Enter the contact name to update: ")

    if name in contacts:
        print("Enter new details (leave blank to keep old value):")
        phone = input("New phone: ")
        email = input("New email: ")
        address = input("New address: ")

        if phone:
            contacts[name]["phone"] = phone
        if email:
            contacts[name]["email"] = email
        if address:
            contacts[name]["address"] = address

        print("Contact updated successfully!\n")
    else:
        print("Contact not found.\n")

def delete_contact():
    print("\n--- Delete Contact ---")
    name = input("Enter the contact name to delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!\n")
    else:
        print("Contact not found.\n")

def menu():
    while True:
        print("===== Contact Management System =====")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

# Start the program
menu()
