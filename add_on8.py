library = {}  
def add_book():
    book = input("Enter book name: ")
    qty = int(input("Enter quantity: "))

    if book in library:
        library[book] += qty
    else:
        library[book] = qty

    print("Book added successfully.\n")


def issue_book():
    book = input("Enter book name to issue: ")

    if book in library and library[book] > 0:
        library[book] -= 1
        print("Book issued successfully.\n")
    else:
        print("Book not available.\n")



def return_book():
    book = input("Enter book name to return: ")

    if book in library:
        library[book] += 1
    else:
        library[book] = 1

    print("Book returned successfully.\n")



def search_book():
    book = input("Enter book name to search: ")

    if book in library:
        print(f"Book found. Available copies: {library[book]}\n")
    else:
        print("Book not found in library.\n")



while True:
    print("--- LIBRARY MENU ---")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_book()
    elif choice == '2':
        issue_book()
    elif choice == '3':
        return_book()
    elif choice == '4':
        search_book()
    elif choice == '5':
        print("Library system closed.")
        break
    else:
        print("Invalid choice!\n")
