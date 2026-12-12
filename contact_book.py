import json

def load_contacts():
    try:
        with open("contacts.json", "r") as file:
            contacts = json.load(file)

            if isinstance(contacts, list):
                return contacts

            return []

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_contacts(contacts):
    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact added successfully!")


def list_contacts(contacts):
    if len(contacts) == 0:
        print("No contacts found.")
        return

    print("\n--- Contact List ---")

    for contact in contacts:
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])
        print("-------------------")


def search_contact(contacts):
    name = input("Enter name to search: ").lower()
    found = False

    for contact in contacts:
        if name in contact["name"].lower():
            print("\nName:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            found = True

    if not found:
        print("Contact not found.")


def edit_contact(contacts):
    name = input("Enter name to edit: ").lower()

    for contact in contacts:
        if name in contact["name"].lower():
            print("Leave blank to keep the old value.")

            new_name = input("Enter new name: ")
            new_phone = input("Enter new phone: ")
            new_email = input("Enter new email: ")

            if new_name:
                contact["name"] = new_name

            if new_phone:
                contact["phone"] = new_phone

            if new_email:
                contact["email"] = new_email

            save_contacts(contacts)
            print("Contact updated successfully!")
            return

    print("Contact not found.")


def delete_contact(contacts):
    name = input("Enter name to delete: ").lower()

    for contact in contacts:
        if name in contact["name"].lower():
            contacts.remove(contact)
            save_contacts(contacts)
            print("Contact deleted successfully!")
            return

    print("Contact not found.")


contacts = load_contacts()

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. List Contacts")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact(contacts)

    elif choice == "2":
        list_contacts(contacts)

    elif choice == "3":
        search_contact(contacts)

    elif choice == "4":
        edit_contact(contacts)

    elif choice == "5":
        delete_contact(contacts)

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice. Please try again.")
