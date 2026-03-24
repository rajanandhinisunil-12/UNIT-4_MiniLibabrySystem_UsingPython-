library = []

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    
    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "issued": False
    }
    
    library.append(book)
    print("Book added successfully!\n")


def view_books():
    if not library:
        print("No books available.\n")
        return
    
    print("\nLibrary Books:")
    for book in library:
        status = "Issued" if book["issued"] else "Available"
        print(f'ID: {book["id"]}, Title: {book["title"]}, Author: {book["author"]}, Status: {status}')
    print()


def search_book():
    search = input("Enter Book Title to search: ")
    found = False
    
    for book in library:
        if book["title"].lower() == search.lower():
            print("\nBook Found:")
            print(f'ID: {book["id"]}, Title: {book["title"]}, Author: {book["author"]}, Issued: {book["issued"]}')
            found = True
            break
    
    if not found:
        print("Book not found.\n")


def issue_book():
    book_id = input("Enter Book ID to issue: ")
    
    for book in library:
        if book["id"] == book_id:
            if not book["issued"]:
                book["issued"] = True
                print("Book issued successfully!\n")
            else:
                print("Book already issued.\n")
            return
    
    print("Book not found.")


def return_book():
    book_id = input("Enter Book ID to return: ")
    
    for book in library:
        if book["id"] == book_id:
            if book["issued"]:
                book["issued"] = False
                print("Book returned successfully!\n")
            else:
                print("Book was not issued.\n")
            return
    
    print("Book not found.")


def delete_book():
    book_id = input("Enter Book ID to delete: ")
    
    for book in library:
        if book["id"] == book_id:
            library.remove(book)
            print("Book deleted successfully!\n")
            return
    
    print("Book not found.\n")


# Main Menu
def main():
    while True:
        print("===== Library Management System =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            add_book()
        elif choice == '2':
            view_books()
        elif choice == '3':
            search_book()
        elif choice == '4':
            issue_book()
        elif choice == '5':
            return_book()
        elif choice == '6':
            delete_book()
        elif choice == '7':
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")


main()