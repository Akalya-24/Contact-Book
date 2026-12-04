
import json
import os

FILE_NAME = "contacts.json"


def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

            if isinstance(data, list):
                return data
            return []

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    save_contacts(contacts)
    print("Contact added successfully!")


def list_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- Contact List ---")

    for i, contact in enumerate(contacts, 1):
        print(f"\nContact {i}")
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])


def search_contact(contacts):
    name = input("Enter name to search: ").lower()

    found = False

    for contact in contacts:
        if name in contact["name"].lower():
            print("\nContact Found!")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            found = True

    if not found:
        print("Contact not found.")


def edit_contact(contacts):
    name = input("Enter name to edit: ").lower()

    for contact in contacts:
        if name in contact["name"].lower():
            print("Contact Found!")

            new_name = input("Enter new name: ")
            new_phone = input("Enter new phone number: ")
            new_email = input("Enter new email: ")

            contact["name"] = new_name
            contact["phone"] = new_phone
            contact["email"] = new_email

            save_contacts(contacts)
            print("Contact updated successfully!")
            return

    print("Contact not found.")


def delete_contact(contacts):
    name = input("Enter name to delete: ").lower()

    for contact in contacts:
        if name in contact["name"].lower():
            print("Contact Found:", contact["name"])

            confirm = input("Confirm deletion? (yes/no): ")

            if confirm.lower() == "yes":
                contacts.remove(contact)
                save_contacts(contacts)
                print("Contact deleted successfully!")
            else:
                print("Deletion cancelled.")

            return

    print("Contact not found.")


def main():
    contacts = load_contacts()

    while True:
        print("\n====== CONTACT BOOK ======")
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
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
