class library:
    def __init__(self, listofbooks):
        self.books = listofbooks
        
    def displayavaliablebooks(self):
         print("Books in this library are:")
         for books in self.books:
           print(" * " + books)
    
    def borrowbooks(self, bookname):
        if bookname in self.books:
            self.books.remove(self.books)
            print("I want to borrow this book is {} sorry this books has borrowing the others.")
            return True
        else:
            print("sorry! This book issed to other person. ")
            return False

    def returnbook(self, bookname):
        self.books.append(bookname)
        print("Thanks for returning this book! keep reading and have a nice day")
        
class student:
    def requestbook(self):
        self.book = input("Enter the name of the  book you want to borrow.")
        return self.book

    def returnbook(self):
        self.book = input("Enter the name of the book! you want to return.")
        return self.book

if __name__=='__main__':
    centrallibrary = library(["Think and grow rich", "Rich dad and poor dad", "Total money make over"])
    student = student()
    # centrallibrary.displayavaliablebooks()

while(True):
    Welcomemsg = '''====Welcome to library===
    Please choose an option
    1.List of all the books
    2. Borrow of books
    3. Return of books
    4. Exit the library
    '''
    print(Welcomemsg)
    a = int(input("Enter your choice: "))
    if a == 1:
        centrallibrary.displayavaliablebooks()

    elif a == 2:
        centrallibrary.borrowbooks(student.requestbooks)
    
    elif a == 3:
        centrallibrary.returnbooks(student.returnbooks)
        
    elif a == 4:
        print("Thanks for choosing this library. Have a nice day ahead")
        exit()

    else:
        print("Invalid choice!")
        


