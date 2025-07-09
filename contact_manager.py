# contact_manager.py

class Contact:
    def __init__(self, name, number, relation, address):
        self.name = name
        self.number = number
        self.relation = relation
        self.address = address

    def __str__(self):
        result = f"Name: {self.name}\nNumber: {self.number}\n"
        if self.relation != "":
            result += f"Relation: {self.relation}\n"
        if self.address != "":
            result += f"Address: {self.address}\n"
        return result

def add_contact(contacts):
    name = input("Enter name: ")
    number = int(input("Enter number: "))
    relation = input("Enter relationship: ")
    address = input("Enter address/city: ")
    contact = Contact(name, number, relation, address)
    contacts.append(contact)
    print("Contact added successfully!")

def display_contacts(contacts):
    if not contacts:
        print("No contacts available.")
    else:
        for contact in contacts:
            print(contact)
            
def main():
    contacts = []
    while True:
        print("\nContact Manager")
        print("1. Add Contact")
        print("2. Display Contacts")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            display_contacts(contacts)
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
