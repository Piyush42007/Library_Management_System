books = []

class Book:
    def __init__(self,id,name,available,borrower):
        self.id = id
        self.name = name
        self.available = available
        self.borrower = borrower

    def issue_book(self,borrower):
        if self.available == "Yes":
            self.available = "No"
            self.borrower = borrower
            return True
        else:
            return False
    
    def return_book(self):
        self.available = "Yes"
        self.borrower = None

# helper function
def load_data():
    books.clear()
    with open("Books.txt","r") as f:
        lines = f.readlines()
        for line in lines:
            id,name,available,borrower = line.strip().split(",")
            b1 = Book(id,name,available,borrower)
            books.append(b1)

def check_books(books,user_book_id):
    for b1 in books:
        if user_book_id == b1.id:
            return b1
    else:
        return None

def valid_book_id():
    while True:
        book_id = input("Enter Book_ID: ")
        if book_id.isdigit():
            if 0 < int(book_id) :
                return book_id
            else:
                print("Invalid Book_ID!")
                continue
        else:
            print("Invalid Input!")
            continue

def send_data():
    with open("Books.txt","w") as f:
        for b1 in books: 
            f.write(f"{b1.id},{b1.name},{b1.available},{b1.borrower}\n")

# menu function  
def menu():
    while True:
        print("\n     !!! Library Management System !!!     \n")
        print("1 Add Book\n2 View Books\n3 Issue Book\n4 Return Book\n5 Exit\n")

        try:
            user_choice = int(input("Enter your choice: "))
            print("")
        except ValueError:
            print("Invalid Input")
            continue

        if user_choice == 1:
            add_book()          
        elif user_choice == 2:
            view_book()
        elif user_choice == 3:
            issue_book_ui()
        elif user_choice == 4:
            return_book_ui()
        elif user_choice == 5:
                return
        else:
            print("Choose 1 to 5 only")
            continue

# function for menu options
def add_book():
    id = input("Enter book id: ")
    name = input("Enter book name: ").title()

    with open("Books.txt","a") as f:
        f.write(f"{id},{name},{"Yes"},{"None"}\n")
        
    print("Book added!")

def view_book():
    load_data()
    for b1 in books:
        print(f"Book ID: {b1.id}\nBook name: {b1.name}\nAvailble: {b1.available}\nBorrower: {b1.borrower}\n")

def issue_book_ui():
    user_book_id = valid_book_id()
    borrower = input("Enter Borrower name: ").title()

    load_data()
    b1 = check_books(books,user_book_id)
    if b1 is None:
        print("Books not found!")
    else:
        success = b1.issue_book(borrower)
        if success == True: 
            send_data()
            print("Book Issued")
        else:
            print("Book not available")

def return_book_ui():
    user_book_id = valid_book_id()

    load_data()
    b1 = check_books(books,user_book_id)
    if b1 is None:
        print("This Book is not ours")
    else:
        b1.return_book()
        send_data()

menu()