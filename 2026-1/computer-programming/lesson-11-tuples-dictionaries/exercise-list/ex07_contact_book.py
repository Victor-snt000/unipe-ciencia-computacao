# Exercise list (.txt) — Exercise 7 (Tuples and Dictionaries)
# Contact Book
# Create a contact book using a dictionary where each key is the person's name
# and the value is a tuple with phone and city, in the format:
# contact_book = {'Ana': ('83999990001', 'Joao Pessoa'),
#                 'Carlos': ('83988880002', 'Campina Grande')}.
# Register at least 4 contacts directly in the code. Then, the program must:
# show all the contacts by going through the dictionary with for and .items(),
# accessing the tuple elements by index to show name, phone and city
# separately; read a name from the user and check whether it is in the contact
# book using in — if it exists, show phone and city; if it does not exist, show
# 'Contact not found.'; and show the total number of contacts using len().
#
# Example output:
#   Ana | Phone: 83999990001 | City: Joao Pessoa
#   Total contacts: 4
#   Search: Pedro
#   Contact not found.

contact_book = {
    "Ana": ("83999990001", "João Pessoa"),
    "Carlos": ("83988880002", "Campina Grande"),
    "Beatriz": ("83977770003", "Patos"),
    "Diego": ("83966660004", "Santa Rita"),
}

for name, data in contact_book.items():
    phone = data[0]
    city = data[1]
    print(f"{name} | Phone: {phone} | City: {city}")

print(f"Total contacts: {len(contact_book)}")

search = input("Search: ").strip()
if search in contact_book:
    print(f"Phone: {contact_book[search][0]} | City: {contact_book[search][1]}")
else:
    print("Contact not found.")
