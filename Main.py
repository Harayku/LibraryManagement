from Models import Book, Ebook, Library

def main():

    library = Library()

    while True:
        print("\nLibrary Menu:")
        print("1. Add Book")
        print("2. Add Ebook")
        print("3. List All Books")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            book = Book("", "", "")
            book.input_details()
            library.add_book(book)
            print("Book added successfully.")

        elif choice == '2':
            ebook = Ebook("", "", "", "")
            ebook.input_details()
            library.add_book(ebook)
            print("Ebook added successfully.")

        elif choice == '3':
            print("\nBooks in Library:")
            mylibrary = iter(library)
            for book in mylibrary:
                print(book)

        elif choice == '4':
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()