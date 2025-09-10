class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn})"

    def input_details(self):
        while True:
            self.title = input("Enter book title: ")
            if self.title:      # Ensure title is not empty
                break
            else:
                print("Title cannot be empty. Please enter a valid title.")

        while True:
            self.author = input("Enter book author: ")
            if self.author:  # Ensure author is not empty
                break
            else:
                print("Author cannot be empty. Please enter a valid author.")

        while True:
            self.isbn = input("Enter book ISBN: ")
            if self.isbn:  # Ensure ISBN is not empty
                break
            else:
                print("ISBN cannot be empty. Please enter a valid ISBN.")

class Ebook(Book):
    def __init__(self, title, author, isbn, file_format):
        super().__init__(title, author, isbn)
        self.file_format = file_format

    def __str__(self):
        return f"{super().__str__()} - Format: {self.file_format}"

    def input_details(self):
        super().input_details()
        while True:
            self.file_format = input("Enter ebook file format: ")
            if self.file_format: # Ensure file format is not empty
                break
            else:
                print("File format cannot be empty. Please enter a valid file format.")

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def __iter__(self):
        return iter(self.books)

    def __next__(self):
        if not self.books:
            raise StopIteration