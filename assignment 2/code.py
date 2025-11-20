# -----------------------------------------------
# Name: Anuroop Singh
# Date: 20-11-2025
# Project: Library Inventory & Borrowing System
# -----------------------------------------------

# Dictionaries to store books & borrowed records
books = {}
borrowed = {}

# -----------------------------------------------
# TASK 2: ADD BOOK FUNCTION
# -----------------------------------------------
def add_book():
    print("\n---- Add Book ----")
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    copies = int(input("Enter Number of Copies: "))

    books[book_id] = {"title": title, "author": author, "copies": copies}
    print("\nBook added successfully!\n")


# -----------------------------------------------
# TASK 3: VIEW BOOKS
# -----------------------------------------------
def view_books():
    print("\n---- Library Books ----")
    print("ID\tTitle\t\tAuthor\t\tCopies")
    print("-----------------------------------------------")

    for bid, info in books.items():
        print(f"{bid}\t{info['title'][:15]}\t{info['author'][:15]}\t{info['copies']}")
    print()


# -----------------------------------------------
# TASK 3: SEARCH BOOK
# -----------------------------------------------
def search_book():
    print("\n---- Search Book ----")
    print("1. Search by Book ID")
    print("2. Search by Title")
    choice = input("Choose option: ")

    if choice == "1":
        bid = input("Enter Book ID: ")
        if bid in books:
            print("\nBook Found!")
            print(books[bid])
        else:
            print("Book Not Found!")

    elif choice == "2":
        title = input("Enter title keyword: ").lower()
        found = False
        for bid, info in books.items():
            if title in info["title"].lower():
                print("\nBook Found!")
                print(f"{bid}: {info}")
                found = True

        if not found:
            print("Book Not Found!")

    else:
        print("Invalid choice!\n")


# -----------------------------------------------
# TASK 4: BORROW BOOK
# -----------------------------------------------
def borrow_book():
    print("\n---- Borrow Book ----")
    student = input("Enter Student Name: ")
    bid = input("Enter Book ID: ")

    if bid in books:
        if books[bid]["copies"] > 0:
            books[bid]["copies"] -= 1
            borrowed[student] = bid
            print(f"\nBook '{books[bid]['title']}' issued to {student}\n")
        else:
            print("No copies available!\n")
    else:
        print("Invalid Book ID!\n")


# -----------------------------------------------
# TASK 5: RETURN BOOK
# -----------------------------------------------
def return_book():
    print("\n---- Return Book ----")
    student = input("Enter Student Name: ")
    bid = input("Enter Book ID: ")

    if student in borrowed and borrowed[student] == bid:
        books[bid]["copies"] += 1
        del borrowed[student]
        print("\nBook returned successfully!\n")
    else:
        print("No matching record found!\n")

    # List comprehension output
    borrowed_list = [f"{s} -> {b}" for s, b in borrowed.items()]
    print("Borrowed Books List:", borrowed_list, "\n")


# -----------------------------------------------
# MAIN MENU LOOP (TASK 6)
# -----------------------------------------------
def menu():
    while True:
        print("\n===== Library Manager =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Select option: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            print("Exiting Program...")
            break
        else:
            print("Invalid choice! Try again.\n")


# Run program
menu()