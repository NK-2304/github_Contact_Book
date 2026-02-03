from contact_service import ContactService
from exceptions import ContactError
import sys

def main():
    """Main entry point for the contact book application."""
    service = ContactService()
    print("\n--- Welcome to your Contact Book ---")

    while True:
        print("\n--- Main Menu ---")
        print("1. Add a new contact")
        print("2. View a contact (by email)")
        print("3. List all contacts")
        print("4. Update a contact (by email)")
        print("5. Delete a contact (by email)")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")

        try:
            if choice == '1': # CREATE
                name = input("Enter name: ")
                phone = input("Enter phone number: ")
                email = input("Enter email: ")
                service.add_contact(name, phone, email)
                print("\n>> Contact added successfully!")

            elif choice == '2': # READ (Single)
                email = input("Enter email of contact to view: ")
                contact = service.get_contact(email)
                print(f"\n>> Found contact:\n{contact}")

            elif choice == '3': # READ (All)
                contacts = service.list_contacts()
                if not contacts:
                    print("\n>> Your contact book is empty.")
                else:
                    print("\n>> Your Contacts:")
                    for contact in contacts:
                        print(f"   - {contact}")

            elif choice == '4': # UPDATE
                email = input("Enter email of contact to update: ")
                print("Leave blank to keep current value.")
                new_name = input(f"Enter new name (or press Enter): ")
                new_phone = input(f"Enter new phone (or press Enter): ")
                
                service.update_contact(
                    email, 
                    new_name=new_name if new_name else None, 
                    new_phone=new_phone if new_phone else None
                )
                print("\n>> Contact updated successfully!")

            elif choice == '5': # DELETE
                email = input("Enter email of contact to delete: ")
                confirm = input(f"Are you sure you want to delete {email}? (y/n): ")
                if confirm.lower() == 'y':
                    service.delete_contact(email)
                    print("\n>> Contact deleted successfully.")
                else:
                    print("\n>> Deletion cancelled.")

            elif choice == '6':
                print("\nThank you for using the Contact Book. Goodbye.")
                sys.exit()

            else:
                print("\n[Error] Invalid choice. Please enter a number from 1 to 6.")

        except ContactError as e:
            print(f"\n[Operation Failed] {e}")

        except Exception as e:
            print(f"\n[An Unexpected Error Occurred] {e}")

if __name__ == "__main__":
    main()