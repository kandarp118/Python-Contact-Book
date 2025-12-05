# The main list to store all contacts (each contact is a dictionary)
contact_book = []

def add_contact():
    """Allows users to add a new contact with all details."""
    print("\n--- Add New Contact ---")
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()
    address = input("Enter Address: ").strip()

    if name and phone:
        new_contact = {
            'name': name,
            'phone': phone,
            'email': email,
            'address': address
        }
        contact_book.append(new_contact)
        print(f"\n✅ Contact '{name}' added successfully!")
    else:
        print("\n❌ Error: Name and Phone Number are required fields.")

def view_contact_list():
    """Displays a list of all saved contacts with names and phone numbers."""
    print("\n--- Contact List ---")
    if not contact_book:
        print("The contact book is empty.")
        return

    for i, contact in enumerate(contact_book, 1):
        print(f"{i}. Name: {contact['name']} | Phone: {contact['phone']}")
    print("--------------------")

def search_contact():
    """Implements a search function to find contacts by name or phone number."""
    print("\n--- Search Contact ---")
    search_term = input("Enter Name or Phone Number to search: ").strip().lower()
    
    found_contacts = []
    
    for contact in contact_book:
        if search_term in contact['name'].lower() or search_term in contact['phone']:
            found_contacts.append(contact)

    if found_contacts:
        print("\n🔎 Found Contacts:")
        for i, contact in enumerate(found_contacts, 1):
            print(f"\n--- Result {i} ---")
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            print(f"Address: {contact['address']}")
        print("--------------------")
    else:
        print(f"\n❌ No contacts found matching '{search_term}'.")

def update_contact():
    """Enables users to update contact details."""
    view_contact_list()
    if not contact_book:
        return

    try:
        index_to_update = int(input("Enter the number of the contact to update: ")) - 1
        if 0 <= index_to_update < len(contact_book):
            contact = contact_book[index_to_update]
            
            print(f"\nUpdating contact: {contact['name']}")
            
            # Get new data, using existing data as default if input is empty
            contact['name'] = input(f"Enter new Name (Current: {contact['name']}): ").strip() or contact['name']
            contact['phone'] = input(f"Enter new Phone (Current: {contact['phone']}): ").strip() or contact['phone']
            contact['email'] = input(f"Enter new Email (Current: {contact['email']}): ").strip() or contact['email']
            contact['address'] = input(f"Enter new Address (Current: {contact['address']}): ").strip() or contact['address']
            
            print(f"\n✅ Contact '{contact['name']}' updated successfully!")
        else:
            print("\n❌ Invalid contact number.")
    except ValueError:
        print("\n❌ Invalid input. Please enter a number.")

def delete_contact():
    """Provides an option to delete a contact."""
    view_contact_list()
    if not contact_book:
        return

    try:
        index_to_delete = int(input("Enter the number of the contact to delete: ")) - 1
        
        if 0 <= index_to_delete < len(contact_book):
            deleted_contact = contact_book.pop(index_to_delete)
            print(f"\n🗑️ Contact '{deleted_contact['name']}' deleted successfully!")
        else:
            print("\n❌ Invalid contact number.")
    except ValueError:
        print("\n❌ Invalid input. Please enter a number.")

def user_interface():
    """The main loop for the Contact Book application."""
    while True:
        print("\n===============================")
        print("  PYTHON CONTACT BOOK MENU")
        print("===============================")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("-------------------------------")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contact_list()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            print("\n👋 Thank you for using the Contact Book. Goodbye!")
            break
        else:
            print("\n❌ Invalid choice. Please enter a number between 1 and 6.")

# Start the application
if __name__ == "__main__":
    user_interface()