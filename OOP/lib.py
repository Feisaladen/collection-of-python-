class library:
  library = "public libary"
  def __init__(self , name , books=0):
   self.name = name
   self.books = books 

  def add_books(self, count) :
   self.books+=count 
   print(f"our new total books are {self.books}")
  def remove_books(self, count) :
      if count > self.books:
       print("not enough books")
      else :
         self.books -=count 
         print(f" our new  count of our book is {self.books}")

  def show_books(self):
    print(f" our total books are {self.books}")


lib1 = library("john")
lib2 = library("jenia")

lib1.add_books(2)
lib2.add_books(3)
lib1. remove_books(1)
lib2.remove_books(1)

lib1.show_books()
lib2.show_books() 
print(lib1.library)


  