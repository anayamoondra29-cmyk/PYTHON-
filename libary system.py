class libary:
    def __init__(self,title,author):
        self.author = author
        self.title = title
        self.is_borrowed = False

    def borrow(self):
         if not self.is_borrowed:
            self.is_borrowed = True

    def return_book(self):
        self.is_borrowed = False
        print("You returned " + self.title + " by " + self.author)

book1 = libary("Harry Potter", "J.K. Rowling")
book2 = libary("Charlie and the Chocolate Factory", "Roald Dahl")
book3 = libary("The Cat in the Hat", "Dr. Seuss")
        



    


    
