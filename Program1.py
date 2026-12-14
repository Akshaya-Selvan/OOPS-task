class Library:
    def __init__(self,book_name,author,available_copies):
        self.__book_name=book_name
        self.__author=author
        self.__available_copies=available_copies
    def borrow_book(self):
        n=int(input("Enter the number of copies you want to borrow:"))
        if n>self.__available_copies or n<=0:
            print("Sorry, not enough copies available.")
        else:
            self.__available_copies-=n
            print(f"Successfully borrowed {n} copy/copies of '{self.__book_name}'.")
    def return_book(self):
        n=int(input("Enter the number of copies you want to return:"))
        if n<=0:
            print("Invalid number of copies.")
        else:
            self.__available_copies+=n
            print(f"Successfully returned {n} copy/copies of '{self.__book_name}'.")
    def get_available_copies(self):
        if self.__available_copies==0:
            print(f"Sorry, '{self.__book_name}' is currently not available.")   
        else:
            print(f"Available copies of '{self.__book_name}': {self.__available_copies}")
print("Welcome to the Library Management System")
book_name=input("Enter the book name:") 
author=input("Enter the author:")
available_copies=int(input("Enter the available copies:"))
b=Library(book_name,author,available_copies)
print("Options:")
print("1.Borrow")
print("2.Return")
print("3.Available Copies")
print("4.Exit")
o=int(input("Enter a option (1-4): "))
if o==1:
    b.borrow_book()
elif o==2:
    b.return_book()
elif o==3:
    b.get_available_copies()
else:
    pass

    