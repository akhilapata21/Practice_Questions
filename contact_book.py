
contacts = {}

def add_contact(name, number):
    contacts[name] = number

def search_contact(name):
    return contacts.get(name, "Not found")

def delete_contact(name):
    contacts.pop(name, None)

def list_contacts():
    return contacts.items()