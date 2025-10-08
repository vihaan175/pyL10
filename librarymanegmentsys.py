class library:
    def __init__(self, list, name):
        self.booksList = list
        self.name = name
        self.lendDict = {}

    def displayBooks(self):
        print(f"we have following books in our library: {self.name}")
        for book in self.booksList:
            print(book)

    def lendBook(self, user, book):
        if book not in self.lendDict.keys():
            self.lendDict.update({book:user})
            print("Lenderbook datbase has been updated")
        else:
            print(f"Book is already being used by {self.lendDict[book]}")
    def addbook (self,book):
        self.booksList.append(book)
        print("book has been added to the booklist")
    def returnbook (self,book):
        self.lendDict.pop(book)

if __name__ == '__main__':
    books = library(["Harry Potter", "The Very Hungry Caterpillar", "Green Eggs & Ham"],"Lets Upsell")

    while True         
