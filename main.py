from library import library

def show_menu():
    print("\n=============================")
    print("   WELCOME TO MY LIBRARY")
    print("=============================")
    print("1. Add a Book")
    print("2. Add a Member")
    print("3. Borrow a Book")
    print("4. Return a Book")
    print("5. Show All Books")
    print("6. Show All Members")
    print("0. Exit")
    print("=============================")


def show_all_books(lib):
    if not lib.books:
        print("No books in the library yet.")
        return
    print("\n--- All Books ---")
    for book in lib.books.values():
        print(book)


def show_all_members(lib):
    if not lib.members:
        print("No members registered yet.")
        return
    print("\n--- All Members ---")
    for member in lib.members.values():
        print(member)


def main():
    lib = library()
    print("Library loaded successfully.")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n-- Add a Book --")
            book_id = input("Enter Book ID (e.g. B1): ").strip()
            title = input("Enter Title: ").strip()
            author = input("Enter Author: ").strip()
            copies_input = input("Enter number of copies (default 1): ").strip()
            copies = int(copies_input) if copies_input else 1
            lib.add_book(book_id, title, author, copies)

        elif choice == "2":
            print("\n-- Add a Member --")
            member_id = input("Enter Member ID (e.g. M1): ").strip()
            name = input("Enter Member Name: ").strip()
            lib.add_member(member_id, name)

        elif choice == "3":
            print("\n-- Borrow a Book --")
            member_id = input("Enter Member ID: ").strip()
            book_id = input("Enter Book ID: ").strip()
            lib.borrow_book(member_id, book_id)

        elif choice == "4":
            print("\n-- Return a Book --")
            member_id = input("Enter Member ID: ").strip()
            book_id = input("Enter Book ID: ").strip()
            lib.return_book(member_id, book_id)

        elif choice == "5":
            show_all_books(lib)

        elif choice == "6":
            show_all_members(lib)

        elif choice == "0":
            print("\nGoodbye! Library is saved. See you next time.")
            break

        else:
            print("Invalid choice. Please enter a number from the menu.")


if __name__ == "__main__":
    main()