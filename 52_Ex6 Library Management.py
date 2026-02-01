class Library:
    def __init__(self):
        self.no_book = 0
        self.Books = []

    def add_book(self, Book_name):
        self.Books.append(Book_name)
        self.no_book = len(self.Books)

    def bookinfo(self):
        del self.Books[-1]
        print(f"Book list : {self.Books}")
        print(f"Here, we have {self.no_book} books in this library")

o = Library()
i = 1
while True:
    bn = input(f"Enter a {i}th book name : ")
    o.add_book(bn)
    i = i + 1
    if bn == "q":
        break
o.bookinfo()


