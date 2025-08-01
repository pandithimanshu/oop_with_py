import time
class library:
    def __init__(self,name,books_list):
        '''it is contructer of class library'''
        self.name= name
        list_of_books = books_list.split(",")
        self.books = list_of_books
        self.donated_books = {}
        self.landed_books = {}


    def display_books(self):
        '''use this function to display avilable books, lended books, donted books'''
        print('*************** These books are available in the library now **************')
        for books in self.books:
            print(books)
        for book,donater in h_ki_library.donated_books.items():
            print("---------- Following books are donted ---------------")
            print(f'{book} is donated by {donater}')
        for b,c in h_ki_library.landed_books.items():
            print("!!!  ------------- following books are not avalaible now (already lended) ----------- !!!")
            print(f"{b} is lended by {c}")

    def add_books(self,list_of_books):
        '''use it to add books in the library in the form of a list'''
        list_of_books = list_of_books.split(',')
        for books in list_of_books:
          self.books.append(books)

    def lend_books(self,book,lene_wala):
        '''use this to lend a book'''
        self.landed_books.update({book:lene_wala})
        try:
            self.books.remove(book)
            print("granting permissions ............")
            time.sleep(2)
            self.landed_books.update({book: lene_wala})
            print("permission granted take the book now")

        except:
            print("!Error enter carefully book name")

    def return_books(self,list_of_books):
        '''use it for return a book this method apped your books in self.books'''
        if list_of_books not in self.landed_books.keys():
            print("!!! ARE BHAI YA BOOK TO TUNE LI BHI NA !!!!!ENTER NAME CAREFULLY")
        else:
            self.books.append(list_of_books)
            j = self.landed_books[list_of_books]
            print(j)
            self.landed_books.pop()


    def donate_book(self,book,donator):
        '''use to donate a book'''
        self.donated_books.update({book:donator})
        print('_____________________________')
        print("|    thanks for donations    |")
        print('-----------------------------')


while True:
    print('_____________________________________________')
    print("|            welcome to the library          |")
    print('---------------------------------------------')

    user_intupes = input("Enter following digits to do someting:- \n 1 for make a new user\n2 for sign in ")

    if user_intupes =='1':
        # library_name= input("enter username")
        books_list = input("enter comma seperated books name")
        h_ki_library = library('1st lib',books_list)
    elif user_intupes == "2":
        # username = input('enter your username')
        try:
            operation = input("Enter the key for your operation:\n"
                                  "1 for display books list of your library\n"
                                  "2 for lend books\n"
                                  "3 for donate a book\n"
                                  "4 for return a book\n")
            if operation =="1":
                h_ki_library.display_books()

            elif operation == "2":
                name = input("enter your name")
                h_ki_library.lend_books(input("Enter comma seperated lended books name"),name)

            elif operation =="3":
                donate_b = input("name of book you want to donate")
                h_ki_library.donate_book(donate_b,input("name of donator"))


            elif operation =="4":
                h_ki_library.add_books(input("enter names of returned books with comma"))





        except:
            print("!!!!!!!!!!!! enter the digits carefully !!!!!!!!")

    else:
        print('please enter the right keywords')
    use = input("Enter 'C' for continue or 'E' for exit\n")
    use = use.capitalize()
    if use == "E":
        break
    elif use == "C":
        continue
    else:
        print('enter keys carefully!!!!!!!!!!!!!')



