class BookNode:
    def __init__(self, book_id, title, author, status="Available"):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.status = status
        self.next = None
class BookList:
    def __init__(self):
        self.head = None

    def insertBook(self, book_id, title, author):
        new_book = BookNode(book_id, title, author)
        if not self.head:
            self.head = new_book
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_book
        print(f"Book '{title}' added successfully.")

    def deleteBook(self, book_id):
        temp = self.head
        prev = None
        while temp and temp.book_id != book_id:
            prev = temp
            temp = temp.next
        if not temp:
            print("Book not found.")
            return
        if not prev:
            self.head = temp.next
        else:
            prev.next = temp.next
        print(f"Book '{temp.title}' deleted successfully.")

    def searchBook(self, book_id):
        temp = self.head
        while temp:
            if temp.book_id == book_id:
                print(f"Book Found: {temp.book_id}, {temp.title}, {temp.author}, {temp.status}")
                return temp
            temp = temp.next
        print("Book not found.")
        return None

    def displayBooks(self):
        if not self.head:
            print("No books in the library.")
            return
        temp = self.head
        print("\nCurrent Library Books:")
        while temp:
            print(f"{temp.book_id} | {temp.title} | {temp.author} | {temp.status}")
            temp = temp.next
class TransactionStack:
    def __init__(self):
        self.stack = []

    def push(self, transaction):
        self.stack.append(transaction)

    def pop(self):
        if self.stack:
            return self.stack.pop()
        else:
            print("No transaction to undo.")
            return None

    def viewTransactions(self):
        if not self.stack:
            print("No transactions recorded.")
            return
        print("\nTransaction History:")
        for t in reversed(self.stack):
            print(t)
class LibrarySystem:
    def __init__(self):
        self.booklist = BookList()
        self.transactions = TransactionStack()

    def issueBook(self, book_id):
        book = self.booklist.searchBook(book_id)
        if book and book.status == "Available":
            book.status = "Issued"
            self.transactions.push(("Issue", book_id))
            print(f"Book '{book.title}' has been issued.")
        elif book:
            print("Book already issued.")
        else:
            print("Book not found.")

    def returnBook(self, book_id):
        book = self.booklist.searchBook(book_id)
        if book and book.status == "Issued":
            book.status = "Available"
            self.transactions.push(("Return", book_id))
            print(f"Book '{book.title}' has been returned.")
        elif book:
            print("Book is already available.")
        else:
            print("Book not found.")

    def undoTransaction(self):
        last = self.transactions.pop()
        if not last:
            return
        action, book_id = last
        book = self.booklist.searchBook(book_id)
        if not book:
            return
        if action == "Issue":
            book.status = "Available"
            print(f"Undo: Book '{book.title}' issue reverted.")
        elif action == "Return":
            book.status = "Issued"
            print(f"Undo: Book '{book.title}' return reverted.")

    def viewTransactions(self):
        self.transactions.viewTransactions()

    def displayBooks(self):
        self.booklist.displayBooks()
def main():
    library = LibrarySystem()

    while True:
        print("\n--- Library Book Management System ---")
        print("1. Add Book")
        print("2. Delete Book")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Undo Last Transaction")
        print("7. View Transactions")
        print("8. Display All Books")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            book_id = int(input("Enter Book ID: "))
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            library.booklist.insertBook(book_id, title, author)

        elif choice == '2':
            book_id = int(input("Enter Book ID to delete: "))
            library.booklist.deleteBook(book_id)

        elif choice == '3':
            book_id = int(input("Enter Book ID to search: "))
            library.booklist.searchBook(book_id)

        elif choice == '4':
            book_id = int(input("Enter Book ID to issue: "))
            library.issueBook(book_id)

        elif choice == '5':
            book_id = int(input("Enter Book ID to return: "))
            library.returnBook(book_id)

        elif choice == '6':
            library.undoTransaction()

        elif choice == '7':
            library.viewTransactions()

        elif choice == '8':
            library.displayBooks()

        elif choice == '9':
            print("Exiting system... Goodbye!")
            break

        else:
            print("Invalid choice, please try again.")
if __name__ == "__main__":
    main()
