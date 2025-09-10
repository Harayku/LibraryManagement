import mysql.connector
from Models import Book, Ebook

class DatabaseManager:

    def __init__(self, host, user, password, database):
        self.connection = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database
        )

        self.cursor = self.connection.cursor()

    def create_database(self, db_name):
        self.cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        self.connection.database = db_name

    def create_table(self):
        sql = """
        CREATE TABLE IF NOT EXISTS Books (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(255) NOT NULL,
            author VARCHAR(255) NOT NULL,
            isbn VARCHAR(50) NOT NULL UNIQUE,
            file_format VARCHAR(50) NULL
        )
        """
        self.cursor.execute(sql)

    def save_book(self, book):
        sql = "INSERT INTO Books (title, author, isbn, file_format) VALUES (%s, %s, %s, %s)"
        file_format = getattr(book, 'file_format', None)
        values = (book.title, book.author, book.isbn, file_format)
        self.cursor.execute(sql, values)
        self.connection.commit()

    def load_books(self):
        self.cursor.execute("SELECT title, author, isbn, file_format FROM Books")
        results = self.cursor.fetchall()
        books = []
        for title, author, isbn, file_format in results:
            if file_format:  # Ebook
                books.append(Ebook(title, author, isbn, file_format))
            else:  # Regular Book
                books.append(Book(title, author, isbn))
        return books

    def sort_books_by_title(self):
        self.cursor.execute("SELECT title, author, isbn, file_format FROM Books ORDER BY title")
        results = self.cursor.fetchall()
        books = []
        for title, author, isbn, file_format in results:
            if file_format:  # Ebook
                books.append(Ebook(title, author, isbn, file_format))
            else:  # Regular Book
                books.append(Book(title, author, isbn))
        return books

    def sort_books_by_author(self):
        self.cursor.execute("SELECT title, author, isbn, file_format FROM Books ORDER BY author")
        results = self.cursor.fetchall()
        books = []
        for title, author, isbn, file_format in results:
            if file_format:  # Ebook
                books.append(Ebook(title, author, isbn, file_format))
            else:  # Regular Book
                books.append(Book(title, author, isbn))
        return books

    def destroy_book(self, title):
        sql = "DELETE FROM Books WHERE title = %s"
        values = (title,)
        self.cursor.execute(sql, values)
        self.connection.commit()
        if self.cursor.rowcount == 0:
            print(f"No book found with title '{title}'.")
        else:
            print(f"Book with title '{title}' has been deleted.")