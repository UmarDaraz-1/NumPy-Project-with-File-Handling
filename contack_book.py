import json
import os

CONTACT_FILES = "contacts.json"

def load_contacts():
    if os.path.exists(CONTACT_FILES):
        with open(CONTACT_FILES, "r") as f:
            return json.load(f)
    return = []


def save_contact(contacts):
    with open(CONTACT_FILES, 'w') as f:
        json.dump(contacts, f, indent=4)