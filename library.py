from models import book,member

class library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self,book_id,title,author,copies=1):
        new_book = book(book_id,title,author,copies)
        self.books[book_id] = new_book
        print(f"added book {new_book}")

    def add_member(self,member_id,name,email):
        new_member = member(member_id,name,email)
        self.members[member_id] = new_member
        print(f"added member {new_member}")
    def borrow_book(self,member_id,book_id):
        if book_id not in self.books:
           print("error:book not found")
           return

        if member_id not in self.members:
            print("error: member not found")
            return

        book=self.books[book_id]

        if book.available_copies <= 0:
           print(f"sorry, '{book.title}' has no copies available")
           return

        book.available_copies -= 1
        self.members[member_id].borrowed_books.append(book_id)
        print(f"{self.members[member_id].name} borrowed '{book.title}")



if __name__ == "__main__":
    lib = library()
    lib.add_book("B1", "Harry Potter", "J.K. Rowling", 3)
    lib.add_member("M1", "Arjun","arjun@gmail.com")

    lib.borrow_book("M1", "B1")
    print(lib.books["B1"])
    print(lib.members["M1"])