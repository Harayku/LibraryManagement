from Models import Book, Ebook, Library
from DatabaseManager import DatabaseManager

def main():

    mysql = DatabaseManager("127.0.0.1", "root", "admin123", "librarydb")
    library = Library()
    mysql.create_table()

    while True:
        print("\nLibrary Menu:")
        print("1. Add Book")
        print("2. Add Ebook")
        print("3. List All Books")
        print("4. Sort Book By Title")
        print("5. Sort Book By Author")
        print("7. Delete Book")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            book = Book("", "", "")
            book.input_details()
            mysql.save_book(book)
            print("Book added successfully.")

        elif choice == '2':
            ebook = Ebook("", "", "", "")
            ebook.input_details()
            mysql.save_book(ebook)
            print("Ebook added successfully.")

        elif choice == '3':
            db_books = mysql.load_books()
            library.books.clear()
            for book in db_books:
                library.add_book(book)

            print("\nBooks in Library:")
            listbooks = iter(library)
            for book in listbooks:
                print(book)

        elif choice == '4':
            db_books = mysql.sort_books_by_title()
            library.books.clear()
            for book in db_books:
                library.add_book(book)

            print("\nBooks in Library (Sorted by Title):")
            listbooks = iter(library)
            for book in listbooks:
                print(book)

        elif choice == '5':
            db_books = mysql.sort_books_by_author()
            library.books.clear()
            for book in db_books:
                library.add_book(book)

            print("\nBooks in Library (Sorted by Author):")
            listbooks = iter(library)
            for book in listbooks:
                print(book)

        elif choice == '6':
            title = input("Enter the title of the book to delete: ")
            mysql.destroy_book(title)

        elif choice == '7':
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()