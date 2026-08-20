from book import Book

my_book = Book("The Great Gatsby",200)
other_book = Book("The Great Gatsby2",200)
print(len(my_book))
print(iter(my_book))
print(next(iter(my_book)))
print(my_book)
print(repr(my_book))
print(my_book.__eq__(other_book))
print (my_book is other_book)
print(my_book == other_book)

