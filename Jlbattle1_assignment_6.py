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


    # commit 4
    # Add smart state detection using split and join

    state_abbreviations = {'nc', 'ny', 'ca', 'tx', 'fl', 'il', 'ma', 'az', 'nv', 'co', 'wa', 'ga', 'pa', 'mi', 'oh','va', 'md', 'sc', 'al', 'tn', 'ut', 'or', 'ky', 'ar', 'ms', 'la', 'wv', 'me', 'vt', 'nh','ri', 'de', 'ak', 'hi', 'mt', 'id', 'wy', 'nd', 'sd', 'ne', 'ks', 'ok'}


    address = address.strip().replace(',', '').replace('.', '')
    address_parts = address.split()
    cleaned_address_parts = []

    for part in address_parts:

        if len(part) == 2 and part.isalpha() and part.lower() in state_abbreviations:  # .isalpha() [cite: 26]
            cleaned_address_parts.append(part.upper())
        else:
            cleaned_address_parts.append(part.title())
    address_formatted = ' '.join(cleaned_address_parts)
    # Save cleaned contact
    cleaned_contacts.append({'name': name, 'phone': phone_formatted, 'email': email, 'address': address_formatted})


# commit 5
# Complete professional formatting and alignment


print("\n=== CONTACT DIRECTORY ===")
for num, contact in enumerate(cleaned_contacts, start=1):
    print(f"\nCONTACT {num}:")
    print(f"Name:     {contact['name']}")
    print(f"Phone:    {contact['phone']}")
    print(f"Email:    {contact['email']}")
    print(f"Address:  {contact['address']}")

print("\n=== DIRECTORY SUMMARY ===")
print(f"Total contacts processed: {len(cleaned_contacts)}")

# final foematting output
print("\n=== FORMATTED FOR PRINTING ===")

for contact in cleaned_contacts:
    current_name = contact['name']
    phone = contact['phone']
    email = contact['email']

    name_parts = current_name.split()
    if len(name_parts) >= 2:
        last_name = name_parts[-1]
        first_middle = ' '.join(name_parts[:-1])
        name = f"{last_name}, {first_middle}"
    else:
        name = current_name

    print(f"{name:<30} {phone:<20} {email}")
