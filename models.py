class book:
    def __init__(self, book_id, title, author, copies=1):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = copies
        self.available_copies = copies

    def __str__(self):
        return f"[{self.book_id}] {self.title} by  {self.author} ({self.available_copies}/{self.total_copies} available)"


class member:
    def __init__(self,member_id,name,email):
        self.borrowed_books = []
        self.member_id =  member_id
        self.name =  name
        self.email =  email
    def __str__(self):
        return f"[{self.member_id}] {self.name} borrowed: {len(self.borrowed_books)} book(s) and Email is {self.email}"


