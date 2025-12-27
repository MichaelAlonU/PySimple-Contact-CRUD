from enum import Enum
import json
import os

class Actions(Enum):
    ADD = 1
    KILL = 2
    UPDATE = 3
    DISPLAY = 4
    SEARCH = 5
    EXIT = 6

def load_contacts():
    if os.path.exists('contacts.json'):
        with open('contacts.json', 'r') as f:
            return json.load(f)
    return []

def display_menu():
    print("\n" + "="*20)
    print("--- CONTACTS BOOK ---")
    for item in Actions:
        print(f"{item.value} - {item.name}")
    try:
        selection = int(input("Select from the menu: "))
        return Actions(selection)
    except (ValueError, KeyError):
        return None

def add_contact(contacts_list):
    first = input("First name: ").strip().title()
    last = input("Last name: ").strip().title()
    contacts_list.append({"first": first, "last": last})

    contacts_list.sort(key=lambda x: x['first'])
    print(f"Contact '{first}' added and list sorted!")

def search_contact(contacts_list):
    search_term = input("Enter name to search: ").strip().lower()
    results = [c for c in contacts_list if search_term in c['first'].lower() or search_term in c['last'].lower()]
    
    if not results:
        print("No contacts found.")
    else:
        print(f"\nFound {len(results)} results:")
        for res in results:
            print(f"-> {res['first']} {res['last']}")

def kill_contact(contacts_list):
    display_contacts(contacts_list)
    if not contacts_list: return
    try:
        index = int(input("Enter index to delete: "))
        removed = contacts_list.pop(index)
        print(f"Removed: {removed['first']} {removed['last']}")
    except (IndexError, ValueError):
        print("Error: Invalid index.")

def update_contact(contacts_list):
    display_contacts(contacts_list)
    if not contacts_list: return
    try:
        index = int(input("Enter index to update: "))
        contacts_list[index]['first'] = input("New first name: ").strip().title()
        contacts_list[index]['last'] = input("New last name: ").strip().title()

        contacts_list.sort(key=lambda x: x['first'])
        print("Updated and re-sorted successfully!")
    except (IndexError, ValueError):
        print("Error: Invalid index.")

def display_contacts(contacts_list):
    print("\n--- Current Contacts ---")
    if not contacts_list:
        print("The book is empty.")
    else:
        for i, contact in enumerate(contacts_list):
            print(f"[{i}] {contact['first']} {contact['last']}")

if __name__ == "__main__":
    contacts = load_contacts()
    contacts.sort(key=lambda x: x['first'])
    
    while True:
        user_selection = display_menu()
        
        if user_selection == Actions.ADD:
            add_contact(contacts)
        elif user_selection == Actions.KILL:
            kill_contact(contacts)
        elif user_selection == Actions.UPDATE:
            update_contact(contacts)
        elif user_selection == Actions.DISPLAY:
            display_contacts(contacts)
        elif user_selection == Actions.SEARCH:
            search_contact(contacts)
        elif user_selection == Actions.EXIT:
            with open('contacts.json', 'w') as f:
                json.dump(contacts, f, indent=4)
            print("Settings saved. Goodbye!")
            break
        else:
            print("Invalid selection, please try again.")