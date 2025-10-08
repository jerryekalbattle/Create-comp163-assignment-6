# Jlbattle1_assignment_6.py
# Student: Jerryeka Battle
# Assignment 6: Contact Information Formatter
# Demonstrates mastery of string methods for data cleaning and formatting

# commit 1
# Initial setup: Contact data input and parsing

# Contact data input
contacts = []  # List to save the raw contact inputs
count = 0
contact_info = input("Enter contact information (format: name|phone|email|address):\n")
print()
while contact_info.upper() != 'DONE':
    contacts.append(contact_info)
    contact_info = input()
    count += 1

# Parsing setup
cleaned_contacts = []  # to save the inputs

for contact_num, contact in enumerate(contacts, start=1):
    fields = contact.split('|')

    if len(fields) != 4:
        continue

    name, phone, email, address = fields

    # commit 2
    # Add name and address cleaning with string methods
    # name cleaning with sring methods
    name = name.strip().replace('-', ' ').replace('_', ' ')
    name_parts = name.split()
    cleaned_name_parts = []
    for part in name_parts:
        # Keep only alphabetic characters and apostrophes
        clean_part = ''.join(char for char in part if char.isalpha() or char == "'")  # .isalpha() [cite: 26]
        if clean_part:
            cleaned_name_parts.append(clean_part.title())
    name = ' '.join(cleaned_name_parts)

    # Clean Email
    email = email.strip().lower().replace(' ', '')
    # address cleaning with string methods
    address = address.strip().replace(',', '').replace('.', '')
    address_parts = address.split()
    cleaned_address_parts = []


    for part in address_parts:
        cleaned_address_parts.append(part.title())

    address_formatted = ' '.join(cleaned_address_parts)


    # commit 3
    # Implement phone number standardization

    digits_only = ''.join(char for char in phone if char.isdigit())


    if len(digits_only) == 10:
        phone_formatted = f"({digits_only[:3]}) {digits_only[3:6]}-{digits_only[6:]}"
    elif len(digits_only) == 11 and digits_only.startswith('1'):
        phone_formatted = f"({digits_only[1:4]}) {digits_only[4:7]}-{digits_only[7:]}"
    else:
        phone_formatted = phone.strip()


