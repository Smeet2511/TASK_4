import json
import os

FILE_NAME = "contacts.json"


def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact Added Successfully!")


def display_contacts(contacts):
    if not contacts:
        print("No Contacts Found!")
        return

    for contact in contacts:
        print("\nName:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])


def search_contact(contacts):
    name = input("Enter Name to Search: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("Contact Found!")
            print(contact)
            return

    print("Contact Not Found!")


def update_contact(contacts):
    name = input("Enter Name to Update: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():

            contact["phone"] = input("Enter New Phone: ")
            contact["email"] = input("Enter New Email: ")

            save_contacts(contacts)
            print("Contact Updated!")
            return

    print("Contact Not Found!")


def delete_contact(contacts):
    name = input("Enter Name to Delete: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            save_contacts(contacts)
            print("Contact Deleted!")
            return

    print("Contact Not Found!")


def main():

    contacts = load_contacts()

    while True:

        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. Display Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            display_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            update_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()