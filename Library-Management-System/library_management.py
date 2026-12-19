
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self):
        print("\n--- ADD BOOK ---")
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        if any(b.book_id == book_id for b in self.books):
            print("Book ID already exists!")
            return

        self.books.append(Book(book_id, title, author))
        print("Book added successfully!")

    def add_member(self):
        print("\n--- ADD MEMBER ---")
        member_id = input("Enter Member ID: ")
        name = input("Enter Member Name: ")

        if any(m.member_id == member_id for m in self.members):
            print("Member ID already exists!")
            return

        self.members.append(Member(member_id, name))
        print("Member added successfully!")

    def display_books(self):
        print("\n--- BOOK LIST ---")

        if not self.books:
            print("No books available!")
            return

        for book in self.books:
            print("----------------------")
            print("Book ID:", book.book_id)
            print("Title:", book.title)
            print("Author:", book.author)
            print("Status:", "Available" if book.available else "Issued")

    def search_book(self):
        keyword = input("Enter title or author: ").lower()
        found = False

        for book in self.books:
            if (keyword in book.title.lower()
                    or keyword in book.author.lower()):
                print("Book ID:", book.book_id)
                print("Title:", book.title)
                print("Author:", book.author)
                found = True

        if not found:
            print("Book not found!")

    def issue_book(self):
        book_id = input("Enter Book ID: ")
        member_id = input("Enter Member ID: ")

        book = next((b for b in self.books
                     if b.book_id == book_id), None)
        member = next((m for m in self.members
                       if m.member_id == member_id), None)

        if book is None:
            print("Book not found!")
        elif member is None:
            print("Member not found!")
        elif not book.available:
            print("Book is already issued!")
        else:
            book.available = False
            member.borrowed_books.append(book_id)
            print("Book issued successfully to", member.name)

    def return_book(self):
        book_id = input("Enter Book ID: ")
        member_id = input("Enter Member ID: ")

        book = next((b for b in self.books
                     if b.book_id == book_id), None)
        member = next((m for m in self.members
                       if m.member_id == member_id), None)

        if book is None:
            print("Book not found!")
        elif member is None:
            print("Member not found!")
        elif book_id not in member.borrowed_books:
            print("Book was not issued to this member!")
        else:
            book.available = True
            member.borrowed_books.remove(book_id)
            print("Book returned successfully!")


library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Display Books")
    print("4. Search Book")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.add_book()
    elif choice == "2":
        library.add_member()
    elif choice == "3":
        library.display_books()
    elif choice == "4":
        library.search_book()
    elif choice == "5":
        library.issue_book()
    elif choice == "6":
        library.return_book()
    elif choice == "7":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
