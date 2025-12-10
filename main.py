from models import add_book, search_books, list_books, delete_book

def menu():
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. Search Book by Title")
        print("3. List All Books")
        print("4. Delete Book by ID")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            isbn = input("Enter book ISBN: ")
            add_book(title, author, isbn)

        elif choice == "2":
            search_title = input("Enter title to search: ")
            search_books(search_title)

        elif choice == "3":
            list_books()

        elif choice == "4":
            book_id = int(input("Enter book ID to delete: "))
            delete_book(book_id)

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()