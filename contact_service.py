import json
from contact import Contact
from exceptions import (
    ContactNotFoundError, ContactAlreadyExistsError, InvalidContactInfoError
)

CONTACTS_FILE = 'contacts.json'

class ContactService:
    def __init__(self):
        self._contacts = self._load_contacts()

    def _load_contacts(self) -> dict[str, Contact]:
        try:
            with open(CONTACTS_FILE, 'r') as f:
                contacts_data = json.load(f)
            
            # Convert raw dicts back into Contact objects
            contacts = {}
            for email, data in contacts_data.items():
                contacts[email] = Contact(
                    name=data['name'],
                    phone=data['phone'],
                    email=data['email']
                )
            print("[Service]: Contacts loaded.")
            return contacts
        except (FileNotFoundError, json.JSONDecodeError):
            print("[Service]: No contacts file found or file empty. Starting fresh.")
            return {}

    def _save_contacts(self):
        data_to_save = {}
        for email, contact_obj in self._contacts.items():
            data_to_save[email] = contact_obj.__dict__
            
        with open(CONTACTS_FILE, 'w') as f:
            json.dump(data_to_save, f, indent=4)
        print("[Service]: Contacts saved.")

    def add_contact(self, name: str, phone: str, email: str) -> Contact:
        if not name or not phone or not email:
            raise InvalidContactInfoError("Name, phone, and email are required.")
            
        if email in self._contacts:
            raise ContactAlreadyExistsError(f"Contact with email '{email}' already exists.")
            
        new_contact = Contact(name, phone, email)
        self._contacts[email] = new_contact
        self._save_contacts()
        print(f"[Service]: Added contact {name}.")
        return new_contact

    def get_contact(self, email: str) -> Contact:
        contact = self._contacts.get(email)
        if not contact:
            raise ContactNotFoundError(f"Contact with email '{email}' not found.")
        return contact

    def list_contacts(self) -> list[Contact]:
        return list(self._contacts.values())

    def update_contact(self, email: str, new_name: str = None, new_phone: str = None) -> Contact:
        # We call get_contact first, which handles the "Not Found" error for us.
        contact_to_update = self.get_contact(email) 
        
        if new_name:
            contact_to_update.name = new_name
            print(f"[Service]: Updated name for {email}.")
        if new_phone:
            contact_to_update.phone = new_phone
            print(f"[Service]: Updated phone for {email}.")
            
        # We must save after making changes
        self._save_contacts()
        return contact_to_update

    def delete_contact(self, email: str):
        if email not in self._contacts:
            raise ContactNotFoundError(f"Contact with email '{email}' not found.")
            
        del self._contacts[email]
        self._save_contacts()
        print(f"[Service]: Deleted contact {email}.")